# Client, streams and discovery

## Inspect methods without a controller

Run the CLI from the environment containing the [matching SDK](first-app.md).

```sh
nimbus-sdk list map --read-only
nimbus-sdk describe draw.map --json
nimbus-sdk grants screen.status screen.show draw.map
nimbus-sdk schema > nimbus-v1.json
```

The schema includes the method catalog, manifest format, protocol details and helpers. In Python you can inspect one method without opening a session.

```python
from nimbus_sdk import describe, required_grants, search

method = describe("draw.map")
print(method["python"])
print(method["permission"])
print(method["evidence"])

for item in search("camera", read_only=True):
    print(item.name, item.permission)

print(required_grants("screen.status", "screen.show", "draw.map"))
```

`required_grants` lists the minimum permissions for the named methods. Pass every call your app uses. The operator still has to grant those permissions for each run.

## Open a session

Inside an approved app, open one asynchronous context with `async with Nimbus() as nimbus`. Use it on a single event loop. Leaving the context closes its sockets. A desktop preview can exercise your own functions without opening this session.

Inspect `nimbus.session.supports("camera.frame")` to check whether the grant includes the method and `nimbus.session.is_available("camera.frame")` for availability at the last handshake. Conditions can change before a call. Refresh the session snapshot with `await nimbus.connect()`. Use `nimbus-sdk doctor` only in an authorized runtime.

## Read more than one observation

- Pass an observation method from this client that takes no required arguments to `nimbus.watch`. For example, `nimbus.watch(nimbus.controller.status, hz=2)` returns an async iterator. The first sample is always delivered. By default subsequent identical samples are suppressed. The maximum polling rate is 20 Hz.
- Use `nimbus.wait_for` with a read method and predicate to wait for a matching observation. The default timeout is 10 seconds. See [results and errors](results.md).

## Stream camera frames

`nimbus.camera.frames(*, fps=15, reconnect=True)` is a stream over `camera.frame` and uses the `video` grant. Iterate with `async for`. Supply a positive frame rate up to 15. One read is outstanding at a time. A slow reader skips intermediate frames.

Use the current frame’s reference when drawing. Set `reconnect=False` to surface a lost connection instead of waiting for it to return. The [camera starter](examples.md) demonstrates the full loop.

## Wait for an effect

`await op.wait(timeout=30)` follows an existing operation without resending it. `await op.wait_confirmed(timeout=30)` requires positive confirmation. For operations that only acknowledge publication or admission, check the readback described in the method’s reference.


## Build drawing marks

Import drawing helpers directly from `nimbus_sdk`. They build marks on the computer or the controller. Only `draw.map` and `draw.camera` send the marks to a view.

| Helper | Use |
| --- | --- |
| `Point(x, y)` | Express a position as fractions of the viewport or full camera frame. |
| `Point.pixel(frame, x=…, y=…)` | Convert source pixels into fractions of the uncropped frame. |
| `Point.local(right_m=…, forward_m=…)` | Build a local map point expressed in meters. |
| `Point.gps(latitude=…, longitude=…)` | Build a WGS84 map point using named coordinates. |
| `box`, `pixel_box` | Outline a rectangle using fractions or source pixels. |
| `dot`, `label` | Mark or caption a point. |
| `line`, `polygon` | Connect at least two points or close an outline with at least three points. |

Try this snippet offline. It builds a list you can return from the map starter’s `annotate()` function.

```python
from nimbus_sdk import Point, dot, label

center = Point(0.5, 0.5)
marks = [dot(center, color="lime"), label(Point(0.52, 0.5), "Center")]
print([mark.kind for mark in marks])
```

The output is `['dot', 'label']`. Match the point coordinates to the method’s `space` argument for map annotations. See [Fly annotations](reference/fly-annotations.md) for the number of marks and their lifetime.
