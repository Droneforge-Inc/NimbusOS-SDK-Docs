# Migrate from NimbusClient

Use the imports in an existing program to identify its SDK. The [legacy Python API](../nimbusos-sdk/python-api/README.md) uses `nimbusos_sdk.NimbusClient`. The Apps SDK uses `nimbus_sdk.Nimbus` and requires a different runtime.

| Concern | Earlier Python SDK | Nimbus Apps SDK 0.2.0 |
| --- | --- | --- |
| Distribution | `nimbusos-sdk` | Matching `nimbus-controller-sdk` wheel |
| Python | 3.10 to 3.x | 3.11 or later |
| Session | `with NimbusClient() as client` | `async with Nimbus() as nimbus` inside an approved app |
| Connection | Configured publishing and subscription endpoints | A private connection for the approved run |
| Read a sample | Iterate client telemetry | Await `nimbus.telemetry.snapshot()` and check availability |
| Repeated reads | Subscription loop | `nimbus.watch` for observations, `nimbus.camera.frames` for frames |
| Permissions | Existing program configuration | Declare access and targets in the manifest. The operator reviews every launch. |

## Port one behavior at a time

1. Keep the existing project and its environment intact. Use [a new virtual environment](first-app.md) for the Apps SDK.
2. Generate the starter closest to the old program. Move only its independent logic, such as computing a label from a sample, into the starter.
3. Look up the required methods in the [workflow reference](reference/README.md). Check the expected screen, permission and return type for each. Some older behaviors have no direct replacement.
4. Verify missing data and normal cases with the preview. Check the manifest with `nimbus-sdk app .`.
5. [Upload the project](upload.md) under a new filename. Confirm the permission list and the result of one bench run before replacing an existing app.

Changing imports alone will leave the old connection and execution assumptions in place. The computer provides previews. Live SDK calls run on the controller inside the approved session.
