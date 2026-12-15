---
description: Choose the controller Apps SDK or the legacy Python client and check requirements for your project.
---

# Getting Started

## Which SDK does my project use?

| | Nimbus Apps · 0.2.0 preview | Legacy Python SDK · 0.1.9 |
| --- | --- | --- |
| Import | `from nimbus_sdk import Nimbus` | `from nimbusos_sdk import NimbusClient` |
| Distribution | `nimbus-controller-sdk` | `nimbusos-sdk` |
| Python | 3.11 or later | 3.10 to 3.x |
| Live connection | A session provided by the controller for one approved run | Configured ZeroMQ endpoints |
| First steps | [Create Area](../nimbus-apps/first-app.md) | [Set up NimbusClient](python-api/setup.md) |

For an existing project, keep its current environment and create a separate one for the new SDK. The [migration guide](../nimbus-apps/migration.md) covers changes to session setup, repeated reads and permissions.

## What you need for Nimbus Apps

**To develop offline**, use a computer with Python 3.11 or later and the matching preview wheel. The SDK generates a project, checks its manifest and provides sample inputs for the preview and tests. Start with the [map project](../nimbus-apps/first-app.md) or explore [telemetry and camera examples](../nimbus-apps/examples.md).

**To install an app**, open Dragonfly Configurator on your computer with its local helper running. Your controller needs a Nimbus build with **Home → Apps**, the Python runtime and pairing enabled. For an existing two-file project, you can go directly to [upload and run](../nimbus-apps/upload.md).

**To run on the controller**, open the installed tile and review the requested permissions, targets and time limit. **Run once** starts a new sandbox. Installing the app leaves it stopped. Future runs need a new approval.

## Where to go next

Use the [workflow reference](../nimbus-apps/reference/README.md) to check a method’s signature, limits and required access. The [client guide](../nimbus-apps/helpers.md) shows how to inspect the installed package offline.
