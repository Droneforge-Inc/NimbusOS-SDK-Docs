# Flight actions

**SDK 0.2.0** · 8 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## flight.status

Inspect local readiness, arm evidence and which actions are currently enabled.

```text
nimbus.flight.status() -> FlightStatus
```

- **Permission** · `telemetry`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [FlightStatus](data-types.md#flightstatus) · Read only

No arguments.

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.status --json`

## flight.takeoff

Request Takeoff for the selected target. Admission does not prove liftoff.

```text
nimbus.flight.takeoff(*, target: Target = 'local') -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Default `'local'` | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.takeoff --json`

## flight.land

Request Land for the selected target. Verify the aircraft's own report.

```text
nimbus.flight.land(*, target: Target = 'local') -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Default `'local'` | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.land --json`

## flight.return_home

Request Return home on the local aircraft using the ordinary readiness checks.

```text
nimbus.flight.return_home() -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.return_home --json`

## flight.emergency_disarm

Request local confirmation for emergency disarm. Verify fresh disarm evidence.

```text
nimbus.flight.emergency_disarm(*, target: Target) -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → emergency disarm
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Only a fresh disarmed report from the requested aircraft establishes completion.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.emergency_disarm --json`

## flight.cycle_speed

Choose the next available local speed preset.

```text
nimbus.flight.cycle_speed() -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.cycle_speed --json`

## flight.toggle_path_yaw

Toggle local path-yaw following through its shared controller.

```text
nimbus.flight.toggle_path_yaw() -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.toggle_path_yaw --json`

## flight.select_target

Select local or a paired aircraft in Fly. This also redirects physical sticks.

```text
nimbus.flight.select_target(target: Target) -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → node picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Confirm the selected aircraft. This changes where the controller sends physical stick input.

Follow up with [screen.status](home-and-navigation.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.select_target --json`
