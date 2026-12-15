# Configure the manifest

The controller uses `manifest.json` to display a tile and ask for access. The example below is the file produced by [the map starter](first-app.md).

```json
{
  "name": "Area",
  "entrypoint": "app_area.py",
  "description": "Show the local Fly map and highlight a sample area for three seconds.",
  "icon": "map",
  "version": "1.0.0",
  "permissions": [
    "display",
    "draw"
  ],
  "targets": [
    "local"
  ],
  "seconds": 30
}
```

## What to check before uploading

- Keep the entrypoint filename identical to the selected Python file. To install a separate copy, use a distinct filename and update the manifest. A different title alone still replaces the original.
- Choose an icon identifier from the list below or use the Configurator picker. The controller renders a built-in symbol.
- Request only the permissions and targets the app needs. The target list governs the run. Only the connected controller receives the upload.
- The UTF-8 entrypoint can be up to 1 MiB. Keep the manifest small. Configurator accepts a manifest file up to 8 KiB and the transfer header must also fit 8 KiB after the size and digest are included.
- The runtime provides Python, the Nimbus SDK and PyZMQ. Local helper files, desktop packages and tests do not transfer. Keep runtime logic in the entrypoint.

## Try a different icon

In the Area folder, preview a new tile name and icon without changing the saved file.

```sh
nimbus-sdk app . --name "Area preview" --icon map-pinned
```

To keep the change, edit `name` and `icon` in `manifest.json` or choose them in Configurator. Run `nimbus-sdk app .` to check the file on disk. See [Upload and run](upload.md) to install the app.

## Supported fields

### `name`

Title on the Apps tile.

Required · `str` · min characters 1, max characters 40

### `entrypoint`

Single Python filename that identifies the installed app.

Required · `str` · max characters 96, pattern `^[A-Za-z0-9_][A-Za-z0-9_.-]{0,92}\.py$`

### `description`

One line describing the app to the operator.

Default `''` · `str` · max characters 160

### `icon`

Icon on the Apps tile.

Default `'code'` · `'code'`, `'orbit'`, `'timer'`, `'aperture'`, `'scan-line'`, `'notebook-text'`, `'map-pinned'`, `'map'`, `'map-pin'`, `'map-pin-plus'`, `'map-pin-house'`, `'map-plus'`, `'camera'`, `'video'`, `'image'`, `'focus'`, `'eye'`, `'layers'`, `'route'`, `'navigation'`, `'compass'`, `'chart-line'`, `'activity'`, `'radio'`, `'cloud'`, `'box'`, `'zap'`

### `version`

Version of this app shown at review.

Default `'1.0.0'` · `str` · min characters 1, max characters 24, pattern `^[A-Za-z0-9_.-]+$`

### `permissions`

Requested access. Each launch requires local approval.

Default `['telemetry']` · array of `'account'`, `'display'`, `'draw'`, `'flight'`, `'intelligence'`, `'missions'`, `'network'`, `'nodes'`, `'settings'`, `'sticks'`, `'system'`, `'telemetry'`, `'video'` · min items 1, max items 16, unique items

### `targets`

Use local or an explicitly selected paired node ID.

Default `['local']` · array of `str` · min items 1, max items 16, unique items

### `seconds`

Maximum run time in seconds.

Default `60` · `int` · min 1, max 3600
