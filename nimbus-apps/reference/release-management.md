# Release management

**SDK 0.2.0** · 4 methods · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## updates.status

Read the running release, pending trial and update progress.

```text
nimbus.updates.status() -> UpdatesStatus
```

- **Permission** · `system`
- **Screen** · Settings → Application → updates
- **Local confirmation** · No additional prompt
- **Result** · [UpdatesStatus](data-types.md#updatesstatus) · Read only

No arguments.

**Check the result**

Staging and activation are separate. A restart ends this run. Verify the running version from a new run.

Follow up with [updates.status](release-management.md).

Offline lookup · `nimbus-sdk describe updates.status --json`

## updates.check

Check published releases. Provisioned kiosks may stage a newer release.

```text
nimbus.updates.check() -> Operation
```

- **Permission** · `system`
- **Screen** · Settings → Application → updates
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Staging and activation are separate. A restart ends this run. Verify the running version from a new run.

Follow up with [updates.status](release-management.md).

Offline lookup · `nimbus-sdk describe updates.check --json`

## updates.refresh

Refresh current and staged release information.

```text
nimbus.updates.refresh() -> Operation
```

- **Permission** · `system`
- **Screen** · Settings → Application → updates
- **Local confirmation** · No additional prompt
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Staging and activation are separate. A restart ends this run. Verify the running version from a new run.

Follow up with [updates.status](release-management.md).

Offline lookup · `nimbus-sdk describe updates.refresh --json`

## updates.restart

Request the ordinary disarm-gated application restart. A lost response is unconfirmed.

```text
nimbus.updates.restart() -> Operation
```

- **Permission** · `system`
- **Screen** · Settings → Application → updates
- **Local confirmation** · Required
- **Result** · [Operation](data-types.md#operation) · Action

No arguments.

**Check the result**

Staging and activation are separate. A restart ends this run. Verify the running version from a new run.

Follow up with [updates.status](release-management.md).

Offline lookup · `nimbus-sdk describe updates.restart --json`
