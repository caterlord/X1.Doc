---
sidebar_position: 1
title: Quick Start (15 mins)
---

import PosScreen from '@site/src/components/PosScreen';

For a cashier using an activated register. Have your PIN and a manager available for approvals. Allow extra time for [first-time setup](./first-time-initialization.md).

**Follow the example on paper or in a training environment.** On a live register, use a real customer order. Sending items can start kitchen work and taking payment can charge a customer.

## 1. Check the register

1. Check the shop name on the login screen. Stop if it is wrong.

   <PosScreen file="getting-started/gs-10-login-quick-language-switch.png" width={1050} height={745} caption="Check the shop name at the top right before entering your PIN." />

2. If your shop tracks attendance, open the roster and tap `Clock In`. Follow the approval prompt, enter your staff code and check your name and time.
3. Enter your own PIN and tap `SIGN IN`.
4. Open `Devices` → `Printer`. Run `Test Print` on the printer you will use.

**Ready when** the correct printer produces a readable slip. If nothing prints, [check the queue and connection](../functions/manage-printers.md). If you need help signing in, [check access](./access-and-navigation.md).

## 2. Take an order

Imagine a guest at A02 orders one drink priced at 42 with no ice.

1. Open `Ordering`. Choose `Dine-In` and A02. For a pickup order choose `Takeaway`. If the register opens an order automatically, check its type and number before adding anything.
2. Choose the drink. Select the ice option if offered, then finish any required choices.
3. Check the item, quantity, special request and total with the guest. If the price differs, check the item and extras before asking a manager.
4. Tap `Send` if the kitchen should prepare the order now. For immediate payment, open `Checkout`. To collect later, [find the original order](../client/orders-overview.md) before checkout.

[See the ordering screens](../client/sales-flow.md) · [Correct a table](../functions/change-table.md)

<PosScreen file="client/cl-41-order-item-name-language-mapping.png" width={1120} height={655} caption="On A02, check the drink and the no-ice remark on the left before checkout." />

## 3. Collect payment once

1. Confirm the final amount on screen, including any adjustments. In this example the total is 42.
2. Stay on `Amount` for one payer. Select the agreed payment method, using `More` if needed.
3. Enter the amount received. For an exact payment in this example, enter 42.
4. Tap `Pay` once. Follow any terminal prompts and wait for POS to finish.
5. Check that the order is complete and no balance remains. Match the receipt number and total to the sale.

**No receipt?** If the sale is complete, [reprint the receipt](../functions/reprint-receipt.md). If the result is unclear, [check the payment](../client/payment-errors-and-retry.md) before accepting money again.

<PosScreen file="getting-started/gs-13-first-payment.png" width={940} height={710} caption="For A02 the total is 42. Select the method on the right and check the amount before tapping the green button." />

## 4. Check that you can find the sale

Open `Orders Overview` → `Closed`. Match the transaction number, time and total. If you cannot find it, use `Search` and check the date range. A missing row alone does not prove a failed payment.

<PosScreen file="getting-started/gs-14-first-sale-closed.png" width={1190} height={370} caption="Find A02 and transaction T1002 in the closed list. The total should match the 42 collected." />

Next, review [split payments and deposits](../client/checkout-and-payments.md) or use the [shift checklist](../client/daily-operations.md).
