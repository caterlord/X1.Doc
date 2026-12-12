---
sidebar_position: 6
title: Day-end
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[Manager only]
Day-end is irreversible. For a change of cashier, use the [shift handover](../client/daily-operations.md). Leave the business day open if any payment is uncertain.
:::

1. Complete the [closing checklist](../client/end-of-day.md). Check open orders, cash, electronic payments and report settings.
2. Open `More Tools` → `Day-end`. Check the business period before choosing an action.

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="Check the pending period on the left before using the date picker on the right." />

- `Day-end current` closes the pending business period shown. Check its start and end times against the [shop schedule](../hq/store-settings/workday-schedule.md). A shop closing after midnight may still be finishing yesterday’s business.
- `Day-end selected day` closes the specific business date you select. Use it only when you have verified which date is outstanding. The turnover is recorded for that date.

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="This is the last chance to cancel. Confirm only after checking the business period." />

Read the warning. If the period is correct and all checks are complete, confirm once. Wait for `Day-end completed`. POS signs you out after a successful close.

Check the report for that business period. If the day is already closed, the printer fails or totals differ, [check the result](../client/end-of-day.md) before doing anything else. Never close another date to replace a missing printout.
