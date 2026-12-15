# Nimbus Apps for Python

**Developer preview · SDK 0.2.0 · Protocol 1**

Build an app on your computer, install it on a Nimbus controller, and let the operator decide when it runs. A Python app consists of one script and a manifest that describes its tile, permissions, targets and time limit.

**[Start with Area](first-app.md)** to draw an amber outline on the local map. You can preview it and run its tests without a controller or an aircraft.

## Choose a task

| I want to… | Start here |
| --- | --- |
| Build and test my first project | [Preview Area on my computer](first-app.md) |
| Put a new tile on my controller | [Upload and run an app](upload.md) |
| Choose a title, icon and access | [Configure the manifest](manifest.md) |
| Work with sensor data or camera frames | [Read telemetry and annotate video](examples.md) |
| Tell whether a request succeeded | [Check results and handle errors](results.md) |
| Port an existing NimbusClient script | [Migrate from the previous SDK](migration.md) |
| Look up a method | [API reference by workflow](reference/README.md) |

## What runs where

**Computer** — Python 3.11 or later runs the SDK tools, synthetic previews and tests. Dragonfly Configurator uses a local helper to transfer the files to a paired controller.

**Controller** — Home → Apps lists installed projects. Each approved run starts a fresh gVisor sandbox. The async client connects to that session. The controller retains authority over its own actions.

**Version check** — This guide describes the controller Apps SDK. Use a controller build that provides Home → Apps and the matching runtime. For older programs importing `nimbusos_sdk`, see the [migration notes](migration.md).
