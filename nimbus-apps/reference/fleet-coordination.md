# Fleet coordination

**SDK 0.2.0** · 9 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## fleet.status

Read selected fleet, roster, assignments, readiness and per-aircraft reports.

```text
nimbus.fleet.status() -> FleetStatus
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [FleetStatus](data-types.md#fleetstatus) · Read only

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.status --json`

## fleet.select

Open a saved fleet draft in Fly without starting it.

```text
nimbus.fleet.select(mission_id: Name) -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.select --json`

## fleet.refresh

Load the current paired roster for assignment.

```text
nimbus.fleet.refresh() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.refresh --json`

## fleet.assign

Assign one child to its route. This does not authorize flight.

```text
nimbus.fleet.assign(craft: Literal['birch', 'cedar'], *, target: Target) -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `craft` | `'birch'`, `'cedar'` | Required | — |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.assign --json`

## fleet.run

Request the existing three-controller commit after local review of the assignments and placement.

```text
nimbus.fleet.run(mission_id: Name, *, birch: Target, cedar: Target) -> Operation
```

- **Permission** · `flight`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `mission_id` | `str` | Required | min characters 1, max characters 128 |
| `birch` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |
| `cedar` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.run --json`

## fleet.stop

Ask each assigned controller to stop through the active fleet workflow.

```text
nimbus.fleet.stop() -> Operation
```

- **Permission** · `flight`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.stop --json`

## fleet.cancel_pending

Cancel this controller's pending fleet start. Cannot stop a running route.

```text
nimbus.fleet.cancel_pending() -> Operation
```

- **Permission** · `flight`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.cancel_pending --json`

## fleet.dismiss

Dismiss a resolved run when permitted by its owner.

```text
nimbus.fleet.dismiss() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.dismiss --json`

## fleet.clear

Clear an idle fleet selection.

```text
nimbus.fleet.clear() -> Operation
```

- **Permission** · `missions`
- **Screen** · Plan → Fleet and Fly → Fleet
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify each controller separately. A dispatch or missing report cannot establish a start, hold or landing.

Follow up with [fleet.status](fleet-coordination.md).

Offline lookup · `nimbus-sdk describe fleet.clear --json`
