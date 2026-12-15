---
sidebar_position: 5
title: Reservations
---

:::info[Who this is for]
Owners, admins, and managers who control table booking rules, run the daily booking board, and review booking results for one shop.
:::

## Before you start

- Confirm the brand and shop. A brand administrator saves booking rules. Ask a manager to check access if a control shown here is missing for your shop.
- Confirm the shop already has its dine-in tables and floorplan set up. See [Tables & Floorplan](./tables-and-floorplan.md).
- Decide whether customers can book online immediately or each booking must be approved by staff first.
- Know which time zone the shop operates in. Booking slot times follow the shop's time zone.
- Avoid changing booking rules during a busy service period unless the manager on duty knows about the change.

## Open this page

Choose a page under `Bookings` in the main menu.

- `Booking Board`: review and act on bookings for a selected date.
- `Booking Reports`: review booking volume, covers, and outcome rates for a date range.
- `Booking Settings`: control public booking rules and the booking slot grid for the shop.
- `X1 Floor access` lets you grant or revoke access to X1 Floor for one shop.

The `Bookings` menu also includes `Calendar` (demand by week), `Guest Book` (booking history per guest contact), `Public Booking Page` (the public link and policy preview), and `Availability Rules` (a read-only view of the timing and table rules).

All changes on these pages are shop-level. Always select the correct `Shop` first.

## What this page controls

`Bookings` controls the shop's native table booking board and public booking rules.

Use it to:

- review reservations for a selected date
- create a reservation for a guest who calls or walks in
- confirm, reject, or cancel a booking
- mark a guest as arrived or seated
- assign or review the linked table
- review every status change of a booking in `Status history`
- enable or disable public booking for the shop
- set booking limits such as party size, lead time, and advance booking window
- set the time zone and slot grid used by the public booking page
- review booking volume, covers, no-show rate, and cancellation rate in `Booking Reports`
- grant `Host` or `Manager` access to the host stand

![Check the shop, date and guest before opening a booking.](/img/hq/store-settings/bookings/en/board.png)

*Check the shop, date and guest before opening a booking.*

## Main pages

### Booking Board

`Booking Board` shows the reservations for the selected shop and date.

The board includes:

- `Time`
- `Guest`
- `Party`
- `Table`
- `State`
- `Actions`

Open `Booking details` with the eye icon. Use `Confirm` for a pending request. Use `Mark arrived` when the guest arrives on the booking day. For a phone booking, select `New booking`.

### Booking details and status history

Open a booking from the board to see `Booking details`. The dialog shows the guest's `Phone`, `Email`, `Party`, `Table`, `Guest note`, and `Staff note`. You can change the `Table` and `Staff note` here.

The table lists possible actions. The shop date and time determine which actions appear. Wait until the booking time to mark a no-show. If the service period has ended, choose an available outcome and enter `Resolution reason` when asked.

| Current state | Available actions |
|---|---|
| `Pending` | `Confirmed`, `Rejected`, `Cancelled`, `Arrived`, `Seated`, `No-show` |
| `Confirmed` | `Arrived`, `Seated`, `Cancelled`, `No-show` |
| `Arrived` | `Seated`, `Cancelled`, `No-show` |
| `Seated`, `Check dropped`, `Departed`, `Rejected`, `Cancelled`, `No-show` | No further action in this dialog. |

Check `Status history` for the time and author of each change. An online cancellation by the guest appears as `Guest`. Once seated, continue service in X1 Floor and check the bill in POS if the shop uses one.

![Use the history to check how a request was handled.](/img/hq/store-settings/bookings/en/history.png)

*Use the history to check how a request was handled.*

### Booking Settings

`Booking Settings` controls whether customers can make public bookings for this shop and which time slots they can choose.

| Field | What it controls | When to change it |
|---|---|---|
| `Enable public booking` | Whether guests can book from the public booking page. | Turn on when the shop is ready to take online bookings. |
| `Require manual approval` | New public requests stay `Pending` until staff confirm them. | Turn on when staff should review every request. |
| `Public booking slug` | The last part of the public booking page URL. Lowercase letters, numbers, and hyphens only. The slug must be unique across all shops. | Set once before going live. Change only for brand reasons. |
| `Maximum party size` | Guests can book up to this limit or the largest eligible single table, whichever is smaller. | Check seats on enabled dine-in tables. Arrange larger groups with staff. |
| `Booking duration (minutes)` | How long each booking holds the table. | Match your typical seating time. |
| `Buffer after booking (minutes)` | Extra time blocked after each booking before the table can be booked again. | Increase when tables need turnaround time. |
| `Minimum lead time (minutes)` | How far in advance a guest must book. | Increase when the kitchen or floor needs notice. |
| `Maximum advance window (days)` | How far into the future guests can book. | Match your planning horizon. |
| `Time zone` | `Shop default` uses the shop offset. | For a shop that observes daylight saving, choose its city zone, such as `Australia/Adelaide`. |
| `First slot time` | The earliest booking start time offered each day. | Match the start of service. |
| `Last slot time` | The latest booking start time offered each day. | Set early enough for the booking duration to finish before close. |
| `Slot interval (minutes)` | The gap between booking times offered to guests. | Use shorter intervals for higher turnover. |
| `Booking policies` | Guests see these rules on the booking page. | Revise the policy before sharing the link. |

`First slot time`, `Last slot time`, and `Slot interval (minutes)` build the grid of times guests can choose on the public booking page. All slot times are interpreted in the shop's time zone.

![Review the shop’s booking times and approval rules.](/img/hq/store-settings/bookings/en/settings.png)

*Review the shop’s booking times and approval rules.*

### Booking Reports

`Booking Reports` shows booking volume and outcomes for a date range.

- Choose a preset range: `Last 7 days`, `Last 30 days`, or `Last 90 days`, or choose `Custom` and set `From` and `To`. A report can cover at most 366 days; a longer range is adjusted automatically.
- The stat cards show `Total bookings`, `Total covers`, `No-show rate`, and `Cancellation rate`.
- `Daily breakdown` lists each day with `Date`, `Bookings`, `Covers`, `Honoured`, `No-shows`, `Cancellations`, and a `Distribution` bar.
- `By state` breaks the range down by final booking state.
- `Honoured` includes bookings marked `Arrived`, `Seated`, `Check dropped` or `Departed`. Review the source to distinguish online requests from staff entries.

![Check the date range before comparing bookings and covers.](/img/hq/store-settings/bookings/en/reports.png)

*Check the date range before comparing bookings and covers.*

## Set up online bookings

**Brand administrator**

1. Open `Bookings` → `Booking Settings` and select the `Shop`.
2. Check `Online availability`. If no tables qualify, open `Review tables and seat counts`. Set the actual seat count on an enabled dine-in table before publishing. If staff use X1 Floor, compare the visible table count with the eligible count. Check `Show on floorplan` on each table staff need for seating. A hidden table can still contribute to online availability.
3. Under `Days closed for online bookings`, select weekly closures in `Closed every week on` and exceptions in `Additional closed dates`.
4. Select `Save closed days`. Check existing bookings for those dates separately. A Saturday closure also stops arrivals just after midnight on Saturday, even if service began on Friday.
5. Set `Require manual approval` and enter a unique `Public booking slug`. With approval on, staff must check pending requests.
6. Set `Maximum party size`, `Booking duration (minutes)`, `First slot time` and `Last slot time`.
7. Open `More options`. Check `Time zone`, the booking window, buffer, interval and guest policies.
8. Leave `Enable public booking` off and select `Save` to keep a new page private. To accept bookings, switch it on and select `Save and publish`.
9. Open `Public Booking Page` and select `Open booking page`. Check the restaurant name and future times without submitting a booking.
10. Select `Copy link` or `Download QR code` only after you check the page. Test any website button or QR code on a phone.

![Example only. Share the link shown for your own restaurant.](/img/hq/store-settings/bookings/en/share.png)

*Example only. Share the link shown for your own restaurant.*

## Connect a register if needed

**Brand administrator**. A shop can use online bookings and X1 Floor without a register connection. Leave `Connect to X1 POS` off if staff open bills in POS themselves.

1. Confirm the register is set up for the same shop and has finished syncing.
2. For a published shop, open `Booking Settings` → `POS connection`.
3. Turn on `Connect to X1 POS`. The switch saves separately. Check `Last contact` and wait for `Connected`.
4. If you see `Setup required`, `POS update required` or `POS offline`, ask the manager to check setup, version and connectivity before requesting a bill. Check the table in POS before taking further action.

Turning the connection off stops new requests. It leaves existing bills open. A request already in progress may still finish. Check its result in POS.

![Check closed dates and the separate POS switch for this shop.](/img/hq/store-settings/bookings/en/connection.png)

*Check closed dates and the separate POS switch for this shop.*

## Grant access to X1 Floor

**Manager only**. Confirm which team members should handle bookings for this shop.

1. Open `Bookings` → `X1 Floor access` and check `Shop` if shown.
2. In `Invite by email`, enter the email address the staff member uses to sign in.
3. Under `Role`, select `Host` or `Manager`.
4. Select `Grant access`. Check `Email`, `Role` and `Invited by` in the list.
5. Ask the staff member to sign in to X1 Floor and select the shop. Tell them directly when access is ready.
6. To remove this shop grant, select `Revoke`. Check any separate HQ access with the administrator.

![Compare the saved address and role with the staff sign-in.](/img/hq/store-settings/bookings/en/access.png)

*Compare the saved address and role with the staff sign-in.*

## Create a staff-entered reservation

Use `New booking` when a guest contacts the shop directly.

1. Open `Bookings` -> `Booking Board` and select the correct `Shop`.
2. Select `New booking`.
3. Enter the reservation `Time`.
4. Enter the guest `Name` and `Phone`.
5. Add the guest’s email if supplied. Confirm the details directly with the guest.
6. Enter the `Party` size.
7. Select a `Table` if the table is already known.
8. Add `Guest note` or `Staff note` if needed.
9. Select `Create booking`.
10. If no table is free at that time, the page asks `No table is available at this time — create anyway?`. Select `Create anyway` only when the shop can genuinely take the party; otherwise pick another time.
11. Check that the new reservation appears on `Booking Board`.

## The public booking page and guest self-service

Guests use `https://book.posx1.ai/book/{slug}`. Copy the address from `Public Booking Page`. A new address requires updating any links, signs, QR codes and website buttons.

Ask guests to keep the reference on the result screen. A request awaiting approval still needs staff confirmation. Guests who enter an email address may receive updates about their request, confirmation, rejection or cancellation.

1. Open [Manage a booking](https://book.posx1.ai/manage) or follow the guest’s own management link.
2. Enter the booking reference and the phone number used to book. Keep these details private.
3. Check the original restaurant, date and time. A guest can cancel a `Pending` or `Confirmed` booking **before** its start. If the option is unavailable, call the restaurant.
4. Check the resulting status before leaving the page. For a change of time or party size, contact the restaurant.

## What changes after you save

A guest booking uses the selected shop’s rules. In `Public Booking Page`, `Pause online booking` stops new online bookings and new POS requests. Existing bookings remain on the board. Guests can still check them. Review `Connect to X1 POS` before publishing again because the saved connection choice is retained.

## How to check your change

1. Reopen `Booking Settings` and verify the shop, local time and saved closures.
2. Check a future open day and a closed day on the public page. Compare the times with the restaurant clock.
3. On a training shop only, submit a test request. Check its date, party size and status on `Booking Board`.
4. Open `Booking details` and check `Status history` after confirmation or cancellation.
5. Ask a host to sign in to X1 Floor and confirm that the right shop appears.

## If something goes wrong

- If `Bookings are temporarily unavailable` appears, select `Try again`. If it continues, contact X1 support.
- If a guest cannot book online, confirm `Enable public booking` is on and the `Public booking slug` is correct.
- If saving settings fails with `This public booking link is already used by another shop.`, choose a different `Public booking slug`.
- If saving settings fails with a slug format message, use only lowercase letters, numbers, and hyphens in the slug.
- If guests see the wrong booking times, check `Time zone`, `First slot time`, `Last slot time`, and `Slot interval (minutes)`.
- If no times appear, check `Online availability`, party size, seat counts, closed dates, blocked tables, lead time, advance window and existing bookings.
- If a booking appears under the wrong shop, stop and check the selected brand and shop before editing more reservations.
- If a seated party has no bill, check the request in X1 Floor and the table in POS. Ask the manager before opening another bill.
- If a report range warning appears, the range was longer than 366 days and the end date was adjusted.
- If `Grant access` is unavailable, check `Shop` and the address under `Invite by email`.
- If a staff member cannot see the shop in `X1 Floor`, confirm they were granted access for the same shop and email address they used to sign in.

## When to ask owner/admin

- You are not sure whether online bookings should be public for this shop.
- You need to change approval policy for a live service period.
- A customer dispute depends on the booking's `Status history`.
- The public booking page should use a different URL or policy text for brand reasons.
- No-show or cancellation rates in `Booking Reports` look unusual and may need a policy change.
- You are unsure who should have `Host` or `Manager` access.

## Related guides

- [Seating a booking in X1 Floor](../../client/reservations.md)
- [Tables & Floorplan](./tables-and-floorplan.md)
- [Store Settings overview](./overview.md)
