---
description: Practical NimbusOS Python SDK examples for arming, takeoff, waypoints, landing, camera access, and overlays.
---

# Examples

{% hint style="info" %}
**Legacy SDK 0.1.9** · This page covers `nimbusos_sdk.NimbusClient`. For controller apps, see [Migrate to Nimbus Apps](../../../nimbus-apps/migration.md).
{% endhint %}

These examples show the basic autonomous workflow with the legacy NimbusOS Python SDK.

First, arm the drone:

{% content-ref url="arming.md" %}
[arming.md](arming.md)
{% endcontent-ref %}



Once armed, request takeoff and hover:

{% content-ref url="takeoff.md" %}
[takeoff.md](takeoff.md)
{% endcontent-ref %}



After takeoff, publish a relative waypoint:

{% content-ref url="waypoints.md" %}
[waypoints.md](waypoints.md)
{% endcontent-ref %}



When the example is complete, request landing:

{% content-ref url="landing.md" %}
[landing.md](landing.md)
{% endcontent-ref %}



To inspect the camera feed, read camera frames:

{% content-ref url="camera-access.md" %}
[camera-access.md](camera-access.md)
{% endcontent-ref %}

To publish inference drawing instructions on top of camera frames, use camera overlays:

{% content-ref url="inference-drawing.md" %}
[inference-drawing.md](inference-drawing.md)
{% endcontent-ref %}
