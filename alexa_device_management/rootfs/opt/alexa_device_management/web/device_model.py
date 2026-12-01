"""Device-centric Alexa configuration model (independent of HA Alexa YAML export).

Schema v6 keeps legacy 'entities' intact while adding explicit Alexa endpoints.
No Amazon requests are made here: discovery/protocol translation is a later sprint.
"""
from __future__ import annotations

import re
from copy import deepcopy
from typing import Any

ENDPOINT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")
LEGACY_ENDPOINT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:#-]{0,127}$")
SUPPORTED_INTERFACES = frozenset({
    "Alexa.PowerController", "Alexa.BrightnessController",
    "Alexa.RangeController", "Alexa.ToggleController", "Alexa.PlaybackController",
    "Alexa.ContactSensor", "Alexa.MotionSensor", "Alexa.TemperatureSensor",
    "Alexa.ThermostatController",
})
INSTANCE_INTERFACES = frozenset({"Alexa.RangeController", "Alexa.ToggleController"})


class DeviceModelError(ValueError):
    """Invalid device model or ambiguous Alexa capability configuration."""


def migrate_v5_entities(entities: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Conservatively migrate enabled legacy entities, one endpoint per entity.

    Automatic physical-device grouping could merge unrelated devices. Explicit
    multi-entity grouping can be configured later without changing endpoint IDs.
    The legacy entities mapping is never modified.
    """
    devices: dict[str, dict[str, Any]] = {}
    for entity_id, settings in sorted(entities.items()):
        if not isinstance(entity_id, str) or not isinstance(settings, dict):
            continue
        if not settings.get("enabled") or "." not in entity_id:
            continue
        domain = entity_id.split(".", 1)[0]
        interface = {
            "light": "Alexa.PowerController",
            "switch": "Alexa.PowerController",
        }.get(domain)
        # Do not guess a controller for sensor, cover, climate, etc.
        bindings = ([{"interface": interface, "entity_id": entity_id}]
                    if interface else [])
        devices[f"ha:{entity_id}"] = {
            "name": str(settings.get("name") or entity_id),
            "description": str(settings.get("description") or ""),
            "display_category": str(settings.get("display_category") or "OTHER"),
            "aliases": [],
            "capabilities": bindings,
            "enabled": True,
        }
    return devices


def validate_devices(devices: Any) -> dict[str, dict[str, Any]]:
    """Validate and normalize devices without dropping future-compatible fields."""
    if not isinstance(devices, dict):
        raise DeviceModelError("devices must be an object")
    result: dict[str, dict[str, Any]] = {}
    legacy_replacements: set[str] = set()
    for endpoint_id, raw in devices.items():
        if not isinstance(endpoint_id, str) or not ENDPOINT_RE.fullmatch(endpoint_id):
            raise DeviceModelError(f"invalid endpoint ID: {endpoint_id!r}")
        if not isinstance(raw, dict):
            raise DeviceModelError(f"{endpoint_id}: device must be an object")
        name = raw.get("name")
        if not isinstance(name, str) or not name.strip() or len(name) > 128:
            raise DeviceModelError(f"{endpoint_id}: name must contain 1-128 characters")
        aliases = raw.get("aliases", [])
        if not isinstance(aliases, list) or any(
            not isinstance(a, str) or not a.strip() for a in aliases
        ):
            raise DeviceModelError(f"{endpoint_id}: aliases must be non-empty strings")
        group_mode = raw.get("group_mode")
        if group_mode is not None and group_mode not in ("combined", "separate"):
            raise DeviceModelError(f"{endpoint_id}: group_mode must be combined or separate")
        virtual_device = raw.get("virtual_device", False)
        if type(virtual_device) is not bool:
            raise DeviceModelError(f"{endpoint_id}: virtual_device must be true or false")
        if virtual_device and group_mode != "combined":
            raise DeviceModelError(f"{endpoint_id}: virtual_device requires group_mode: combined")
        if raw.get("display_category_mode") not in (None, "custom", "standard"):
            raise DeviceModelError(f"{endpoint_id}: display_category_mode must be custom or standard")
        ha_device_id = raw.get("ha_device_id")
        if ha_device_id is not None and (not isinstance(ha_device_id, str) or not ha_device_id.strip()):
            raise DeviceModelError(f"{endpoint_id}: ha_device_id must be a non-empty string")
        members = raw.get("members", [])
        if (not isinstance(members, list)
                or any(not isinstance(member, str) or not re.fullmatch(r"[a-z_]+\.[A-Za-z0-9_]+", member)
                       for member in members)
                or len(set(members)) != len(members)):
            raise DeviceModelError(f"{endpoint_id}: members must be unique Home Assistant entity IDs")
        for mapping_name in ("member_names", "member_display_categories"):
            mapping = raw.get(mapping_name, {})
            if (not isinstance(mapping, dict)
                    or any(not isinstance(entity_id, str)
                           or not re.fullmatch(r"[a-z_]+\.[A-Za-z0-9_]+", entity_id)
                           or not isinstance(value, str) or not value.strip()
                           for entity_id, value in mapping.items())):
                raise DeviceModelError(f"{endpoint_id}: {mapping_name} must map entity IDs to non-empty strings")
        replaces = raw.get("replaces_legacy_endpoint")
        if replaces is not None and (not isinstance(replaces, str) or
                                     not LEGACY_ENDPOINT_RE.fullmatch(replaces) or
                                     replaces.startswith("native:")):
            raise DeviceModelError(f"{endpoint_id}: invalid replaces_legacy_endpoint")
        capabilities = raw.get("capabilities", [])
        if not isinstance(capabilities, list):
            raise DeviceModelError(f"{endpoint_id}: capabilities must be a list")
        seen: set[tuple[str, str]] = set()
        for cap in capabilities:
            if not isinstance(cap, dict):
                raise DeviceModelError(f"{endpoint_id}: capability must be an object")
            if type(cap.get("enabled", True)) is not bool:
                raise DeviceModelError(f"{endpoint_id}: capability enabled must be true or false")
            if "read_only" in cap and type(cap["read_only"]) is not bool:
                raise DeviceModelError(f"{endpoint_id}: read_only must be true or false")
            if cap.get("read_only") is False and cap.get("interface") in {
                    "Alexa.ContactSensor", "Alexa.MotionSensor", "Alexa.TemperatureSensor"}:
                raise DeviceModelError(f"{endpoint_id}: sensors are read-only")
            if cap.get("read_only") is True and cap.get("interface") == "Alexa.PlaybackController":
                raise DeviceModelError(f"{endpoint_id}: playback requires write access")
            if cap.get("capability_mode") not in (None, "custom"):
                raise DeviceModelError(f"{endpoint_id}: capability_mode must be custom when present")
            capability_names = cap.get("capability_names")
            if capability_names is not None and (
                not isinstance(capability_names, list)
                or any(not isinstance(label, str) or not label.strip() for label in capability_names)
            ):
                raise DeviceModelError(f"{endpoint_id}: capability_names must contain non-empty strings")
            interface, entity_id = cap.get("interface"), cap.get("entity_id")
            if interface not in SUPPORTED_INTERFACES:
                raise DeviceModelError(f"{endpoint_id}: unsupported interface {interface!r}")
            if not isinstance(entity_id, str) or "." not in entity_id:
                raise DeviceModelError(f"{endpoint_id}: invalid entity_id {entity_id!r}")
            instance = cap.get("instance")
            if interface in INSTANCE_INTERFACES:
                if not isinstance(instance, str) or not instance.strip():
                    raise DeviceModelError(f"{endpoint_id}: {interface} requires instance")
            elif instance is not None:
                raise DeviceModelError(f"{endpoint_id}: {interface} cannot have instance")
            key = (interface, instance or "")
            if key in seen:
                raise DeviceModelError(f"{endpoint_id}: duplicate capability {key!r}")
            seen.add(key)
            if interface == "Alexa.RangeController":
                if not isinstance(cap.get("unit"), str) or not cap["unit"].strip():
                    raise DeviceModelError(f"{endpoint_id}: RangeController requires unit")
                if cap.get("read_only", True) is not True:
                    cover_position = entity_id.startswith("cover.") and (
                        instance == "cover.position" or str(instance).startswith("cover.position_")
                    )
                    fan_speed = entity_id.startswith("fan.") and instance == "fan.speed"
                    if not (cover_position or fan_speed):
                        raise DeviceModelError(f"{endpoint_id}: writable ranges require a cover position or fan speed")
            if interface == "Alexa.ContactSensor" and not entity_id.startswith("binary_sensor."):
                raise DeviceModelError(f"{endpoint_id}: ContactSensor requires binary_sensor")
            if interface == "Alexa.MotionSensor" and not entity_id.startswith("binary_sensor."):
                raise DeviceModelError(f"{endpoint_id}: MotionSensor requires binary_sensor")
            if interface == "Alexa.TemperatureSensor" and not entity_id.startswith(("sensor.", "climate.")):
                raise DeviceModelError(f"{endpoint_id}: TemperatureSensor requires sensor or climate")
            if interface == "Alexa.ThermostatController" and not entity_id.startswith("climate."):
                raise DeviceModelError(f"{endpoint_id}: ThermostatController requires climate")
            if interface == "Alexa.ThermostatController" and "supported_modes" in cap:
                modes = cap["supported_modes"]
                if (not isinstance(modes, list) or not modes
                        or any(not isinstance(mode, str) or mode not in {"HEAT", "COOL", "AUTO", "OFF", "ECO"} for mode in modes)
                        or len(set(modes)) != len(modes)
                        or not set(modes) & {"HEAT", "COOL"}):
                    raise DeviceModelError(f"{endpoint_id}: unsupported thermostat modes")
            if interface == "Alexa.PlaybackController":
                if not entity_id.startswith("cover.") or cap.get("supported_operations", ["Stop"]) != ["Stop"]:
                    raise DeviceModelError(f"{endpoint_id}: PlaybackController only supports cover Stop")
        if group_mode == "combined":
            if not ha_device_id or not members:
                raise DeviceModelError(f"{endpoint_id}: combined group requires ha_device_id and members")
            if set(members) != {cap["entity_id"] for cap in capabilities}:
                raise DeviceModelError(f"{endpoint_id}: members must match its capability entities")
        elif members:
            raise DeviceModelError(f"{endpoint_id}: members are only valid for a combined group")
        if replaces is not None:
            if replaces in legacy_replacements:
                raise DeviceModelError(f"{endpoint_id}: duplicate legacy replacement {replaces!r}")
            legacy_replacements.add(replaces)
        normalized = deepcopy(raw)
        normalized.setdefault("description", "")
        normalized.setdefault("display_category", "OTHER")
        normalized["aliases"] = list(aliases)
        normalized["capabilities"] = deepcopy(capabilities)
        normalized.setdefault("enabled", True)
        result[endpoint_id] = normalized
    return result


def effective_devices(config: dict[str, Any]) -> dict[str, Any]:
    """An active combined endpoint takes precedence over standalone exports."""
    devices = config.get("devices", {})
    aliases = config.get("entity_aliases", {})
    grouped = {
        aliases.get(cap["entity_id"], cap["entity_id"])
        for device in devices.values()
        if device.get("enabled", True) and device.get("group_mode") == "combined"
        for cap in device.get("capabilities", [])
        if cap.get("enabled", True)
    }
    result = {}
    for key, device in devices.items():
        caps = device.get("capabilities", [])
        if device.get("group_mode") == "combined" or not device.get("enabled", True):
            result[key] = device
            continue
        visible = [
            {**cap, "enabled": False}
            if cap.get("enabled", True) and aliases.get(cap["entity_id"], cap["entity_id"]) in grouped
            else cap
            for cap in caps
        ]
        result[key] = ({**device, "capabilities": visible,
                        "enabled": any(cap.get("enabled", True) for cap in visible)}
                       if visible != caps else device)
    return result


def device_preview(devices: dict[str, Any]) -> list[dict[str, Any]]:
    """One discovery-preview record per logical Alexa endpoint."""
    valid = validate_devices(devices)
    return [
        {"endpoint_id": endpoint_id, "name": device["name"],
         "capabilities": [deepcopy(capability) for capability in device["capabilities"]
                          if capability.get("enabled", True)]}
        for endpoint_id, device in sorted(valid.items())
        if device.get("enabled", True)
        and any(capability.get("enabled", True) for capability in device["capabilities"])
    ]
