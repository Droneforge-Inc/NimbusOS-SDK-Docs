# Developer access

**SDK 0.2.0** · 5 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## pairing.status

Read broker readiness and revocable connection identifiers. Codes remain local.

```text
nimbus.pairing.status() -> PairingStatus
```

- **Permission** · `system`
- **Screen** · Developer connection prompt
- **Local confirmation** · No additional prompt
- **Result** · [PairingStatus](data-types.md#pairingstatus) · Read only

No arguments.

**Check the result**

Verify the connection ID and expiry. Approval codes and deployment approval stay on the physical screen.

Follow up with [pairing.status](developer-access.md).

Offline lookup · `nimbus-sdk describe pairing.status --json`

## pairing.refresh

Refresh visible connection state.

```text
nimbus.pairing.refresh() -> Operation
```

- **Permission** · `system`
- **Screen** · Developer connection prompt
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the connection ID and expiry. Approval codes and deployment approval stay on the physical screen.

Follow up with [pairing.status](developer-access.md).

Offline lookup · `nimbus-sdk describe pairing.refresh --json`

## pairing.notice

Show or minimize the active access notice. Never approves a connection.

```text
nimbus.pairing.notice(*, visible: bool = True) -> Operation
```

- **Permission** · `system`
- **Screen** · Developer connection prompt
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `visible` | `bool` | Default `True` | — |

**Check the result**

Verify the connection ID and expiry. Approval codes and deployment approval stay on the physical screen.

Follow up with [pairing.status](developer-access.md).

Offline lookup · `nimbus-sdk describe pairing.notice --json`

## pairing.revoke

Ask the operator to revoke one developer connection.

```text
nimbus.pairing.revoke(connection_id: Name) -> Operation
```

- **Permission** · `system`
- **Screen** · Developer connection prompt
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

| Parameter | Value | Required or default | Limits |
| --- | --- | --- | --- |
| `connection_id` | `str` | Required | min characters 1, max characters 128 |

**Check the result**

Verify the connection ID and expiry. Approval codes and deployment approval stay on the physical screen.

Follow up with [pairing.status](developer-access.md).

Offline lookup · `nimbus-sdk describe pairing.revoke --json`

## pairing.cancel

Cancel the visible developer pairing challenge.

```text
nimbus.pairing.cancel() -> Operation
```

- **Permission** · `system`
- **Screen** · Developer connection prompt
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Verify the connection ID and expiry. Approval codes and deployment approval stay on the physical screen.

Follow up with [pairing.status](developer-access.md).

Offline lookup · `nimbus-sdk describe pairing.cancel --json`
