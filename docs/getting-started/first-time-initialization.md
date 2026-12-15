---
sidebar_position: 1
title: First-Time Initialization
---

import PosScreen from '@site/src/components/PosScreen';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[Who this is for]
Store manager or setup owner preparing a terminal for first use.
:::

## Before you start

- Stable internet connection
- HQ sign-in details or a device pairing code from [My Subscriptions](../hq/marketplace/my-subscriptions.md)
- Correct brand/shop assignment in HQ
- Active subscription for the selected product type
- Language defaults to `English` until you choose another language

## Steps

1. On `Select language`, choose `English`, `繁體中文`, or `简体中文`, then tap `Next`.

   ![Step 1 - Select language](/img/manual/en/getting-started/miss_0_select_language.png)

   **Using a pairing code?** Choose `Pair with a code` if available and follow the [tablet pairing guide](../hq/marketplace/my-subscriptions.md). The code selects the brand and shop. Continue at step 4.

2. On `Login with HQ`, enter credentials and tap `Next`.

   ![Step 2 - Login with HQ](/img/manual/en/getting-started/initialize-step1-hq-login.png)

3. On `Select Brand and Shop`, choose brand and shop, then tap `Next`.

   ![Step 3 - Select Brand and Shop](/img/manual/en/getting-started/gs-02-initialize-step2-brand-shop.png)

4. Tap the card for this device on `Select Product Type`. For a staff register, choose `POS`.

   Check the blue border and checkmark, then tap `Next`.

   <PosScreen file="getting-started/gs-03-initialize-step3-product-type.png" width={1024} height={768} caption="The POS card shows a tablet with a menu and an order." />

5. For `POS` only, check `Select Mode`. Keep `Master` selected for the main register. If this tablet connects to an existing Master, choose `Slave`.

   Tap `Next`. For other product types, setup goes straight to `Review your Settings`.

   <PosScreen file="getting-started/gs-step5-select-mode.png" width={1024} height={768} caption="Master is selected by default. The bright tablet shows which role this device will have." />

6. On `Review your Settings`, verify details and tap `Activate`.

   ![Staff register setup showing the suggested POS Code.](/img/manual/en/getting-started/initialize-staff-pos-code.png)

   ![Display setup showing the suggested device name.](/img/manual/en/getting-started/initialize-device-name.png)

7. On `Downloading your settings`, wait until all setup items finish.

   ![Step 7 - Downloading your settings](/img/manual/en/getting-started/gs-05-initialize-step6-downloading.png)

### Review the terminal or device name

- For a staff register, check `POS Code`. A new register can use the suggested code or a unique code of your choice. You can change the code later in `Settings` → `General`. The code appears in nearby discovery and is used in new logs and applicable transaction records.
- For a display or another companion device, check `Device name`. Keep the suggested name or enter one that helps staff identify the device during nearby pairing.

See [Configure X1 Products](../functions/configure-x1-products) for instructions on pairing and renaming a display.

:::tip[Language behavior during setup]
Your selected setup language is applied immediately during the wizard, including step titles and button text.
:::

## After setup

A new Android register must finish its first sync before staff can sign in. If the download stops, reconnect to the internet and tap `Sync` again to resume setup. If prompted, choose how many days of past orders to download.

<Tabs>
  <TabItem value="no-sync" label="No sync prompt">
1. Terminal returns to normal login flow.
2. Staff can sign in and start shift.
  </TabItem>
  <TabItem value="sync-required" label="Sync prompt appears">
1. Select sync days (`1`, `3`, `5`, or `7`).
2. Tap `Sync`.
3. Tap `Completed. Click to login`.

![Order data sync prompt](/img/manual/en/getting-started/miss_2_sales_data_sync.png)
![Order data sync complete](/img/manual/en/getting-started/miss_1_sales_data_sync_complete.png)
  </TabItem>
</Tabs>

## If something goes wrong

:::warning[`No Available Subscription`]
Stop setup. Ask manager/admin to verify the shop subscription in HQ before you continue. They should check whether the shop has an available X1 POS seat, whether an old terminal still occupies the seat, or whether a recently deleted POS shop profile released its seat correctly. When reporting the issue, share this screen so they can see the exact setup state.
:::

<PosScreen file="getting-started/gs-10-initialize-no-available-subscription.png" width={1024} height={768} caption="When No Available Subscription appears, Next is disabled." />

:::warning[Cannot continue from `Login with HQ`]
Check HQ credentials and internet connectivity, then retry.
:::

:::note[Setup language looks wrong]
Go back to `Select language`, choose the language again, and continue.
:::

:::note[Download step is stuck]
Use `Retry` only when a setup item fails. Use `Reset` only if you need full restart.
:::

## When to ask manager/admin

- HQ account or shop assignment is incorrect
- You see `No Available Subscription`
- Setup cannot complete after a clean retry
