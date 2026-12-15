# API reference by workflow

**SDK 0.2.0** · **Protocol 1** · **189 methods** across **28 workflows**

Find a workflow below or search for a method such as `draw.map`. Await these methods inside an approved session. Use `async for` with streaming helpers. Each example defines a function you can call with `await example()` inside your app’s async entrypoint. Check the permissions for any follow-up calls as well.

See [client helpers](../helpers.md), [data types](data-types.md), [permissions](../manifest.md) and [results and errors](../results.md).

| Workflow | Methods |
| --- | --- |
| [Home and navigation](home-and-navigation.md) | `controller.status`, `screen.status`, `screen.open`, `screen.show`, `screen.node_picker`, `screen.mission_picker` |
| [Installed Python apps](installed-python-apps.md) | `apps.status` |
| [Health and telemetry](health-and-telemetry.md) | `controller.devices`, `controller.retry_recovery`, `telemetry.snapshot`, `telemetry.position`, `telemetry.arm`, `telemetry.connection`, `telemetry.autonomy`, `telemetry.path_yaw`, `telemetry.perimeter`, `telemetry.plan`, `telemetry.progress`, `telemetry.waypoint`, `telemetry.trajectory` |
| [Alerts and GPS details](alerts-and-gps-details.md) | `controller.alerts`, `screen.alerts`, `screen.readiness` |
| [Capture and clean video](capture-and-clean-video.md) | `camera.select`, `camera.status`, `camera.open`, `camera.close`, `camera.mode`, `camera.frame` |
| [Camera intelligence](camera-intelligence.md) | `camera.detect`, `camera.depth`, `camera.opacity`, `camera.overlays`, `camera.probe`, `camera.clear_probe` |
| [Fly annotations](fly-annotations.md) | `draw.map`, `draw.camera`, `draw.clear` |
| [Map and terrain](map-and-terrain.md) | `map.status`, `map.pan`, `map.zoom`, `map.fit`, `map.layer`, `map.perspective`, `map.orbit`, `map.reset_orientation`, `map.credits` |
| [Compute Companion](compute-companion.md) | `companion.status`, `companion.view`, `companion.point_size` |
| [Flight actions](flight-actions.md) | `flight.status`, `flight.takeoff`, `flight.land`, `flight.return_home`, `flight.emergency_disarm`, `flight.cycle_speed`, `flight.toggle_path_yaw`, `flight.select_target` |
| [Fly gestures and input](fly-gestures-and-input.md) | `flight.tap`, `flight.steer`, `sticks.send`, `sticks.release` |
| [Speed presets](speed-presets.md) | `motion.open`, `motion.edit`, `motion.save`, `motion.dismiss`, `motion.status` |
| [Mission library and execution](mission-library-and-execution.md) | `missions.list`, `missions.get`, `missions.reload`, `missions.delete`, `missions.select`, `missions.clear`, `missions.status`, `missions.run`, `missions.stop` |
| [Draft editing](draft-editing.md) | `plan.status`, `plan.create`, `plan.edit`, `plan.rename`, `plan.coordinates`, `plan.local_points`, `plan.select_point`, `plan.insert`, `plan.move`, `plan.remove`, `plan.reorder`, `plan.timing`, `plan.save`, `plan.back`, `plan.help` |
| [GPS area, sweep and review](gps-area-sweep-and-review.md) | `plan.gps_points`, `plan.lookup`, `plan.area`, `plan.terrain`, `plan.panel`, `plan.point_tab`, `plan.sweep`, `plan.cancel_sweep`, `plan.review` |
| [Preview and fleet editing](preview-and-fleet-editing.md) | `plan.preview`, `plan.playback`, `plan.fleet`, `plan.craft`, `plan.delay`, `fleet.timing` |
| [Fleet coordination](fleet-coordination.md) | `fleet.status`, `fleet.select`, `fleet.refresh`, `fleet.assign`, `fleet.run`, `fleet.stop`, `fleet.cancel_pending`, `fleet.dismiss`, `fleet.clear` |
| [Node discovery and enrollment](node-discovery-and-enrollment.md) | `nodes.status`, `nodes.discovery`, `nodes.refresh`, `nodes.connect`, `nodes.invite`, `nodes.cancel`, `nodes.allow_flight`, `nodes.forget`, `nodes.stop_sharing` |
| [Controller profiles](controller-profiles.md) | `joysticks.status`, `joysticks.profile`, `joysticks.samples`, `joysticks.devices`, `joysticks.setup`, `joysticks.edit`, `joysticks.axis`, `joysticks.select`, `joysticks.save`, `joysticks.reload`, `joysticks.calibrate` |
| [Stick curves](stick-curves.md) | `tuner.status`, `tuner.load`, `tuner.select`, `tuner.curve`, `tuner.save`, `tuner.discard` |
| [Preferences](preferences.md) | `settings.status`, `settings.open`, `settings.close`, `settings.edit`, `settings.restore`, `settings.save` |
| [Aircraft setup](aircraft-setup.md) | `aircraft.status`, `aircraft.bind`, `aircraft.cancel_bind`, `aircraft.retry_autopilot`, `aircraft.read_navigation`, `aircraft.navigation`, `aircraft.save_navigation`, `aircraft.read_blackbox`, `aircraft.blackbox`, `aircraft.save_blackbox`, `aircraft.erase_blackbox` |
| [Wi-Fi](wi-fi.md) | `wifi.status`, `wifi.open`, `wifi.close`, `wifi.scan`, `wifi.select`, `wifi.power`, `wifi.connect`, `wifi.disconnect` |
| [Enrollment and uploads](enrollment-and-uploads.md) | `account.status`, `account.refresh`, `account.sign_in`, `account.sign_out`, `account.retry_save`, `account.cancel_sign_in`, `recordings.status`, `recordings.uploads` |
| [Pilot history](pilot-history.md) | `account.profile`, `account.refresh_profile`, `account.activity_day` |
| [Release management](release-management.md) | `updates.status`, `updates.check`, `updates.refresh`, `updates.restart` |
| [Developer access](developer-access.md) | `pairing.status`, `pairing.refresh`, `pairing.notice`, `pairing.revoke`, `pairing.cancel` |
| [Developer tools](developer-tools.md) | `debug.status`, `debug.refresh`, `debug.stop` |
