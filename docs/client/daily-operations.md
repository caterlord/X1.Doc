---
sidebar_position: 2
title: Daily Operations SOP
---

import PosScreen from '@site/src/components/PosScreen';

For cashiers and shift managers. Use this checklist on a register that has already been [activated](../getting-started/first-time-initialization.md). New staff can follow the [first sale example](../getting-started/quick-start-15-mins.md).

## Open the shift

1. Check the shop name and business date. If either is wrong, stop and ask the manager to check the [shop schedule](../hq/store-settings/workday-schedule.md) and terminal assignment.
2. [Clock in if required and sign in](./start-shift.md) with your own PIN.
3. Check [device alerts](./devices.md). Run a test print and confirm which printer produced the slip. Check the payment terminal you plan to use.
4. Open `Ordering`. Check the expected tables or order type and one familiar item and price. Report missing items before taking orders.

**Ready for service** means staff can find the right menu and use the required equipment. You do not need to make a live sale to test the register.

<PosScreen file="client/cl-52-devices-alert-badges.png" width={1160} height={940} caption="A red badge flags a device that needs attention. Open the marked tab before service." />

## During service

- [Take an order](./sales-flow.md) and read back special requests before sending it.
- [Track a pickup](./online-orders.md) by reference or [seat a reservation in X1 Floor](./reservations.md) after checking the party and time.
- [Update availability](./inventory.md) when an item runs out. Check whether the item is unavailable or just limited before changing it.
- [Take payment](./checkout-and-payments.md). If the result is unclear, assign one person to [check the payment](./payment-errors-and-retry.md). Tell the other cashiers to hold that order.

## Hand over without closing the day

1. Stop starting new transactions on this register. Wait for any payment in progress.
2. Open `Orders Overview` → `Open` with the incoming cashier. Match each open order to a table or pickup and name the person taking it over.

   <PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="Match the table, transaction number and total before handing over an open order." />

3. Point out pending approvals, printer problems and any payments still being checked. Record the next action and who owns it.
4. Once the register is clear of active checkouts, [sign out](../getting-started/access-and-navigation.md). The next cashier signs in with their own PIN.

**Example handover** — A02, transaction 1042, 18:10, amount 42. Terminal approved, POS result unclear. Sam is checking the payment. Do not collect again.

## Close the business day

**Manager only.** Reconcile payments, [cash movements](../functions/pay-in-pay-out.md) and [reports](./reports.md) for the same business date. Resolve discrepancies before [running day-end](./end-of-day.md). If service continues under the next shift, stop at handover.

[Find a problem by symptom](../reference/troubleshooting.md) · [POS screen guide](./overview.md)
