# Aircraft setup

**SDK 0.2.0** · 11 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## aircraft.status

Read autopilot, readiness, binding, navigation and Blackbox evidence.

```text
nimbus.aircraft.status() -> AircraftStatus
```

- **Permission** · `telemetry`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [AircraftStatus](data-types.md#aircraftstatus) · Read only

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.status --json`

## aircraft.bind

Request physical receiver binding from the regular bind control.

```text
nimbus.aircraft.bind() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.bind --json`

## aircraft.cancel_bind

Cancel the pending bind workflow.

```text
nimbus.aircraft.cancel_bind() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.cancel_bind --json`

## aircraft.retry_autopilot

Request Retry autopilot setup when offered on the disarmed controller.

```text
nimbus.aircraft.retry_autopilot() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.retry_autopilot --json`

## aircraft.read_navigation

Request navigation settings from the disarmed aircraft.

```text
nimbus.aircraft.read_navigation() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.read_navigation --json`

## aircraft.navigation

Select a navigation mode in the visible draft.

```text
nimbus.aircraft.navigation(mode: Literal['automatic', 'flowRange', 'gpsBarometer']) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mode` | `'automatic'`, `'flowRange'`, `'gpsBarometer'` | Required | — |

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.navigation --json`

## aircraft.save_navigation

Submit the current navigation draft after local confirmation.

```text
nimbus.aircraft.save_navigation() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.save_navigation --json`

## aircraft.read_blackbox

Request the current aircraft recording configuration.

```text
nimbus.aircraft.read_blackbox() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.read_blackbox --json`

## aircraft.blackbox

Edit the aircraft recording axes.

```text
nimbus.aircraft.blackbox(axes: Literal['off', 'lateral', 'vertical', 'both']) -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `axes` | `'off'`, `'lateral'`, `'vertical'`, `'both'` | Required | — |

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.blackbox --json`

## aircraft.save_blackbox

Submit the disarmed aircraft recording draft.

```text
nimbus.aircraft.save_blackbox() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.save_blackbox --json`

## aircraft.erase_blackbox

Ask the operator to erase the current aircraft's Blackbox. Recheck identity before dispatch.

```text
nimbus.aircraft.erase_blackbox() -> Operation
```

- **Permission** · `settings`
- **Screen** · Settings → Drone
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the current aircraft identity and the refreshed report. A request can be awaiting aircraft evidence.

Follow up with [aircraft.status](aircraft-setup.md).

Offline lookup · `nimbus-sdk describe aircraft.erase_blackbox --json`
