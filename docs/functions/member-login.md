---
sidebar_position: 8
title: Member Login
---

import PosScreen from '@site/src/components/PosScreen';

:::info[Who this is for]
Cashiers who attach a customer membership to the current order.
:::

## Before you start

- Confirm you are on an active order in `Ordering`.
- Confirm customer member ID/QR/barcode is ready.
- Confirm member provider availability (store-configuration dependent).

## Steps

1. Open the target order in `Ordering`.
2. Tap the function menu (three dots).
3. In `Select Function`, tap `Member Login`.

   <PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="Use Next to see more functions when the one you need is missing." />

4. If `Member Login` is on another page, tap `Previous` or `Next`.
5. If `Select Member Provider` appears, select the correct provider for the customer.

   <PosScreen file="functions/fn-member-login-select-provider.png" width={780} height={520} caption="If more than one membership provider is available, select the customer’s provider." />

6. Scan the member QR/barcode, or enter the member ID in the input dialog.
7. Tap `Confirm` if you entered the ID manually.
8. Review the `Member Details` shown on screen.
9. Tap `OK` to return to the order.

## What you should see

- Member information is attached to the order.
- A member tag/label may appear on the order screen (store-configuration dependent).

<PosScreen file="functions/fn-member-login-member-details.png" width={700} height={320} caption="Verify the member ID and name before returning to the order." />

## If something goes wrong

- If `Member Login` is missing, member integrations may not be enabled for your store.
- If you see `Member details unavailable`, verify the customer ID and retry once.
- If you see `Invalid input`, re-enter the member ID in the required format.

## When to ask manager/admin

- Customer says membership is valid but lookup keeps failing.
- Required provider is missing from `Select Member Provider`.
- You need to remove or replace an already-linked member on the order.
