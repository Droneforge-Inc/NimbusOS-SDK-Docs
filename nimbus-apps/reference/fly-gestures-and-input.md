# Fly gestures and input

**SDK 0.2.0** · 4 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## flight.tap

Tap the local Fly camera at a viewport fraction, using its current projection.

```text
nimbus.flight.tap(x: Unit, y: Unit) -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `x` | `number` | Required | min 0, max 1 |
| `y` | `number` | Required | min 0, max 1 |

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.tap --json`

## flight.steer

Drag the local camera waypoint. Send a move every 100 ms. A 250 ms gap releases it.

```text
nimbus.flight.steer(phase: Literal['begin', 'move', 'end', 'cancel'], *, x: Unit = 0.5, y: Unit = 0.5) -> Operation
```

- **Permission** · `flight`
- **Screen** · Fly → flight controls
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `phase` | `'begin'`, `'move'`, `'end'`, `'cancel'` | Required | — |
| `x` | `number` | Default `0.5` | min 0, max 1 |
| `y` | `number` | Default `0.5` | min 0, max 1 |

**Check the result**

Publication and admission are receipts. Verify local state with fresh flight observations or use the selected child's own report.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe flight.steer --json`

## sticks.send

Send a single normalized sample to the selected aircraft. Climb is signed. Neutral starts a new input epoch.

```text
nimbus.sticks.send(*, target: Target, roll: Axis = 0, pitch: Axis = 0, climb: Axis = 0, yaw: Axis = 0) -> Operation
```

- **Permission** · `sticks`
- **Screen** · Fly → selected aircraft
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |
| `roll` | `number` | Default `0` | min -1, max 1 |
| `pitch` | `number` | Default `0` | min -1, max 1 |
| `climb` | `number` | Default `0` | min -1, max 1 |
| `yaw` | `number` | Default `0` | min -1, max 1 |

**Check the result**

A sample receipt does not establish control. Check the receiving aircraft's fresh stick source. A gap requires fresh neutral input.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe sticks.send --json`

## sticks.release

Release script input immediately. A new acquisition requires neutral sticks.

```text
nimbus.sticks.release(*, target: Target) -> Operation
```

- **Permission** · `sticks`
- **Screen** · Fly → selected aircraft
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

A sample receipt does not establish control. Check the receiving aircraft's fresh stick source. A gap requires fresh neutral input.

Follow up with [flight.status](flight-actions.md), [nodes.status](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe sticks.release --json`
