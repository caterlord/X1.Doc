---
sidebar_position: 2
title: Start Shift
---

import PosScreen from '@site/src/components/PosScreen';

:::info[Who this is for]
Cashiers and shift managers preparing a terminal before taking the first order.
:::

## Before you start

- Terminal is powered on and online
- You know your login PIN
- At least one printer is physically available

## Steps

1. If your shop uses the roster, open it on the login screen and tap `Clock In`. Ask for approval if prompted, enter your own staff code and check the name and time. Skip this step if your shop does not use the roster.
2. Enter your PIN and tap `SIGN IN`. Check that the correct shop opens.
3. Open `Devices` → `Printer`. Select the receipt printer and tap `Test Print`.
4. Check that paper comes out at the right counter and the text is readable. If the job was sent but nothing printed, [check the queue and connection](../functions/manage-printers.md).
5. Open `Ordering`. Check the order type and menu before [taking the first order](./sales-flow.md).

## What you should see

- `Devices` page opens and printer status is healthy
- `Test print sent ... successfully` message appears
- `Ordering` page loads table/order screen normally

<PosScreen file="functions/fn-printer-status-badges.png" width={1040} height={425} caption="Locate the receipt printer by name. Check its status and use the controls on that row." />

![Printer Info status dialog](/img/manual/en/client/cl-02-devices-printer-info-status.png)
![Test Print result](/img/manual/en/client/cl-03-devices-test-print-result.png)

## If something goes wrong

:::warning[`POS Code is required`]
Go to `Settings` -> `General`, fill `POS Code`, then tap `Save`.
:::

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="If the printer list asks for a POS code, check this terminal’s settings first." />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="Enter the POS code assigned to this terminal, then save." />

:::note[Printer not ready]
Check paper/cover/network first, then run `Test Print` again.
:::

## When to ask manager/admin

- You cannot edit settings (`POS Code`, system fields)
- Printer still fails after local checks
- Login/subscription warnings block start of shift
