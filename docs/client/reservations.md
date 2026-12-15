---
title: Seating a booking in X1 Floor
---

:::info[Who this is for]
Hosts seating a party and cashiers checking the bill. Use the steps that match the options enabled for your shop.
:::

## Before you start

- Manage reservations in [HQ Bookings](../hq/store-settings/reservations.md) or X1 Floor. Use POS for table orders and payment.
- Sign in to X1 Floor with the email approved for this shop. Check the shop, service date, name, time and party size.
- Ask the shift manager whether `Connect to X1 POS` is on. If it is off, staff handle bills directly in POS.
- If a bill is already open, check it with the cashier before requesting one.

## Seat a reservation

1. Open the booking in `The Book`. For a pending request, verify capacity before you select `Confirm`.
2. When the guest arrives, select `Seat`. If you already marked the guest `Arrived`, select `Seat party`.
3. Select an available table with enough seats.
4. In `Confirm seating`, check the guest and table, then select `Seat party` once.
5. Check that the party appears at the selected table. For a waiting party, use `Waitlist`, select the party and table, then choose `Confirm seating`.

![Available tables highlighted for a party of two](/img/manual/en/client/booking-select.png)

*Choose a highlighted table that fits the party. The map shows the guest and party size above the tables.*

![Confirm seating for two at T4](/img/manual/en/client/booking-seat.png)

*Check the guest, party size and table number before selecting `Seat party`.*

## What you should see

| Situation | What to do |
|---|---|
| No POS connection or joined tables | Check that the party is seated in Floor. Check the table in `Table Order` on POS and open a bill there if needed. |
| `Waiting for POS…` | Leave the request in place. Ask the cashier to check the table before opening or moving a bill. |
| `POS linked` | Check the table and party against the existing bill in POS. Continue taking orders on that bill. |

Seating and opening a bill have separate results. For an unlinked booking, use `Request POS bill` only when available and after the cashier confirms there is no open bill or earlier request for this party.

## If something goes wrong

1. When you see `POS not synced`, leave the party seated. Check the register, connection, shop and table with the cashier.
2. If `Check POS status` appears, use it to look up the original request.
3. If no bill exists and `Check & retry` is available, retry from the **same** request. Check for `POS linked` before continuing.
4. If a bill already exists, stop. Ask the manager to reconcile it before any other bill is opened.

![A seated party with an offline register](/img/manual/en/client/booking-pos-offline.png)

*The table stays occupied while the cashier checks the register.*

![The booking after POS confirms the link](/img/manual/en/client/booking-pos-recovered.png)

*Check the table again after POS confirms the request.*

## Move a seated party

1. If the shop allows moves, select `Move table` and choose a free table.
2. Check both table numbers and select `Confirm table move`.
3. Wait for confirmation. When a bill is linked, check that it reached the new table in POS. If there is no confirmation, ask the manager to check both tables before moving the bill again.

![Confirm a move from T4 to T6](/img/manual/en/client/booking-move.png)

*Verify the original table and destination before selecting `Confirm table move`.*

## When to ask the manager

- For `POS needs review` or `Earlier POS request needs attention`, ask the manager to compare the actual bill and booking. Do not send another request.
- **Manager only.** Use `Mark reviewed` only after checking the bill and the booking. This records your review and keeps the current assignments. If `Dismiss request` is available, use it only after confirming that the request did not open a bill and the team has stopped retrying.
- Ask the manager if the venue is missing, access is denied or the table count is wrong.

## Related guides

- [Booking rules and X1 Floor access](../hq/store-settings/reservations.md)
- [Change Table in POS](../functions/change-table.md)
- [POS overview](./overview.md)
