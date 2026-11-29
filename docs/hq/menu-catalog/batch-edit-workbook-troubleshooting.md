---
title: Troubleshoot a Batch Edit Workbook
---

Use this guide when HQ rejects a workbook, flags a row, or stops an apply. Follow the [workbook workflow](./batch-edit-workbook.md) for the normal steps and the [field reference](./batch-edit-workbook-fields.md) for allowed values.

## Find the step that stopped

| Where you are | What HQ saved | Where to look |
| --- | --- | --- |
| `Download workbook` or `Check workbook` | No changes from this upload | Check the export scope, file, brand, or listed cells. |
| `Review next batch` | Any earlier batches you confirmed | Check the next batch, especially changes since export and group membership. |
| The apply button | Check the applied count and history | Re-review changes since the preview, or check the batch history before retrying after an interruption. |

## Fix a sheet, row, or column error

1. Read the sheet name and row shown in HQ. If a column is listed, match its full heading or the field name in brackets.
2. Open that sheet in the workbook and go to the Excel row number. Row 1 is the header. Row 2 is the first record.
3. Correct the cell or verify the existing row identification.
4. Save the workbook as `.xlsx`.
5. Select the saved file again and choose `Check workbook`. For a problem found during review, close the dialog and select `Discard remaining batches` first. Earlier applied batches stay saved.

![HQ workbook validation pointing to the Out of Stock column on row 2 of Shop item settings](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-error.png)

*HQ points to the stock status on the second row. Replace the invalid text with `TRUE` or `FALSE`.*

| What HQ flags | Examples to check | Fix |
| --- | --- | --- |
| Invalid value | `Maybe` in `Out of Stock`, a price of `$15.00` entered as text, or three decimals in a price field | Use an allowed value in the [field reference](./batch-edit-workbook-fields.md). For prices, use a number such as `15.00`. |
| Duplicate or unavailable target | A copied row has the same IDs. An item or shop was disabled, or an item was removed from the group. | Keep one row per target. Export again if the catalog changed. Use the fresh workbook's rows to re-enter the intended edits. |
| Field can't be changed with these settings | A limited-item count with limited availability off, a printer from another shop, or routing on a modifier item | Check eligibility and any related cells on the same row. Copy devices from the matching shop in `Reference values`. |
| A value changed after export | A colleague changed the same price while you were editing | Use the steps in **A value changed since export** below. |

HQ may initially show only the first 30 listed issues. Correct the visible ones and check again to find any remaining issues. If a review gives a general error without a row, review the field dependencies and check a smaller scope to isolate the problem.

## Fix a file or scope problem

| What you see | What to do |
| --- | --- |
| Invalid workbook or missing headings | Download a fresh workbook from HQ. Copy only the intended values into its existing rows. Keep sheet names, headings, IDs, and `X1 export data`. |
| Wrong brand | Open the brand that generated the workbook. For a different brand, start with a fresh export for that brand. |
| Formulas in the file | Paste the calculated results as values in the editable cells. Remove formulas anywhere in the workbook, save, and check again. |
| Missing item, shop, or group row | Check the selected item count and `Target shops`. For group prices, select the member item itself. Confirm it belongs to the intended group and the shop is enabled. |
| Export or upload too large | Narrow the item or shop selection. The maximum is 25,000 data rows across the editable worksheets and 12 MiB per file. Multiple shops add rows for each item and its group memberships. |
| Permission error | Ask an owner or admin to check your brand editing access and access to modify prices for the intended shops. |

## A value changed since export

For example, you exported a price of `18.00` and entered `20.00`. Another user set it to `19.00` in HQ before review. HQ flags the conflict so you can decide whether the intended price still makes sense. If the current price is already `20.00`, that value needs no update.

1. Close the review and select `Discard remaining batches` if prompted.
2. Download a new workbook for the remaining targets.
3. Compare the newly exported value with your intended change.
4. Enter the intended value in the fresh file if you still need it. Leave the cell blank to keep the current value.
5. Check and review the fresh file.

## Menu data changed after review

If HQ reports a change after you opened the preview, leave the old preview. Use `Reload` if shown, or choose `Back to workbook`. Select `Review next batch` and compare the new current and proposed values. If HQ then flags an exported value, use a fresh workbook as described above.

## Recover after some batches applied

1. Check the applied-batch count in the workbook dialog.
2. Open `Batch history` for Menu Items or `Batch price history` in the affected group's `Shop Pricing`.
3. Check the recorded batches and the current shop settings before retrying.
4. Use a fresh export for the remaining edits. If you recheck the original file, values already matching HQ need no update, while newer conflicting values still require review.
5. Restore a confirmed batch from its history before `Restore until`. Read the restore warning first. Confirming the restore can overwrite later changes to the same values.

If HQ reports that restore storage is temporarily unavailable, try later. If an apply was interrupted and the outcome is unclear, check history and current values before submitting anything again.

## When to ask an owner or admin

Ask for help when a change affects multiple shops, online selling prices, or shared item settings. If the problem persists, share the brand, shop, sheet and row, the message in HQ, and which batches were confirmed. For review of a live menu, share the smallest relevant example through your usual support channel.
