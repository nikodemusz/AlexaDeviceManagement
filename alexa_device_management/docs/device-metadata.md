# Native v6 device configuration

The main editor, Lambda discovery and native AddOrUpdateReport all use
`/config/alexa_device_management/native/config.yaml` as their source of truth.
The app manifest `alexa_device_management/config.yaml` is separate.

`/data/alexa_device_management/config.json` retains connection/UI preferences
and the historical `entities` mapping. Its legacy enabled flags never export
anything and never automatically activate native endpoints.

Each key in native `devices` is a stable logical endpoint, externally prefixed
with `native:`. Multiple HA values, such as cistern liters and percentage,
remain capabilities of one device with distinct controller instances. The
device overview can explicitly group selected entities belonging to one HA
device into a named Alexa endpoint. Virtual Alexa endpoints can also combine
selected entities from different HA devices without changing Home Assistant's
device registry. They store `virtual_device: true`, `group_mode: combined`, a
synthetic `ha_device_id` beginning with `virtual:`, and `members`. The central
editor stages their creation, changes, and dissolution until the owner clicks
Finish; dissolution restores each member as an individual Alexa endpoint. The
standard export action automatically groups supported functions from one HA
device; the overview previews the Alexa name, endpoint count and functions.
Multi-output relay modules can instead be configured as separate Alexa
endpoints. Combined endpoints store `group_mode: combined`, `ha_device_id`, and
`members`. An explicit
`group_mode: separate` plus `ha_device_id` preserves a user's choice to keep
one endpoint per entity. Capability-level `enabled` flags control individual
exported functions, and `capability_names` provides friendly names for relay
controls and multiple range controllers. Numeric sensor values can be added
to a virtual endpoint as read-only RangeControllers with a chosen Alexa unit
and explicit range. Functions omitted from a saved group are removed from the native
export; reconciliation then retires endpoints no longer selected. An enabled
binding in a combined endpoint takes precedence over the same binding entity
in standalone endpoints, including those from an older configuration. Other
bindings in a standalone endpoint remain available. On a full Alexa sync, the
app retires standalone endpoints with no remaining active bindings.

Optional top-level `entity_aliases` identifies wrapper entities that control
the same physical function. For example, `light.hood_lamp: switch.hood_lamp`
reserves both IDs for the combined endpoint whenever it exports either ID.
Alias values point directly to source entities, and the original bindings
remain in the stored configuration. Unchanged
native configuration does not produce another Alexa report; failed reports
and explicit manual sync remain retryable. On explicit manual sync only,
already-enabled v6 endpoints without a saved grouping/profile override are
normalized to the standard for their Home Assistant device. This does not
activate other entities or import archived v5 selections. A temperature
helper is retired only when it is on the same registered HA device as an
active climate entity, whose thermostat capability already reports current
temperature and setpoint. Clearly named target-temperature helpers (`Sollwert`,
`Wunschtemperatur`, or an English setpoint label) on that same device are
retired for the same reason.

The editor applies domain-based standard profiles by default. Dimmable lights
use PowerController and BrightnessController, covers use the writable position
RangeController, and climate entities use ThermostatController for mode, target
setpoint and current ambient temperature. When the same HA device has a climate
entity and temperature sensor helpers, the standard grouping suggestion uses
the climate entity alone because its thermostat controller already exposes the
target and current temperature; users can opt into separate helper endpoints.
Switches use PowerController; their
Alexa display category is suggested as LIGHT, SMARTPLUG or SWITCH from the
entity/device names and class. A simple relay named as a heating valve remains
an on/off switch; a real thermostat requires a climate entity. In the group
editor, explicitly choosing “Eigene Funktionen” stores the selected controller
interfaces and marks them with `capability_mode: custom`. Returning to the
standard profile regenerates its domain defaults.

The central editor exposes the logical Alexa endpoint name separately from
each member's function name, including virtual groups. Entity Alexa types use
the HA domain/device class by default and can be overridden (for example SWITCH
to LIGHT). Capability `display_category` and `display_category_mode` preserve
member types independently within a combined endpoint. A hood with one `fan`
uses FAN as its standard endpoint category. The fan retains its main power and
speed, and auxiliary lights or switches use independently named toggle
instances. Other mixed types use OTHER when edited. Capability `read_only`
applies to every function of the edited entity;
controllers can be switched between read-only and writable access. Sensors and
numeric sensor ranges remain read-only, and playback Stop requires write
access. Read-only controls reject directives in both Lambda and the gateway.

The global editor actions stay in the sticky page header. Selecting entities
for combination is independent of their Alexa enabled flags. A contextual
action opens a preview populated with exactly those entities; additional
members can be searched or revealed. The selection is restored with the local
draft and cleared on successful staging, save or discard. HTML is served with
no-store, and JS/CSS URLs use a shared content hash so app upgrades also refresh
the browser's cached editor assets.

The native file remains disabled by default on new installations. Existing
native files retain their global and individual activation settings. Selection
is explicit; unsupported new types fail rather than falling back to v5.

Validate metadata with `schemas/native-skill.schema.json` and
`NativeSkillConfigStore.validate`. The runtime rejects more than 300 active
endpoints; disabled drafts do not count toward that limit. Native writes are
atomic and the editor requires a current revision to prevent lost updates.
No credentials, tokens or private endpoints belong in device metadata.

See [v6 deployment](dual-skill-deployment.md) for AWS and HA upgrade steps.
