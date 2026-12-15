# Data types

These tables describe the values sent to and returned by the SDK. An array represents a sequence. Use the Python signature of each method for its input types. A nullable value can be `None`. See [results and errors](../results.md) for how to handle missing readings.

[AccountState](#accountstate) · [AccountStatus](#accountstatus) · [AircraftState](#aircraftstate) · [AircraftStatus](#aircraftstatus) · [Alert](#alert) · [Alerts](#alerts) · [AppManifest](#appmanifest) · [AppsState](#appsstate) · [AppsStatus](#appsstatus) · [BlockedInterval](#blockedinterval) · [CameraDevice](#cameradevice) · [CameraMode](#cameramode) · [CameraState](#camerastate) · [CameraStatus](#camerastatus) · [CompanionOverlay](#companionoverlay) · [CompanionState](#companionstate) · [CompanionStatus](#companionstatus) · [ControllerStatus](#controllerstatus) · [Coordinate](#coordinate) · [DebugState](#debugstate) · [DebugStatus](#debugstatus) · [DepthGrid](#depthgrid) · [DepthProbe](#depthprobe) · [Detection](#detection) · [DetectionBox](#detectionbox) · [Detections](#detections) · [DeveloperConnection](#developerconnection) · [DevicesState](#devicesstate) · [DevicesStatus](#devicesstatus) · [DiscoveryState](#discoverystate) · [DiscoveryStatus](#discoverystatus) · [Firmware](#firmware) · [FleetAircraft](#fleetaircraft) · [FleetState](#fleetstate) · [FleetStatus](#fleetstatus) · [FleetTiming](#fleettiming) · [FleetTimingReading](#fleettimingreading) · [FlightStatus](#flightstatus) · [Frame](#frame) · [FrameRef](#frameref) · [GpsPoint](#gpspoint) · [InstalledApp](#installedapp) · [JoystickState](#joystickstate) · [JoystickStatus](#joystickstatus) · [Library](#library) · [MapState](#mapstate) · [MapStatus](#mapstatus) · [Mark](#mark) · [MissionStatus](#missionstatus) · [MotionState](#motionstate) · [MotionStatus](#motionstatus) · [Nearby](#nearby) · [Operation](#operation) · [OverlayStatus](#overlaystatus) · [Overlays](#overlays) · [PairingState](#pairingstate) · [PairingStatus](#pairingstatus) · [Peer](#peer) · [Place](#place) · [PlaceSearchState](#placesearchstate) · [PlaceSearchStatus](#placesearchstatus) · [PlannerState](#plannerstate) · [PlannerStatus](#plannerstatus) · [Playback](#playback) · [Point](#point) · [Preferences](#preferences) · [ProfileState](#profilestate) · [ProfileStatus](#profilestatus) · [RecordingsState](#recordingsstate) · [RecordingsStatus](#recordingsstatus) · [ReviewState](#reviewstate) · [ReviewStatus](#reviewstatus) · [RosterState](#rosterstate) · [RosterStatus](#rosterstatus) · [RouteSummary](#routesummary) · [ScreenState](#screenstate) · [ScreenStatus](#screenstatus) · [SettingsState](#settingsstate) · [SettingsStatus](#settingsstatus) · [Snapshot](#snapshot) · [Telemetry](#telemetry) · [TunerState](#tunerstate) · [TunerStatus](#tunerstatus) · [UpdatesState](#updatesstate) · [UpdatesStatus](#updatesstatus) · [Waypoint](#waypoint) · [WifiNetwork](#wifinetwork) · [WifiState](#wifistate) · [WifiStatus](#wifistatus)

## AccountState

Sign-in, verification and controller admission state. No tokens are returned.

| Field | Value | Limits |
| --- | --- | --- |
| `admitted` | `bool` | — |
| `verified` | `bool` | — |
| `checking` | `bool` | — |
| `busy` | `bool` | — |
| `signing_in` | `bool` | — |
| `signed_in` | `bool` or `None` | — |
| `display_name` | `str` or `None` | — |
| `email` | `str` or `None` | — |
| `configured` | `bool` or `None` | — |
| `error` | `str` or `None` | — |

## AccountStatus

Result of account.status(). Call require() to get AccountState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`AccountState`](#accountstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## AircraftState

Aircraft setup and binding state. setup contains the complete firmware response.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `armed` | `bool` or `None` | — |
| `busy` | `bool` | — |
| `message` | `str` or `None` | — |
| `blackbox` | `str` or `None` | — |
| `navigation` | `str` or `None` | — |
| `can_change` | `bool` | — |
| `can_erase` | `bool` | — |
| `binding` | `str` | — |
| `can_bind` | `bool` | — |
| `linked` | `bool` | — |
| `setup` | mapping to `object` or `None` | — |

## AircraftStatus

Result of aircraft.status(). Call require() to get AircraftState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`AircraftState`](#aircraftstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Alert

One current or historical controller notice, keyed by source and cause.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `severity` | `str` | — |
| `message` | `str` | — |
| `active` | `bool` | — |
| `occurrences` | `int` | — |
| `observed_at` | `str` | — |

## Alerts

The same bounded alert history the controller displays.

| Field | Value | Limits |
| --- | --- | --- |
| `items` | array of [`Alert`](#alert) | — |

## AppManifest

Tile details and requested access. Installation never grants permission.

| Field | Value | Limits |
| --- | --- | --- |
| `name` | `str` | min characters 1, max characters 40 |
| `entrypoint` | `str` | max characters 96, pattern `^[A-Za-z0-9_][A-Za-z0-9_.-]{0,92}\.py$` |
| `description` | `str` | max characters 160 |
| `icon` | `'code'`, `'orbit'`, `'timer'`, `'aperture'`, `'scan-line'`, `'notebook-text'`, `'map-pinned'`, `'map'`, `'map-pin'`, `'map-pin-plus'`, `'map-pin-house'`, `'map-plus'`, `'camera'`, `'video'`, `'image'`, `'focus'`, `'eye'`, `'layers'`, `'route'`, `'navigation'`, `'compass'`, `'chart-line'`, `'activity'`, `'radio'`, `'cloud'`, `'box'`, `'zap'` | — |
| `version` | `str` | min characters 1, max characters 24, pattern `^[A-Za-z0-9_.-]+$` |
| `permissions` | array of `str` | min items 1, max items 16 |
| `targets` | array of `str` | min items 1, max items 16 |
| `seconds` | `int` | min 1, max 3600 |

## AppsState

Apps visible on Home and the name and elapsed seconds of the running script.

| Field | Value | Limits |
| --- | --- | --- |
| `installed` | array of [`InstalledApp`](#installedapp) | — |
| `running` | `str` or `None` | — |
| `elapsed_s` | `int` or `None` | — |

## AppsStatus

App metadata only. Upload codes and the Run once decision stay on the controller.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`AppsState`](#appsstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## BlockedInterval

An interval on a plan leg, with fractional start and end and its map source.

| Field | Value | Limits |
| --- | --- | --- |
| `leg` | `int` | — |
| `start` | `number` | — |
| `end` | `number` | — |
| `source` | `str` | — |

## CameraDevice

One local camera. Use id with camera.select(), not the display name.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `name` | `str` | — |
| `default` | `bool` | — |
| `csi` | `bool` | — |

## CameraMode

A supported physical capture mode. The SDK returns clean RGBA8 or JPEG.

| Field | Value | Limits |
| --- | --- | --- |
| `width` | `int` | — |
| `height` | `int` | — |
| `fps` | `int` | — |
| `format` | `str` | — |

## CameraState

The Fly source and epoch, plus local capture and inference settings.

Device and mode details describe the local controller. Use frame.source,
frame.width and frame.height for the actual image delivered to this script.

| Field | Value | Limits |
| --- | --- | --- |
| `source` | `str` | — |
| `epoch` | `str` | — |
| `devices` | array of [`CameraDevice`](#cameradevice) | — |
| `modes` | array of [`CameraMode`](#cameramode) | — |
| `device_id` | `str` or `None` | — |
| `mode_index` | `int` or `None` | — |
| `open` | `bool` | — |
| `fresh` | `bool` | — |
| `width` | `int` | — |
| `height` | `int` | — |
| `fps` | `int` | — |
| `sequence` | `int` | — |
| `errors` | `int` | — |
| `busy` | `bool` | — |
| `message` | `str` | — |
| `detection` | `str` | — |
| `depth` | `str` | — |
| `opacity` | `number` | min 0, max 1 |

## CameraStatus

Current Fly source and local capture settings, with the preview age.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`CameraState`](#camerastate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## CompanionOverlay

Optional matched companion boxes or a smaller, straight-alpha RGBA mask.

| Field | Value | Limits |
| --- | --- | --- |
| `age_ms` | `int` | — |
| `boxes` | array of [`DetectionBox`](#detectionbox) | — |
| `mask_width` | `int` | — |
| `mask_height` | `int` | — |
| `mask_rgba` | `bytes` | — |

## CompanionState

Compute Companion link, visualization and capture age in milliseconds.

| Field | Value | Limits |
| --- | --- | --- |
| `companion` | `str` or `None` | — |
| `fps` | `number` or `None` | — |
| `capture_age_ms` | `int` or `None` | — |
| `visualization` | `str` or `None` | — |
| `opacity` | `number` | — |

## CompanionStatus

Result of companion.status(). Call require() to get CompanionState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`CompanionState`](#companionstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## ControllerStatus

Latest controller state. `armed=None` means fresh arm evidence is missing.

| Field | Value | Limits |
| --- | --- | --- |
| `admitted` | `bool` | — |
| `backend_ready` | `bool` | — |
| `page` | `str` or `None` | — |
| `linked` | `bool` | — |
| `armed` | `bool` or `None` | — |
| `readiness` | `str` | — |
| `target` | `str` | — |
| `camera` | `str` or `None` | — |
| `generation` | `int` | — |

## Coordinate

One WGS84 position on a geographic mission map.

| Field | Value | Limits |
| --- | --- | --- |
| `latitude` | `number` | min -85.051128779807, max 85.051128779807 |
| `longitude` | `number` | min -180, max 180 |

## DebugState

Status from the optional development panel.

| Field | Value | Limits |
| --- | --- | --- |
| `ipv4` | `str` or `None` | — |
| `error` | `str` or `None` | — |
| `can_stop` | `bool` | — |
| `stop` | `str` | — |

## DebugStatus

Result of debug.status(). Call require() to get DebugState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`DebugState`](#debugstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## DepthGrid

A display-only depth estimate. An unavailable reading is never zero metres.

| Field | Value | Limits |
| --- | --- | --- |
| `phase` | `str` | — |
| `message` | `str` | — |
| `sequence` | `str` | — |
| `identity` | `str` | — |
| `age_ms` | `int` | — |
| `width` | `int` | min 1, max 64 |
| `height` | `int` | min 1, max 36 |
| `centimeters` | array of `int` or `None` | — |

## DepthProbe

Current normalized probe position in the visible Fly viewport.

| Field | Value | Limits |
| --- | --- | --- |
| `x` | `number` | min 0, max 1 |
| `y` | `number` | min 0, max 1 |

## Detection

A local inference result normalized to the clean, uncropped source.

| Field | Value | Limits |
| --- | --- | --- |
| `left` | `number` | min 0, max 1 |
| `top` | `number` | min 0, max 1 |
| `right` | `number` | min 0, max 1 |
| `bottom` | `number` | min 0, max 1 |
| `class_id` | `int` | — |
| `confidence` | `number` | min 0, max 1 |

## DetectionBox

An independently timed companion outline in source-normalized coordinates.

| Field | Value | Limits |
| --- | --- | --- |
| `left` | `number` | min 0, max 1 |
| `top` | `number` | min 0, max 1 |
| `right` | `number` | min 0, max 1 |
| `bottom` | `number` | min 0, max 1 |
| `rgb` | array of `int` | — |

## Detections

Latest local detector result with its own capture identity and age.

| Field | Value | Limits |
| --- | --- | --- |
| `phase` | `str` | — |
| `message` | `str` | — |
| `sequence` | `str` | — |
| `identity` | `str` | — |
| `age_ms` | `int` | — |
| `width` | `int` | — |
| `height` | `int` | — |
| `boxes` | array of [`Detection`](#detection) | — |

## DeveloperConnection

One expiring access approval. Deployment permission is separate.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `name` | `str` | — |
| `expires_at` | `str` | — |
| `deployment` | `bool` | — |

## DevicesState

Known hardware and firmware identities for this controller.

| Field | Value | Limits |
| --- | --- | --- |
| `transmitter` | [`Firmware`](#firmware) or `None` | — |
| `receiver` | [`Firmware`](#firmware) or `None` | — |
| `flight_controller` | [`Firmware`](#firmware) or `None` | — |

## DevicesStatus

Result of controller.devices(). Call require() to get DevicesState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`DevicesState`](#devicesstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## DiscoveryState

Nearby controllers, active invitation, and enrollment. PINs stay on screen.

| Field | Value | Limits |
| --- | --- | --- |
| `busy` | `bool` | — |
| `error` | `str` or `None` | — |
| `address` | `str` or `None` | — |
| `parent` | `str` or `None` | — |
| `fingerprint` | `str` or `None` | — |
| `companion` | `str` or `None` | — |
| `inviting` | `bool` | — |
| `inviting_companion` | `bool` | — |
| `expires_at` | `str` or `None` | — |
| `nearby` | array of [`Nearby`](#nearby) | — |

## DiscoveryStatus

Result of nodes.discovery(). Call require() to get DiscoveryState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`DiscoveryState`](#discoverystate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Firmware

A component identity reported by the backend.

| Field | Value | Limits |
| --- | --- | --- |
| `name` | `str` | — |
| `firmware` | `str` or `None` | — |
| `hardware` | `str` or `None` | — |
| `serial` | `int` or `None` | — |

## FleetAircraft

An individual report. Check stale and attention before using the phase.

| Field | Value | Limits |
| --- | --- | --- |
| `phase` | `str` or `None` | — |
| `index` | `int` or `None` | — |
| `stale` | `bool` | — |
| `attention` | `bool` | — |
| `note` | `str` | — |
| `starts_in_ms` | `int` or `None` | — |

## FleetState

Fleet assignment and per-aircraft progress. run_nodes records the original recipients.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` or `None` | — |
| `local_node` | `str` or `None` | — |
| `peers` | array of `str` | — |
| `run` | `str` | — |
| `nodes` | mapping to `str` | — |
| `run_nodes` | mapping to `str` | — |
| `stage` | `str` | — |
| `can_start` | `bool` | — |
| `can_stop` | `bool` | — |
| `pending_local_start` | `bool` | — |
| `message` | `str` | — |
| `roster_error` | `str` or `None` | — |
| `timing` | [`FleetTiming`](#fleettiming) or `None` | — |
| `aircraft` | mapping to [`FleetAircraft`](#fleetaircraft) | — |

## FleetStatus

Result of fleet.status(). Call require() to get FleetState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`FleetState`](#fleetstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## FleetTiming

Last timing check across the selected assignments.

| Field | Value | Limits |
| --- | --- | --- |
| `running` | `bool` | — |
| `failed` | `bool` | — |
| `readings` | array of [`FleetTimingReading`](#fleettimingreading) | — |

## FleetTimingReading

Clock estimate for a selected controller, in microseconds.

| Field | Value | Limits |
| --- | --- | --- |
| `node` | `str` | — |
| `received` | `bool` | — |
| `acknowledged` | `bool` | — |
| `offset_us` | `int` or `None` | — |
| `uncertainty_us` | `int` or `None` | — |
| `error` | `str` or `None` | — |

## FlightStatus

Local aircraft controls. Check the selected target before acting.

| Field | Value | Limits |
| --- | --- | --- |
| `armed` | `bool` or `None` | — |
| `airborne` | `bool` | — |
| `can_takeoff` | `bool` | — |
| `can_land` | `bool` | — |
| `can_return_home` | `bool` | — |
| `can_disarm` | `bool` | — |
| `pending` | `str` or `None` | — |
| `speed_preset` | `str` or `None` | — |
| `stick_source` | `str` or `None` | — |
| `message` | `str` | — |

## Frame

Clean pixels from the active source, before HUD and inference overlays.

RGBA8 is tightly packed in row order. JPEG contains one encoded peer image.
`sequence` counts delivery requests for one generation. Local images also
carry the native capture_sequence and capture_timestamp_ms in that camera's
own time base. Those fields and age_ms are absent for peer JPEGs. The host's
published_at_ns is a Unix clock reading, independent of the camera clock.
Holding this value never blocks the camera.

| Field | Value | Limits |
| --- | --- | --- |
| `source` | `str` | — |
| `generation` | `str` | — |
| `sequence` | `int` | — |
| `width` | `int` | — |
| `height` | `int` | — |
| `format` | `'rgba8'`, `'jpeg'` | — |
| `age_ms` | `int` or `None` | — |
| `pixels` | `bytes` | — |
| `companion` | [`CompanionOverlay`](#companionoverlay) or `None` | — |
| `capture_sequence` | `int` or `None` | — |
| `capture_timestamp_ms` | `number` or `None` | — |
| `published_at_ns` | `int` or `None` | — |

## FrameRef

Identity of one delivered frame. Never send its pixel payload back.

| Field | Value | Limits |
| --- | --- | --- |
| `source` | `str` | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |
| `generation` | `str` | min characters 1, max characters 128 |
| `sequence` | `int` | — |

## GpsPoint

WGS84 waypoint. An absent terrain override inherits the route setting.

| Field | Value | Limits |
| --- | --- | --- |
| `latitude` | `number` | min -85.051128779807, max 85.051128779807 |
| `longitude` | `number` | min -180, max 180 |
| `height_m` | `number` | min 0.3, max 3 |
| `terrain_follow` | `bool` or `None` | — |
| `padding_m` | `number` | min 0, max 10 |
| `heading` | `'route'`, `'manual'`, `'custom'`, `'poi'` | — |
| `yaw_deg` | `number` or `None` | — |
| `poi_latitude` | `number` or `None` | — |
| `poi_longitude` | `number` or `None` | — |

## InstalledApp

An immutable source identity and its app metadata. No executable bytes.

| Field | Value | Limits |
| --- | --- | --- |
| `manifest` | [`AppManifest`](#appmanifest) | — |
| `sha256` | `str` | pattern `^[0-9a-f]{64}$` |
| `size` | `int` | min 1, max 1048576 |

## JoystickState

Physical inputs and device-local draft. sticks is mapped roll, pitch, signed climb, yaw.

| Field | Value | Limits |
| --- | --- | --- |
| `live` | `bool` | — |
| `disarmed` | `bool` | — |
| `busy` | `bool` | — |
| `spi` | `bool` | — |
| `profiles` | array of `str` | — |
| `selected` | `str` or `None` | — |
| `can_select` | `bool` | — |
| `dirty` | `bool` | — |
| `message` | `str` | — |
| `notice` | `str` or `None` | — |
| `raw` | array of `int` or `None` or `None` | — |
| `sticks` | array of `number` or `None` | — |
| `switch` | `int` or `None` | — |
| `toggle` | `bool` or `None` | — |
| `commands` | array of `number` or `None` | — |
| `settings` | mapping to `object` or `None` | — |
| `profile` | mapping to `object` or `None` | — |

## JoystickStatus

Result of joysticks.status(). Call require() to get JoystickState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`JoystickState`](#joystickstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Library

Routes saved by the controller, including three-aircraft fleet drafts.

| Field | Value | Limits |
| --- | --- | --- |
| `routes` | array of [`RouteSummary`](#routesummary) | — |
| `selected_id` | `str` or `None` | — |
| `loaded` | `bool` | — |
| `fleet_loaded` | `bool` | — |

## MapState

The visible map and the gestures supported in this particular view.

Center coordinates refer to the map raster. Bearing and tilt are radians.
A missing layer toggle is different from a layer that is switched off.

| Field | Value | Limits |
| --- | --- | --- |
| `kind` | `str` | — |
| `expanded` | `bool` | — |
| `target` | `str` | — |
| `zoom` | `number` or `None` | — |
| `center_x` | `number` or `None` | — |
| `center_y` | `number` or `None` | — |
| `bearing_rad` | `number` or `None` | — |
| `tilt_rad` | `number` or `None` | — |
| `satellite` | `bool` or `None` | — |
| `terrain` | `bool` or `None` | — |
| `loading` | `bool` | — |
| `attribution` | `str` or `None` | — |
| `expanded_credits` | `bool` or `None` | — |
| `point_size` | `int` or `None` | — |
| `actions` | array of `str` | — |

## MapStatus

The map surface may be absent. Use require().actions to find available gestures.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`MapState`](#mapstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Mark

A labelled stroke or marker. Use box(), dot(), label(), or line().

| Field | Value | Limits |
| --- | --- | --- |
| `kind` | `'box'`, `'dot'`, `'label'`, `'line'`, `'polygon'` | — |
| `points` | array of [`Point`](#point) | min items 1, max items 128 |
| `text` | `str` | max characters 48 |
| `color` | `'cyan'`, `'lime'`, `'amber'`, `'magenta'`, `'white'`, `'blue'` | — |
| `width` | `number` | min 1, max 6 |
| `radius` | `number` | min 2, max 24 |

## MissionStatus

The controller's last mission report. Waypoint indices start at zero.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` or `None` | — |
| `run_id` | `int` | — |
| `phase` | `str` | — |
| `waypoint_index` | `int` | — |
| `message` | `str` | — |

## MotionState

Selected speed preset editor, with SI units and the current basis revision.

| Field | Value | Limits |
| --- | --- | --- |
| `phase` | `str` | — |
| `message` | `str` | — |
| `available` | `bool` | — |
| `speed_mps` | `number` or `None` | — |
| `acceleration_mps2` | `number` or `None` | — |
| `jerk_mps3` | `number` or `None` | — |
| `feel` | `str` or `None` | — |
| `can_save` | `bool` | — |
| `revision` | `str` or `None` | — |

## MotionStatus

Result of motion.status(). Call require() to get MotionState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`MotionState`](#motionstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Nearby

A discovery result. Identity is checked during enrollment.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `address` | `str` | — |

## Operation

Evidence from an action. Publication alone cannot establish completion.

`await op.wait()` follows pending host work. Inspect `stage` afterward.
Use `op.require_confirmed()` when further steps depend on positive evidence.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `stage` | `'received'`, `'awaiting_confirmation'`, `'published'`, `'admitted'`, `'confirmed'`, `'rejected'`, `'unconfirmed'`, `'cancelled'` | — |
| `detail` | `str` | — |
| `evidence` | mapping to `object` | — |

## OverlayStatus

Call require() for active detector boxes and a sampleable depth grid.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`Overlays`](#overlays) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Overlays

Asynchronous local inference and the current opacity and probe.

A frame reference fences the source, not the model's capture time. Compare
the age and identity on each result independently. Paired sources have no
local inference. A matched Compute Companion result lives on Frame.companion.

| Field | Value | Limits |
| --- | --- | --- |
| `source` | `str` | — |
| `epoch` | `str` | — |
| `detection` | [`Detections`](#detections) or `None` | — |
| `depth` | [`DepthGrid`](#depthgrid) or `None` | — |
| `frame` | [`FrameRef`](#frameref) or `None` | — |
| `opacity` | `number` or `None` | min 0, max 1 |
| `probe` | [`DepthProbe`](#depthprobe) or `None` | — |

## PairingState

Current pairing notice, pending requests and existing connections. No codes or keys.

| Field | Value | Limits |
| --- | --- | --- |
| `notice_visible` | `bool` or `None` | — |
| `pending` | `bool` | — |
| `remaining_s` | `int` | — |
| `connections` | array of [`DeveloperConnection`](#developerconnection) | — |
| `error` | `str` or `None` | — |

## PairingStatus

Result of pairing.status(). Call require() to get PairingState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`PairingState`](#pairingstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Peer

One paired aircraft. Ages are independent and missing measurements remain None.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `stale` | `bool` | — |
| `age_ms` | `int` or `None` | — |
| `battery_percent` | `number` or `None` | — |
| `battery_age_ms` | `int` or `None` | — |
| `linked` | `bool` or `None` | — |
| `link_age_ms` | `int` or `None` | — |
| `armed` | `bool` or `None` | — |
| `arm_age_ms` | `int` or `None` | — |
| `parent_sticks` | `bool` or `None` | — |
| `sticks_age_ms` | `int` or `None` | — |
| `stick_source` | `str` or `None` | — |
| `stick_source_age_ms` | `int` or `None` | — |
| `uplink_snr_db` | `number` or `None` | — |
| `signal_age_ms` | `int` or `None` | — |
| `position_age_ms` | `int` or `None` | — |
| `forward_m` | `number` or `None` | — |
| `right_m` | `number` or `None` | — |
| `down_m` | `number` or `None` | — |
| `latitude` | `number` or `None` | — |
| `longitude` | `number` or `None` | — |
| `gps_age_ms` | `int` or `None` | — |
| `roll_rad` | `number` or `None` | — |
| `pitch_rad` | `number` or `None` | — |
| `yaw_rad` | `number` or `None` | — |
| `attitude_age_ms` | `int` or `None` | — |

## Place

WGS84 location returned by a place or coordinate search.

| Field | Value | Limits |
| --- | --- | --- |
| `name` | `str` | — |
| `latitude` | `number` | — |
| `longitude` | `number` | — |

## PlaceSearchState

Matching locations for the open GPS draft.

| Field | Value | Limits |
| --- | --- | --- |
| `places` | array of [`Place`](#place) | — |

## PlaceSearchStatus

Result of plan.lookup(). Call require() to get PlaceSearchState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`PlaceSearchState`](#placesearchstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## PlannerState

Current plan editor. route and fleet_plan use the controller's saved draft format.

| Field | Value | Limits |
| --- | --- | --- |
| `editing` | `bool` | — |
| `busy` | `bool` | — |
| `gps` | `bool` | — |
| `fleet` | `bool` | — |
| `id` | `str` or `None` | — |
| `name` | `str` | — |
| `dirty` | `bool` | — |
| `selected` | `int` | — |
| `craft` | `str` | — |
| `route` | mapping to `object` or `None` | — |
| `fleet_plan` | mapping to `object` or `None` | — |
| `map_ready` | `bool` | — |
| `checking` | `bool` | — |
| `can_save` | `bool` | — |
| `error` | `str` or `None` | — |
| `tool` | `str` or `None` | — |
| `tab` | `str` or `None` | — |
| `help` | `bool` | — |
| `playback` | [`Playback`](#playback) or `None` | — |

## PlannerStatus

Result of plan.status(). Call require() to get PlannerState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`PlannerState`](#plannerstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Playback

Preview progress in the editor. Independent of live aircraft telemetry.

| Field | Value | Limits |
| --- | --- | --- |
| `playing` | `bool` | — |
| `position` | `number` | — |

## Point

A camera (x,y) fraction, local (right,forward) metre, or GPS (lon,lat) pair.

| Field | Value | Limits |
| --- | --- | --- |
| `x` | `number` | — |
| `y` | `number` | — |

## Preferences

Device-local preference draft, using the same units as settings.edit().

| Field | Value | Limits |
| --- | --- | --- |
| `speed_mps` | `number` | — |
| `acceleration_mps2` | `number` | — |
| `jerk_mps3` | `number` | — |
| `camera` | `str` | — |
| `path_yaw` | `bool` | — |
| `perimeter` | `bool` | — |
| `half_extent_m` | `number` | — |

## ProfileState

The account's published activity summary. Check cached and as_of before display.

| Field | Value | Limits |
| --- | --- | --- |
| `scope` | `str` | — |
| `cached` | `bool` | — |
| `refresh_issue` | `str` or `None` | — |
| `joined_at` | `str` or `None` | — |
| `as_of` | `str` or `None` | — |
| `activity_start` | `str` or `None` | — |
| `lifetime_flights` | `int` or `None` | — |
| `flight_seconds` | `int` or `None` | — |
| `daily_flights` | array of `int` or `None` | — |
| `selected_day` | `int` or `None` | — |
| `refreshing` | `bool` or `None` | — |

## ProfileStatus

Result of account.profile(). Call require() to get ProfileState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`ProfileState`](#profilestate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## RecordingsState

Recording upload queue as reported by the local cloud owner.

| Field | Value | Limits |
| --- | --- | --- |
| `uploads_enabled` | `bool` | — |
| `pending` | `int` | — |
| `uploaded` | `int` | — |
| `failed` | `int` | — |
| `phase` | `str` | — |

## RecordingsStatus

Result of recordings.status(). Call require() to get RecordingsState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`RecordingsState`](#recordingsstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## ReviewState

Occlusion review of the current GPS draft, limited to available map data.

| Field | Value | Limits |
| --- | --- | --- |
| `checking` | `bool` | — |
| `terrain_reviewed` | `bool` | — |
| `buildings_reviewed` | `bool` | — |
| `blocks` | array of [`BlockedInterval`](#blockedinterval) | — |

## ReviewStatus

Result of plan.review(). Call require() to get ReviewState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`ReviewState`](#reviewstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## RosterState

The paired roster and the controller's own role. No authorization is implied.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `role` | `str` | — |
| `parent` | `str` or `None` | — |
| `flight_requests_allowed` | `bool` | — |
| `peers` | array of [`Peer`](#peer) | — |

## RosterStatus

Result of nodes.status(). Call require() to get RosterState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`RosterState`](#rosterstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## RouteSummary

Saved route identity for selection or editing. Identifiers are opaque.

| Field | Value | Limits |
| --- | --- | --- |
| `id` | `str` | — |
| `name` | `str` | — |
| `kind` | `'local'`, `'gps'` | — |
| `fleet` | `bool` | — |

## ScreenState

The current operator page, open panels and selected flight target.

| Field | Value | Limits |
| --- | --- | --- |
| `page` | `str` or `None` | — |
| `locked` | `bool` | — |
| `target` | `str` | — |
| `view` | `'map'`, `'camera'` or `None` | — |
| `settings` | `str` or `None` | — |
| `wifi` | `bool` | — |
| `mission_picker` | `bool` or `None` | — |
| `node_picker` | `bool` or `None` | — |
| `readiness` | `str` | — |
| `alerts_expanded` | `bool` or `None` | — |

## ScreenStatus

Call require() to inspect the currently displayed page and overlays.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`ScreenState`](#screenstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## SettingsState

Local drafts and last save time. These values do not establish active aircraft limits.

| Field | Value | Limits |
| --- | --- | --- |
| `open` | `bool` | — |
| `section` | `str` | — |
| `loaded` | `bool` | — |
| `dirty` | `bool` | — |
| `saving` | `bool` | — |
| `error` | `str` or `None` | — |
| `draft` | [`Preferences`](#preferences) | — |
| `saved_at` | `str` or `None` | — |

## SettingsStatus

Result of settings.status(). Call require() to get SettingsState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`SettingsState`](#settingsstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Snapshot

An owner-specific document, preserving the controller's field names.

`age_ms` is the observation age at read time. Individual sensor timestamps
can be older. Missing readings stay absent and large counters can be strings.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | mapping to `object` or `None` | — |
| `age_ms` | `int` or `None` | — |

## Telemetry

A local HUD reading, with the full sensor document for advanced use.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `age_ms` | `int` or `None` | — |
| `battery_percent` | `number` or `None` | — |
| `height_m` | `number` or `None` | — |
| `home_distance_m` | `number` or `None` | — |
| `horizontal_mps` | `number` or `None` | — |
| `vertical_mps` | `number` or `None` | — |
| `uplink_snr_db` | `number` or `None` | — |
| `sensors` | mapping to `object` or `None` | — |

## TunerState

Controller curve editor. A missing lateral override uses the shared value.

| Field | Value | Limits |
| --- | --- | --- |
| `phase` | `str` | — |
| `message` | `str` | — |
| `dirty` | `bool` | — |
| `can_save` | `bool` | — |
| `axis` | `str` | — |
| `preset` | `str` | — |
| `shared` | array of `int` | — |
| `lateral` | array of array of `int` or `None` | — |
| `revision` | `str` or `None` | — |

## TunerStatus

Result of tuner.status(). Call require() to get TunerState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`TunerState`](#tunerstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## UpdatesState

Installed and available releases. A published release may still need staging.

| Field | Value | Limits |
| --- | --- | --- |
| `current` | `str` or `None` | — |
| `available` | `str` or `None` | — |
| `ready` | `bool` | — |
| `checking` | `bool` | — |
| `restarting` | `bool` | — |
| `can_check` | `bool` | — |
| `can_stage` | `bool` | — |
| `error` | `str` or `None` | — |
| `message` | `str` or `None` | — |

## UpdatesStatus

Result of updates.status(). Call require() to get UpdatesState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`UpdatesState`](#updatesstate) or `None` | — |
| `age_ms` | `int` or `None` | — |

## Waypoint

One local route point in metres relative to the run origin.

| Field | Value | Limits |
| --- | --- | --- |
| `forward_m` | `number` | min -10, max 10 |
| `right_m` | `number` | min -10, max 10 |
| `height_m` | `number` | min 0.3, max 3 |
| `heading` | `'route'`, `'manual'`, `'custom'`, `'poi'` | — |
| `yaw_deg` | `number` or `None` | — |
| `poi_forward_m` | `number` or `None` | — |
| `poi_right_m` | `number` or `None` | — |

## WifiNetwork

Visible network with the reported signal quality and security mode.

| Field | Value | Limits |
| --- | --- | --- |
| `ssid` | `str` | — |
| `signal` | `int` | — |
| `security` | `str` | — |
| `connected` | `bool` | — |

## WifiState

Controller Wi-Fi panel. All credentials stay out of the response.

| Field | Value | Limits |
| --- | --- | --- |
| `open` | `bool` | — |
| `busy` | `bool` | — |
| `error` | `str` or `None` | — |
| `ipv4` | `str` or `None` | — |
| `selected` | `str` or `None` | — |
| `hidden` | `bool` | — |
| `enabled` | `bool` or `None` | — |
| `interface` | `str` or `None` | — |
| `connected` | `str` or `None` | — |
| `connectivity` | `str` or `None` | — |
| `networks` | array of [`WifiNetwork`](#wifinetwork) | — |

## WifiStatus

Result of wifi.status(). Call require() to get WifiState when available.

| Field | Value | Limits |
| --- | --- | --- |
| `available` | `bool` | — |
| `data` | [`WifiState`](#wifistate) or `None` | — |
| `age_ms` | `int` or `None` | — |
