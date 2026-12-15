# Installed Python apps

**SDK 0.2.0** · 1 method · [All workflows](README.md) · [Results and errors](../results.md)

The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.

## apps.status

List installed app manifests and read the active app's elapsed time.

```text
nimbus.apps.status() -> AppsStatus
```

- **Permission** · `display`
- **Screen** · Home → Apps
- **Local confirmation** · No additional prompt
- **Result** · [AppsStatus](data-types.md#appsstatus) · Read only

No arguments.

**Example** · Run inside an approved app with `display`.

```python
from nimbus_sdk import Nimbus


async def example() -> None:
    async with Nimbus() as nimbus:
        for app in (await nimbus.apps.status()).require().installed:
            print(app.manifest.name, app.manifest.version)
```

**Check the result**

Read the installed version and digest. Only the operator can approve a new run.

Follow up with [apps.status](installed-python-apps.md).

Offline lookup · `nimbus-sdk describe apps.status --json`
