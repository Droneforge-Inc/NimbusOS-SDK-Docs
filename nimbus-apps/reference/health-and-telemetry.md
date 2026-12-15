# Health and telemetry

**SDK 0.2.0** · 13 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## controller.devices

Read current transmitter, receiver and flight-controller firmware identities.

```text
nimbus.controller.devices() -> DevicesStatus
```

- **Permission** · `telemetry`
- **Screen** · Home and Fly
- **Local confirmation** · No additional prompt
- **Result** · [DevicesStatus](data-types.md#devicesstatus) · Read only

No arguments.

**Check the result**

Check admission and backend readiness separately. A missing armed value means unknown.

Follow up with [controller.status](home-and-navigation.md), [controller.alerts](alerts-and-gps-details.md).

Offline lookup · `nimbus-sdk describe controller.devices --json`

## controller.retry_recovery

Retry the existing controller recovery workflow when offered.

```text
nimbus.controller.retry_recovery() -> Operation
```

- **Permission** · `system`
- **Screen** · Home and Fly
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check admission and backend readiness separately. A missing armed value means unknown.

Follow up with [controller.status](home-and-navigation.md), [controller.alerts](alerts-and-gps-details.md).

Offline lookup · `nimbus-sdk describe controller.retry_recovery --json`

## telemetry.snapshot

Read local HUD units and the latest sensor document. Check age_ms before use.

```text
nimbus.telemetry.snapshot() -> Telemetry
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Telemetry](data-types.md#telemetry) · Read only

No arguments.

**Example** · Run inside an approved app with `telemetry`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        sample = await nimbus.telemetry.snapshot()
        print(sample.age_ms, sample.height_m)
```

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.snapshot --json`

## telemetry.position

Read local position in metres, velocity in m/s and attitude in radians.

```text
nimbus.telemetry.position() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.position --json`

## telemetry.arm

Read arm authority and reported stick source. Missing evidence stays absent.

```text
nimbus.telemetry.arm() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.arm --json`

## telemetry.connection

Inspect the current controller link and its state.

```text
nimbus.telemetry.connection() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.connection --json`

## telemetry.autonomy

Read the backend autonomy state and its sequence.

```text
nimbus.telemetry.autonomy() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.autonomy --json`

## telemetry.path_yaw

Read whether the aircraft follows path yaw.

```text
nimbus.telemetry.path_yaw() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.path_yaw --json`

## telemetry.perimeter

Read reported perimeter settings and bounds.

```text
nimbus.telemetry.perimeter() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.perimeter --json`

## telemetry.plan

Read the current controller guidance plan.

```text
nimbus.telemetry.plan() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.plan --json`

## telemetry.progress

Read the latest backend waypoint progress, with its correlated command.

```text
nimbus.telemetry.progress() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.progress --json`

## telemetry.waypoint

Read the active waypoint and command sequence in the local frame.

```text
nimbus.telemetry.waypoint() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.waypoint --json`

## telemetry.trajectory

Read the bounded guidance trajectory sample.

```text
nimbus.telemetry.trajectory() -> Snapshot
```

- **Permission** · `telemetry`
- **Screen** · Fly → telemetry
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

No arguments.

**Check the result**

Read age_ms and availability. Never substitute zero for an absent measurement.

Follow up with [telemetry.snapshot](health-and-telemetry.md).

Offline lookup · `nimbus-sdk describe telemetry.trajectory --json`
