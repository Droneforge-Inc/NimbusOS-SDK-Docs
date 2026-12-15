# Node discovery and enrollment

**SDK 0.2.0** · 9 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## nodes.status

Read the paired roster with separately aged measurements and link status.

```text
nimbus.nodes.status() -> RosterStatus
```

- **Permission** · `telemetry`
- **Screen** · Home → Nodes
- **Local confirmation** · No additional prompt
- **Result** · [RosterStatus](data-types.md#rosterstatus) · Read only

No arguments.

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.status --json`

## nodes.discovery

Read discovery results and sharing state in Nodes. Codes stay on the controller.

```text
nimbus.nodes.discovery() -> DiscoveryStatus
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · No additional prompt
- **Result** · [DiscoveryStatus](data-types.md#discoverystatus) · Read only

No arguments.

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.discovery --json`

## nodes.refresh

Refresh the visible Nodes panel or retry discovery.

```text
nimbus.nodes.refresh() -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.refresh --json`

## nodes.connect

Connect to an advertised controller with its operator-provided PIN.

```text
nimbus.nodes.connect(address: Name, pin: Name, *, expected_peer: Target | None = None) -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `address` | `str` | Required | min characters 1, max characters 128 |
| `pin` | `str` | Required | min characters 1, max characters 128 |
| `expected_peer` | `str` or `None` | Default `None` | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.connect --json`

## nodes.invite

Show a local, temporary invitation for a parent or Compute Companion.

```text
nimbus.nodes.invite(*, companion: bool = False) -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `companion` | `bool` | Default `False` | — |

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.invite --json`

## nodes.cancel

Cancel the visible invitation or pending connection.

```text
nimbus.nodes.cancel() -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.cancel --json`

## nodes.allow_flight

Ask the local operator to authorize requests from the displayed parent.

```text
nimbus.nodes.allow_flight(fingerprint: Name) -> Operation
```

- **Permission** · `flight`
- **Screen** · Home → Nodes
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `fingerprint` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.allow_flight --json`

## nodes.forget

Remove the specified enrolled child after local confirmation.

```text
nimbus.nodes.forget(target: Target) -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `target` | `str` | Required | min characters 1, max characters 32, pattern `^[a-zA-Z0-9_-]+$` |

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.forget --json`

## nodes.stop_sharing

Confirm removal of the current parent or companion.

```text
nimbus.nodes.stop_sharing(*, companion: bool = False) -> Operation
```

- **Permission** · `nodes`
- **Screen** · Home → Nodes
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `companion` | `bool` | Default `False` | — |

**Check the result**

Enrollment and flight permission are separate. Check the latest roster and freshness for the named aircraft.

Follow up with [nodes.status](node-discovery-and-enrollment.md), [nodes.discovery](node-discovery-and-enrollment.md).

Offline lookup · `nimbus-sdk describe nodes.stop_sharing --json`
