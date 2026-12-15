---
description: Request landing through the legacy NimbusOS autonomy request API.
---

# Landing

{% hint style="info" %}
**Legacy SDK 0.1.9** · This page covers `nimbusos_sdk.NimbusClient`. For controller apps, see [Migrate to Nimbus Apps](../../../nimbus-apps/migration.md).
{% endhint %}

Landing is requested through the autonomy request API.

```python
from nimbusos_sdk import NimbusClient

with NimbusClient() as client:
    client.publish_autonomy_request("land")
```

The command-line equivalent is:

```bash
nimbusos-autonomy-request land
```

Use this only against a safe vehicle, simulator, or controlled NimbusOS test environment.
