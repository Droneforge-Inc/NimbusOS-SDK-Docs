# Upload and run an app

For this walkthrough, use [Area](first-app.md) on a bench controller with the aircraft disconnected. You will need an Apps-enabled Nimbus build with the Python runtime, LAN pairing service and SSH access for its kiosk account. Open the Dragonfly Configurator website on your computer with its local helper available. The helper handles the transfer. A computer that only uploads an existing project does not need the Python SDK.

## Pair one controller

1. Open **Nimbus V2 → Upload app** in Configurator.
2. Choose a discovered controller or enter its address. Select **Connect**. Discovery names alone cannot verify a controller’s identity.
3. Read the connection code on the intended controller and enter it on your computer. Select **Verify connection**.

## Review and install

1. Select `app_area.py` and `manifest.json` from the Area folder. If you have only a Python file, complete the details in the editor.
2. Check the tile, permissions, runtime targets and duration. Select **Review upload** and check the destination, filename and fingerprint.
3. Leave the paired controller idle on **Home** or **Apps**. Select **Request upload code** on the computer. The controller opens the review automatically on a compatible build.
4. Check the controller for a replacement warning. The entrypoint filename identifies the installed app, even after a title change.
5. Enter the separate eight-digit upload code on the computer before it expires and select **Upload and install**. A wrong or expired code ends that attempt. Request a new one while paired.
6. Look for **Area** under **Home → Apps**. Select **Disconnect this computer** in Configurator. The app stays stopped until the operator approves a run.

## Optional CLI upload

If you already installed Area through Configurator, skip to [approving a run](#approve-one-run). For a CLI transfer, use a paired computer with a verified SSH host key and an alias that connects without a password prompt.

1. On the controller, open **Apps → Add app**. Without a live Configurator connection, the receiver waits up to 90 seconds for a request.
2. From the Area directory on your computer, run `nimbus-sdk app . --upload my-nimbus`. Replace `my-nimbus` with your controller’s SSH alias.
3. Check the destination and replacement notice. Enter the eight-digit upload code in the terminal within 60 seconds. Look for the installed tile under **Home → Apps**.

## Approve one run

Select **Area**. In Fly, check the local target, display and drawing permissions, and 30-second maximum. Choose **Run once**. The amber outline should appear and clear in about three seconds. The tile remains installed. Every subsequent launch needs a new decision.

Use the running indicator to review the app and choose **Stop**. Ending a script clears its drawings and releases its input. A mission already admitted by Nimbus can continue after the app exits.

## If review does not open

Confirm that pairing is still active, the controller is on Home or Apps and no other transfer or app is active. Older builds may require **Apps → Add app** immediately before requesting the upload code. If the transfer was interrupted, inspect the installed library before retrying.

The connection code grants temporary computer access. The upload code authorizes one installation. Neither grants runtime access. See [permissions and targets](manifest.md).
