---
sidebar_position: 7
title: End of Day
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[Manager only]
Day-end is irreversible. For a change of cashier, use the [shift handover](../client/daily-operations.md). Leave the business day open if any payment is uncertain.
:::

## Before you close

1. Open `Orders Overview` → `Open`. Check each order with the cashier. Resolve outstanding orders and [uncertain payments](./payment-errors-and-retry.md) before closing.
2. Check [cash paid in and out](../functions/pay-in-pay-out.md). Compare the drawer count with the opening float plus cash collected and paid in, less cash refunds and payouts. Investigate differences before proceeding.
3. Compare electronic payments with the provider totals for the same period. Record any differences and check the individual transactions.
4. Check the [printer](../functions/manage-printers.md) and `Settings` → `Report` → `Daily Report Sections`. Use `Show advanced sections` if needed.

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="Check the report sections you need before closing the day." />

## Close the correct business day

Open `More Tools` → `Day-end`.

<PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="Choose the tool for your task. The cards available depend on the register setup." />

- `Day-end current` closes the pending business period shown. Check its start and end times against the [shop schedule](../hq/store-settings/workday-schedule.md). A shop closing after midnight may still be finishing yesterday’s business.
- `Day-end selected day` closes the specific business date you select. Use it only when you have verified which date is outstanding. The turnover is recorded for that date.

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="Check the pending period on the left before using the date picker on the right." />

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="This is the last chance to cancel. Confirm only after checking the business period." />

Read the warning. If the period is correct and all checks are complete, confirm once. Wait for `Day-end completed`. POS signs you out after a successful close.

## Check the result

Sign back in to check `Reports` → `Sales Report` for the same business period. Compare the date and totals with the closing records. Keep the report with the cash count and terminal totals.

- **An open order blocks closing.** Find the order in [Orders Overview](./orders-overview.md). Check with the cashier before making changes. Do not void a genuine sale to clear the warning.
- **No pending day or already processed.** Check the original report and the schedule. POS blocks duplicate day-end. Do not choose another date to bypass the message.
- **Nothing printed.** Check the [print queue](../functions/manage-printers.md). To print the sales report, open [Reports](./reports.md) and use `Print`. Never repeat day-end for a printout. Adjust missing report sections before the next close.
- **The date or totals look wrong, or completion is uncertain.** Stop and give the administrator the shop, register, business period, exact message and expected and actual totals.

After closing, older local history may be removed according to `Settings` → `Operation` → `Clearing`. This [cleanup](../reference/data-retention-and-storage.md) excludes open workdays and unclosed orders.
