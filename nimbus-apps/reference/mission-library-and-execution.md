# Mission library and execution

**SDK 0.2.0** · 9 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## missions.list

List saved local, GPS and fleet drafts and the selected solo mission.

```text
nimbus.missions.list() -> Library
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Library](data-types.md#library) · Read only

No arguments.

**Example** · Run inside an approved app with `missions`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        for route in (await nimbus.missions.list()).routes:
            print(route.id, route.name)
```

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.list --json`

## missions.get

Read a saved route with its points, headings, timing and map metadata.

```text
nimbus.missions.get(mission_id: Name, *, fleet: bool = False) -> Snapshot
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Snapshot](data-types.md#snapshot) · Read only

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |
| `fleet` | `bool` | Default `False` | — |

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.get --json`

## missions.reload

Refresh the controller's saved mission library.

```text
nimbus.missions.reload() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.reload --json`

## missions.delete

Ask the operator to confirm removal of a saved route.

```text
nimbus.missions.delete(mission_id: Name, *, fleet: bool = False) -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |
| `fleet` | `bool` | Default `False` | — |

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.delete --json`

## missions.select

Select a saved solo mission without starting it.

```text
nimbus.missions.select(mission_id: Name) -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.select --json`

## missions.clear

Clear the current solo selection when idle.

```text
nimbus.missions.clear() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.clear --json`

## missions.status

Read the correlated controller run phase and zero-based waypoint index.

```text
nimbus.missions.status() -> MissionStatus
```

- **Permission** · `telemetry`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [MissionStatus](data-types.md#missionstatus) · Read only

No arguments.

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.status --json`

## missions.run

Request Run for this selected solo mission after takeoff. Read status for progress.

```text
nimbus.missions.run(mission_id: Name) -> Operation
```

- **Permission** · `flight`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.run --json`

## missions.stop

Request Stop for the active solo mission. A separate action is required to land.

```text
nimbus.missions.stop() -> Operation
```

- **Permission** · `flight`
- **Screen** · Plan → library and Fly → mission picker
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Selection never starts a route. Verify Run and Stop against the matching run ID, phase and active waypoint.

Follow up with [missions.list](mission-library-and-execution.md), [missions.status](mission-library-and-execution.md).

Offline lookup · `nimbus-sdk describe missions.stop --json`
