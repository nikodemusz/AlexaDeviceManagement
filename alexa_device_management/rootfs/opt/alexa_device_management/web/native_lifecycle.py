"""Publish selected native endpoints and retire confirmed unwanted endpoints.

Inventory reads remain observational. Reconciliation runs in a separate task,
uses the app's own Alexa session, and never guesses ownership from device names.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import re
import time
from pathlib import Path

from aiohttp import web

import alexa_event_support as support
import ha_export
import native_export
from native_endpoints import endpoints
from native_identity import embedded_native_endpoint_ids
from native_skill_config import NativeSkillConfigStore

STATUS_PATH = Path("/data/alexa_device_management/native_lifecycle.json")
_ENTITY = re.compile(r"^[a-z0-9_]+\.[a-z0-9_]+$", re.IGNORECASE)
_REPORT_LOCK = asyncio.Lock()
_CLEANUP_LOCK = asyncio.Lock()
EDIT_PAUSE_LEASE_SECONDS = 30 * 60


def read_status():
    try:
        value = json.loads(STATUS_PATH.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def write_status(**values):
    data = {**read_status(), **values, "updated_at": int(time.time())}
    support._atomic_write_bytes(STATUS_PATH, json.dumps(data, ensure_ascii=False).encode())
    return data


def _publication_fingerprint(native, status):
    current = endpoints(native)
    active_ids = {item["endpointId"] for item in current}
    known = {"native:" + key for key in native["devices"]}
    known |= {value for value in status.get("published_ids", []) if value.startswith("native:")}
    known |= {value for value in status.get("unselected_native_ids", []) if value.startswith("native:")}
    published_hashes = status.get("published_endpoint_hashes")
    if isinstance(published_hashes, dict):
        known |= {value for value in published_hashes if value.startswith("native:")}
    deleted = known - active_ids
    fingerprint = hashlib.sha256(json.dumps(
        {"endpoints": current, "delete_ids": sorted(deleted)}, sort_keys=True
    ).encode()).hexdigest()
    return current, active_ids, deleted, fingerprint


def _active_edit_pauses(state, *, now=None):
    """Return active UI edit leases, pruning abandoned browser sessions."""
    current_time = time.time() if now is None else now
    pauses = state.setdefault("edit_pauses", {})
    for client_id, expires_at in list(pauses.items()):
        if not isinstance(expires_at, (int, float)) or expires_at <= current_time:
            pauses.pop(client_id, None)
    return pauses


def identifiers(device):
    """Collect IDs, including wrapped and nested Phoenix/GraphQL endpoint IDs."""
    result = set()
    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                normalized_key = key.replace("_", "").lower()
                if normalized_key in {
                    "id", "entityid", "endpointid", "applianceid", "serial", "serialnumber"
                } and isinstance(child, str):
                    result.add(child)
                    result.add(child.removeprefix("amzn1.alexa.endpoint."))
                    if normalized_key == "applianceid":
                        result.update(embedded_native_endpoint_ids(child))
                elif isinstance(child, (dict, list)):
                    walk(child)
                elif isinstance(child, str) and child[:1] in ("{", "["):
                    try:
                        walk(json.loads(child))
                    except (ValueError, RecursionError):
                        pass
        elif isinstance(value, list):
            for child in value:
                walk(child)
    walk(device)
    return result


def providers(device):
    """Read provider fields, never friendly names, including legacy wrappers."""
    result = set()
    fields = {"manufacturer", "manufacturername", "family", "skill", "skillname", "providername"}
    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key.replace("_", "").casefold() in fields and isinstance(child, str):
                    result.add(child.strip().casefold())
                elif isinstance(child, (dict, list)):
                    walk(child)
                elif isinstance(child, str) and child[:1] in ("{", "["):
                    try:
                        walk(json.loads(child))
                    except (ValueError, RecursionError):
                        pass
        elif isinstance(value, list):
            for child in value:
                walk(child)
    walk(device)
    return result


def selection_config():
    store = NativeSkillConfigStore()
    if not store.path.is_file():
        raise ValueError("Missing native selection; deletion blocked")
    return store.load()


def legacy_targets(devices):
    """Identify all HA-v5 devices, including never-selected and opaque-ID ones."""
    targets = []
    seen = set()
    for device in devices:
        if device.get("source") == "echo":
            continue
        ids = identifiers(device)
        raw = device.get("raw") if isinstance(device.get("raw"), dict) else {}
        manufacturers = providers(device)
        # Protect every native endpoint, even disabled ones or overlapping HA IDs.
        if any(value.casefold().startswith("native:") for value in ids) or "alexa device management" in manufacturers:
            continue
        legacy = raw.get("legacyAppliance") if isinstance(raw.get("legacyAppliance"), dict) else {}
        description = str(raw.get("description") or legacy.get("description") or device.get("description") or "").strip()
        via_ha = description.casefold().endswith(" via home assistant")
        if not via_ha and "home assistant" not in manufacturers:
            continue
        key = (str(device.get("source") or ""), str(device.get("appliance_id") or device.get("serial") or ""))
        if not key[1] or key in seen:
            continue
        seen.add(key)
        endpoint_id = None
        entity = description[:-len(" via Home Assistant")] if via_ha else ""
        if _ENTITY.fullmatch(entity):
            endpoint_id = entity.replace(".", "#", 1)
        else:
            for field in ("endpointId", "entityId"):
                value = raw.get(field)
                if isinstance(value, str) and value and len(value) <= 256:
                    endpoint_id = value.removeprefix("amzn1.alexa.endpoint.")
                    break
        # DeleteReport needs the Home Assistant entity ID. Only derive it from
        # the source metadata that already positively identified this as v5.
        entity_id = None
        candidates = [entity, raw.get("entityId"), raw.get("entity_id"), raw.get("id"),
                      device.get("serial")]
        if "home assistant" in manufacturers or via_ha:
            entity_id = next((value.strip().lower() for value in candidates
                              if isinstance(value, str) and _ENTITY.fullmatch(value.strip())), None)
        targets.append({"device": device, "endpoint_id": endpoint_id,
                        "entity_id": entity_id, "kind": "legacy"})
    return targets


def selection_targets(devices, native):
    """Keep selected IDs; remove confirmed v5 and inactive managed native IDs."""
    active = {item["endpointId"] for item in endpoints(native)}
    configured = {"native:" + key for key in native["devices"]}
    old = {id(target["device"]): target for target in legacy_targets(devices)}
    targets, seen = [], set()
    for device in devices:
        if device.get("source") == "echo":
            continue
        ids = identifiers(device)
        if ids & active:
            continue
        native_ids = {value for value in ids if value.startswith("native:")}
        managed = native_ids & configured
        if "alexa device management" in providers(device):
            managed |= native_ids
        target = old.get(id(device))
        if managed:
            target = {"device": device, "endpoint_id": sorted(managed)[0],
                      "native_ids": sorted(managed), "kind": "unselected_native"}
        if target is None:
            continue
        key = (device.get("source"), device.get("appliance_id") or device.get("serial"))
        if not key[1] or key in seen:
            continue
        seen.add(key)
        targets.append(target)
    return targets


async def cleanup_legacy(server, native=None):
    """Delete only confirmed old endpoints and verify with fresh Amazon inventory."""
    async with _CLEANUP_LOCK:
        if not server.is_configured():
            return write_status(inventory_verified=False, legacy_verified=False, selection_verified=False,
                                legacy_error="Alexa-Sitzung fehlt; unerwünschte Geräte können nicht gelöscht werden.")
        inventory, warnings = await server._fetch_devices_from_alexa(server.session_data())
        if warnings and not inventory:
            # Do not guess from a stale cache when no fresh devices were read.
            return write_status(inventory_verified=False, legacy_verified=False, selection_verified=False,
                                legacy_error="Alexa-Bestand nicht vollständig abrufbar; Bereinigung wird wiederholt.")
        targets = legacy_targets(inventory) if native is None else selection_targets(inventory, native)
        failures = []
        removed = {"legacy": 0, "unselected_native": 0}
        # Retire old HA Smart Home skill endpoints through HA's supported
        # DeleteReport path. Alexa's private endpoint mutations often return
        # 404 for these legacy records, while an accepted report is still only
        # a request: a fresh Alexa inventory must confirm actual removal.
        report_accepted = set()
        report_error = None
        legacy_entities = sorted({item["entity_id"] for item in targets
                                  if item["kind"] == "legacy" and item.get("entity_id")})
        if legacy_entities:
            try:
                # The configured Home Assistant service is the authorization
                # boundary. The add-on's discovery toggle must not strand old
                # v5 records when the official service is already available.
                if await support._service_available():
                    current_config = selection_config() if native is not None else None
                    report_entities = [
                        target["entity_id"] for target in targets
                        if target["kind"] == "legacy" and target.get("entity_id")
                        and (current_config is None or selection_targets([target["device"]], current_config))
                    ]
                    if report_entities:
                        http, body = await support._call_sync_service({"delete": sorted(set(report_entities))})
                        response = support._service_response(body)
                        if 200 <= http < 300 and response.get("ok"):
                            report_accepted = set(report_entities)
                        else:
                            report_error = "Offizieller Alexa-DeleteReport wurde nicht angenommen."
                else:
                    report_error = "Home-Assistant-Alexa-Abgleichsdienst ist nicht verfügbar."
            except Exception:
                report_error = "Offizieller Alexa-DeleteReport konnte nicht gesendet werden."
        semaphore = asyncio.Semaphore(4)
        async def delete_one(target):
            item = target["device"]
            if target.get("kind") == "legacy" and target.get("entity_id") in report_accepted:
                return
            try:
                async with semaphore:
                    # A user may reselect an endpoint while inventory is loading.
                    if native is not None and not selection_targets([item], selection_config()):
                        return
                    await server._delete_target(item, server.session_data())
                removed[target["kind"]] += 1
            except Exception:
                failures.append({"name": str(item.get("name") or "Altgerät"),
                                 "error": "Alexa-Löschung fehlgeschlagen; erneuter Versuch beim nächsten Abgleich."})
        await asyncio.gather(*(delete_one(target) for target in targets))
        # A successful mutation response alone is not proof of deletion.
        fresh, fresh_warnings = await server._fetch_devices_from_alexa(server.session_data())
        if not fresh_warnings:
            server._DEVICES_CACHE.update(devices=fresh, updated_at=time.time(), warnings=[])
            server._persist_devices_cache()
        if fresh_warnings:
            remaining = targets
        else:
            remaining = legacy_targets(fresh) if native is None else selection_targets(fresh, selection_config())
        legacy = [item for item in remaining if item["kind"] == "legacy"]
        inactive = [item for item in remaining if item["kind"] == "unselected_native"]
        return write_status(legacy_deleted=removed["legacy"], legacy_remaining=len(legacy),
                            legacy_delete_report_accepted=sorted(report_accepted),
                            legacy_delete_report_error=report_error,
                            unselected_native_deleted=removed["unselected_native"],
                            unselected_native_remaining=len(inactive),
                            unselected_native_ids=sorted({value for item in inactive for value in item["native_ids"]}),
                            selection_deleted=sum(removed.values()), selection_remaining=len(remaining),
                            selection_verified=not fresh_warnings and not remaining,
                            inventory_verified=not fresh_warnings,
                            legacy_failures=failures,
                            legacy_error=("Alexa-Löschungen noch nicht bestätigt." if remaining or fresh_warnings else None),
                            legacy_verified=not fresh_warnings and not legacy)


def _endpoint_fingerprints(items):
    return {item["endpointId"]: hashlib.sha256(
        json.dumps(item, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest() for item in items}


async def publish_native(force=False, endpoint_ids=None):
    """Send only changed endpoints; an explicit scoped request can resend one."""
    async with _REPORT_LOCK:
        native = selection_config()
        status = read_status()
        current, active_ids, deleted, fingerprint = _publication_fingerprint(native, status)
        hashes = _endpoint_fingerprints(current)
        saved = status.get("published_endpoint_hashes")
        if not isinstance(saved, dict):
            # A matching old all-endpoint fingerprint is proof that these exact
            # descriptors were accepted; bootstrap without a duplicate report.
            if status.get("published_revision") == fingerprint:
                saved = dict(hashes)
                sent_deletes = set(deleted)
            else:
                saved = {}
                sent_deletes = set()
        else:
            saved = dict(saved)
            sent_deletes = set(status.get("published_deleted_ids") or []) & deleted
        scoped = endpoint_ids is not None
        selected = set(endpoint_ids or []) if scoped else active_ids
        if scoped and (not selected or not selected <= active_ids):
            raise ValueError("Nur aktive native Endpunkte können einzeln aktualisiert werden.")
        updates = [item for item in current if item["endpointId"] in selected
                   and (force or saved.get(item["endpointId"]) != hashes[item["endpointId"]])]
        removals = set() if scoped else deleted - sent_deletes
        if not updates and not removals:
            values = {"published_endpoint_hashes": saved, "published_deleted_ids": sorted(sent_deletes),
                      "publish_error": None, "last_report_updates": 0, "last_report_deletes": 0}
            if not scoped:
                values.update(published_revision=fingerprint, published_ids=sorted(active_ids))
            return write_status(**values)
        settings = support._event_settings(ha_export.CONFIG_STORE.load())
        if not settings["enabled"]:
            return write_status(publish_error="Alexa Event Gateway ist deaktiviert; v6-Anmeldung steht aus.")
        component = support.deploy_component()
        if component["restart_required"]:
            return write_status(publish_error="v6-Abgleichsdienst aktualisiert. HA neu starten, dann erneut abgleichen.",
                                restart_required=True)
        if not await support._service_available():
            return write_status(publish_error="HA-Abgleichsdienst fehlt. In den Einstellungen Alexa-Abgleich aktivieren und speichern; danach HA neu starten.")
        try:
            http, body = await support._call_sync_service({
                "native_endpoints": updates, "delete_endpoint_ids": sorted(removals),
                "add_or_update": [], "delete": [], "entity_config": {},
            })
            result = support._service_response(body)
        except Exception:
            return write_status(publish_error="HA-/Alexa-Abgleich nicht erreichbar; bitte manuell erneut versuchen.")
        if http != 200 or not result.get("ok"):
            # Persist accepted batches even when another batch failed. A retry
            # then sends only the rejected endpoints. Older HA components do
            # not report endpoint_ids; those batches remain pending safely.
            accepted_updates, accepted_deletes = set(), set()
            for batch in result.get("native_reports", []):
                if not isinstance(batch, dict) or batch.get("accepted") is not True:
                    continue
                ids = set(x for x in batch.get("endpoint_ids", []) if isinstance(x, str))
                if batch.get("name") == "AddOrUpdateReport":
                    accepted_updates |= ids & {item["endpointId"] for item in updates}
                elif batch.get("name") == "DeleteReport":
                    accepted_deletes |= ids & removals
            for endpoint_id in accepted_updates:
                saved[endpoint_id] = hashes[endpoint_id]
            for endpoint_id in accepted_deletes:
                saved.pop(endpoint_id, None)
            if accepted_updates or accepted_deletes:
                write_status(published_endpoint_hashes=saved,
                             published_deleted_ids=sorted(sent_deletes | accepted_deletes))
            if http == 400:
                return write_status(publish_error="v6-Abgleichsdienst ist noch nicht geladen. HA neu starten.", restart_required=True)
            rejected = [str(report.get("status")) for report in result.get("native_reports", [])
                        if isinstance(report, dict) and report.get("accepted") is False
                        and isinstance(report.get("status"), int)]
            failed_ids = [endpoint_id for report in result.get("native_reports", [])
                          if isinstance(report, dict) and report.get("accepted") is False
                          for endpoint_id in report.get("endpoint_ids", []) if isinstance(endpoint_id, str)]
            detail = f" (HTTP {', '.join(rejected)})" if rejected else ""
            if failed_ids:
                detail += " Betroffene Endpunkte: " + ", ".join(failed_ids[:5])
                if len(failed_ids) > 5:
                    detail += f" und {len(failed_ids) - 5} weitere"
            return write_status(publish_error=(result.get("error") or "Alexa hat den v6-Report nicht angenommen") + detail,
                                publish_result=result, restart_required=bool(result.get("restart_required")))
        for item in updates:
            saved[item["endpointId"]] = hashes[item["endpointId"]]
        for endpoint_id in removals:
            saved.pop(endpoint_id, None)
        values = dict(publish_error=None, publish_result=result,
                      published_endpoint_hashes=saved,
                      published_deleted_ids=sorted(sent_deletes | removals),
                      last_report_updates=len(updates), last_report_deletes=len(removals),
                      published_at=int(time.time()), restart_required=False)
        if not scoped:
            values.update(published_revision=fingerprint, published_ids=sorted(active_ids))
        return write_status(**values)


async def reconcile(server, force=False, endpoint_ids=None):
    # A device-only action must never clean up unrelated endpoints.
    if endpoint_ids is None:
        try:
            # Migrate the old aggregate fingerprint before a fresh inventory
            # can change the set of observed orphan IDs.
            native = selection_config()
            old_status = read_status()
            old_items, _ids, old_deleted, old_revision = _publication_fingerprint(native, old_status)
            if (not isinstance(old_status.get("published_endpoint_hashes"), dict)
                    and old_status.get("published_revision") == old_revision):
                write_status(published_endpoint_hashes=_endpoint_fingerprints(old_items),
                             published_deleted_ids=sorted(old_deleted))
            await cleanup_legacy(server, native)
        except Exception:
            write_status(inventory_verified=False, selection_verified=False, legacy_verified=False,
                         legacy_error="Auswahl/Bereinigung nicht prüfbar; keine weitere Löschung.")
    try:
        status = read_status()
        if server.is_configured() and status.get("inventory_verified"):
            expected = {item["endpointId"] for item in endpoints(selection_config())}
            observed = set().union(*(identifiers(item) for item in server._DEVICES_CACHE.get("devices", [])))
            write_status(native_observed=len(expected & observed), native_pending=len(expected - observed))
        await publish_native(force, endpoint_ids)
        if server.is_configured() and not read_status().get("publish_error"):
            fresh, warnings = await server._fetch_devices_from_alexa(server.session_data())
            if not warnings:
                server._DEVICES_CACHE.update(devices=fresh, updated_at=time.time(), warnings=[])
                server._persist_devices_cache()
                expected = {item["endpointId"] for item in endpoints(selection_config())}
                observed = set().union(*(identifiers(item) for item in fresh))
                write_status(native_observed=len(expected & observed), native_pending=len(expected - observed))
    except Exception:
        write_status(publish_error="v6-Konfiguration oder Abgleich ungültig; Veröffentlichung blockiert.")
    return read_status()


def install(app, server):
    state = {"job": None, "edit_pauses": {}}

    async def pause_for_edit(request):
        """Enter edit mode immediately; a running explicit sync may finish."""
        try:
            body = await request.json()
        except (ValueError, TypeError):
            return web.json_response({"error": "Ungültige JSON-Daten."}, status=400)
        client_id = body.get("client_id") if isinstance(body, dict) else None
        if not isinstance(client_id, str) or not client_id.strip() or len(client_id) > 120:
            return web.json_response({"error": "Ungültige Bearbeitungssitzung."}, status=400)
        _active_edit_pauses(state)[client_id] = time.time() + EDIT_PAUSE_LEASE_SECONDS
        task = state["job"]
        return web.json_response({"paused": True, "running": bool(task and not task.done())})

    async def resume_after_edit(request):
        try:
            body = await request.json()
        except (ValueError, TypeError):
            return web.json_response({"error": "Ungültige JSON-Daten."}, status=400)
        client_id = body.get("client_id") if isinstance(body, dict) else None
        if not isinstance(client_id, str) or not client_id.strip() or len(client_id) > 120:
            return web.json_response({"error": "Ungültige Bearbeitungssitzung."}, status=400)
        pauses = _active_edit_pauses(state)
        pauses.pop(client_id, None)
        return web.json_response({"paused": bool(pauses), "queued": False})

    async def shutdown(app):
        job = state["job"]
        if job:
            job.cancel()
            try:
                await job
            except asyncio.CancelledError:
                pass

    async def status(request):
        job = state["job"]
        failed = bool(job and job.done() and not job.cancelled() and job.exception())
        return web.json_response({"ok": True, **read_status(), "running": bool(job and not job.done()),
                                 "sync_paused": bool(_active_edit_pauses(state)),
                                 "background_error": "Alexa-Abgleich konnte nicht abgeschlossen werden." if failed else None})

    async def sync(request):
        """Queue an explicit full-delta or selected-endpoint publication."""
        try:
            body = await request.json()
        except (ValueError, TypeError):
            return web.json_response({"error": "Ungültige JSON-Daten."}, status=400)
        if not isinstance(body, dict):
            return web.json_response({"error": "Ungültige JSON-Daten."}, status=400)
        if _active_edit_pauses(state):
            return web.json_response({"error": "Bitte zuerst die Bearbeitung abschließen."}, status=409)
        job = state["job"]
        if job and not job.done():
            return web.json_response({"error": "Ein Alexa-Abgleich läuft bereits."}, status=409)
        requested = body.get("endpoint_ids")
        if requested is not None:
            if (not isinstance(requested, list) or not requested or len(requested) > 300
                    or any(not isinstance(value, str) or not value.startswith("native:") for value in requested)):
                return web.json_response({"error": "Ungültige Alexa-Endpunkte."}, status=400)
            try:
                valid_ids = {item["endpointId"] for item in endpoints(selection_config())}
            except Exception:
                return web.json_response({"error": "v6-Konfiguration ist nicht lesbar."}, status=400)
            if not set(requested) <= valid_ids:
                return web.json_response({"error": "Nur aktive Alexa-Geräte können einzeln aktualisiert werden."}, status=400)
        write_status(last_sync_scope="device" if requested is not None else "all",
                     last_report_updates=0, last_report_deletes=0)
        state["job"] = asyncio.create_task(reconcile(server, force=requested is not None, endpoint_ids=requested))
        return web.json_response({"ok": True, "queued": True,
                                  "message": "Alexa-Abgleich läuft im Hintergrund."}, status=202)

    app.on_cleanup.append(shutdown)
    app.router.add_get("/api/native-export/lifecycle", status)
    app.router.add_post("/api/native-export/lifecycle/pause", pause_for_edit)
    app.router.add_post("/api/native-export/lifecycle/resume", resume_after_edit)
    app.router.add_post("/api/native-export/sync", sync)
