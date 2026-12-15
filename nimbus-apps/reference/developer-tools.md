# Developer tools

**SDK 0.2.0** · 3 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## debug.status

Read visible debug status and preferred local IPv4 address.

```text
nimbus.debug.status() -> DebugStatus
```

- **Permission** · `system`
- **Screen** · Settings → Application → Debug
- **Local confirmation** · No additional prompt
- **Result** · [DebugStatus](data-types.md#debugstatus) · Read only

No arguments.

**Check the result**

Check the visible debug state. A successful shutdown ends this run.

Follow up with [debug.status](developer-tools.md).

Offline lookup · `nimbus-sdk describe debug.status --json`

## debug.refresh

Refresh the debug panel's address.

```text
nimbus.debug.refresh() -> Operation
```

- **Permission** · `system`
- **Screen** · Settings → Application → Debug
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the visible debug state. A successful shutdown ends this run.

Follow up with [debug.status](developer-tools.md).

Offline lookup · `nimbus-sdk describe debug.refresh --json`

## debug.stop

Request a local disarm-gated shutdown through the controller's existing owner.

```text
nimbus.debug.stop() -> Operation
```

- **Permission** · `system`
- **Screen** · Settings → Application → Debug
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Check the visible debug state. A successful shutdown ends this run.

Follow up with [debug.status](developer-tools.md).

Offline lookup · `nimbus-sdk describe debug.stop --json`
