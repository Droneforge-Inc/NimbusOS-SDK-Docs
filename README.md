---
description: Build and test Python apps for a Nimbus controller or maintain an existing NimbusClient integration.
icon: drone
---

# NimbusOS SDK

Use **Nimbus Apps** to put a Python tool on a controller’s Home → Apps screen. Develop on your computer, preview the result offline, then upload the script and its manifest with Dragonfly Configurator. The operator reviews each run on the controller.

{% hint style="info" %}
**Developer preview · SDK 0.2.0** requires the preview Python package and a compatible Nimbus build. If your project imports `nimbusos_sdk`, use the [legacy 0.1.9 documentation](nimbusos-sdk/python-api/README.md) or [plan a migration](nimbus-apps/migration.md).
{% endhint %}

## Build your first app

[Start with Area](nimbus-apps/first-app.md). In a few commands you’ll generate a map app, open its preview and run its tests. You can do all three without a controller or an aircraft.

Once you have a compatible controller, [upload Area and run it once](nimbus-apps/upload.md). You should see an amber outline labeled **Sample area** for about three seconds.

## Find what you need

| Task | Documentation |
| --- | --- |
| Check which environment and package I need | [Getting started](nimbusos-sdk/getting-started.md) |
| Choose an icon, permissions and runtime limits | [App manifest](nimbus-apps/manifest.md) |
| Read a sensor sample or draw on live video | [Telemetry and camera projects](nimbus-apps/examples.md) |
| Find a Python method, parameter or return type | [API reference by workflow](nimbus-apps/reference/README.md) |
| Check what a request actually changed | [Results and errors](nimbus-apps/results.md) |
| Use the docs with an AI tool | [LLM and AI access](nimbusos-sdk/llm-and-ai-access.md) |
