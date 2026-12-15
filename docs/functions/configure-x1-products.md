---
title: Configure X1 Products
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Manager or authorized staff configuring X1 product devices.
:::

## Before you start

- You are signed in with device-setting permission
- `POS Code` is set

## Steps

1. Open `Devices`.
2. Select `X1 Products`.
3. Tap `Set up` or `Manage` beside the product.
4. Save the configuration.

## What you should see

Each product shows its connection summary. Paired devices appear under their product, with a status next to each name.

<PosScreen file="client/cl-36-devices-x1-products-tab-list.png" width={1056} height={740} caption="Check which displays and kiosks are connected before pairing another device." />

## Product-specific dialogs

<Tabs>
  <TabItem value="customer-display" label="Customer Display">

Open `Customer Display` under `Devices` → `X1 Products` on the staff POS. Register both devices to the same shop and connect them to the same local network.

Turn on `Enable customer display host` on the staff POS.

If the display shows `Nearby POS terminals`, follow these steps.

1. Check the `Name on customer display`.
2. Tap `Pair` beside that name on the customer display.
3. Check the requesting device name on the POS and tap `Allow`.
4. Enter the eight-character code from the POS on the customer display within two minutes.
5. Tap `Confirm`.

Add an item to a test order on the POS and check that it appears on the display. A display paired this way can reconnect to the same POS when either device gets a new network address on the same network.

If the request expires, tap `Pair` again. If the terminal is missing or your app does not show nearby terminals, use `Scan QR` when available, or paste the POS link into `Pairing link` and tap `Use link`.

![Pair with the correct register in the Nearby POS terminals list.](/img/manual/en/client/customer-display-nearby-pos.png)

<PosScreen file="functions/fn-x1-customer-display-host-dialog.png" width={1056} height={840} caption="Match the POS name on the customer display. Pairing details are hidden here." />

  </TabItem>
  <TabItem value="pickup-display" label="Pickup Display">

Use the `Pickup Display` dialog on the POS to set `Enable pickup display` and `Controller mode`. To pair a display with a controller, register both devices to the same shop and connect them to the same local network.

1. On the display, find your controller under `Nearby controllers`.
2. Tap `Pair` beside the controller name.
3. On the controller, check the requesting display name and tap `Allow`.
4. Enter the eight-character code on the display within two minutes.
5. Tap `Confirm`.

Check that the display shows the controller's pickup queue. If the controller does not appear, use `Scan QR` when available or paste the controller's link into `Pairing link` and tap `Use link`.

<PosScreen file="functions/fn-x1-pickup-display-dialog.png" width={1056} height={840} caption="Choose whether this POS controls the display or pairs with another controller." />

When this register hosts the display, open `Pickup` in the sidebar to manage the queue. If you mark a ticket collected by mistake, tap `Undo`. If the prompt has closed, find the ticket in `History` and tap `Restore`. Check that it returns to the queue. The controller keeps closed tickets for two days by default. Managers can choose 1–10 days in `Pickup Controller` → `Settings` → `History`.

{/* Screenshot pending: fn-pickup-history-restore.png */}

  </TabItem>
  <TabItem value="express-checkout" label="Express Checkout Kiosk">
Opens kiosk pairing dialog (`Express Checkout Kiosks`) to pair/remove kiosks and review connected/disconnected status.

<PosScreen file="functions/fn-x1-express-checkout-kiosk-dialog.png" width={1056} height={840} caption="Check the kiosk list on the right before pairing a new kiosk." />

  </TabItem>
</Tabs>

## Rename or reconnect a display

1. On the Customer Display or Pickup Display pairing or reconnect screen, tap `Edit` beside `Device name`.
2. Enter a name that staff can recognize, such as `Front display`.
3. Tap `Confirm`.

Check that the new device name appears next to the version at the bottom of the display. Existing pairings continue after a rename.

On the reconnect screen, look below the connection status for the paired terminal or controller name. When a name is unavailable, the display shows the network address and port. Confirm both devices are on the same local network, then tap `Retry`. Use `Re-pair` when you need to pair the display again or choose a different terminal.

![Customer Display reconnecting to Front counter, with its own device name beside the version.](/img/manual/en/client/customer-display-reconnect.png)

### Change a staff register's POS Code

1. Open `Settings` on the staff POS.
2. Select `General`.
3. Enter a unique `POS Code` for the register.
4. Tap `Save`.

Check that the new code appears in nearby discovery. The code is also used in new logs and applicable transaction records.

## If something goes wrong

:::warning[Product device shows disconnected]
Open `Info`, verify host/controller pairing values, then retry connection.
:::

## When to ask manager/admin

- Pairing data is unknown or invalid
- Product device remains disconnected after re-pair/retry
