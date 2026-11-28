---
title: Import and Export a Batch Edit Workbook
---

## Who this is for

Owners and HQ admins who maintain prices or menu settings in a spreadsheet. Use one Excel workbook to update multiple existing menu items and shop settings, including prices in Modifier Groups and Meal Sets.

## Before you start

- Select the correct brand. You need editing access for the full brand and permission to change prices at the shops you will update.
- Prepare the item list, target shops, and approved values. For routing changes, confirm the destination at each shop before you edit.
- Use a fresh export from HQ and keep a copy of the original. Save the edited file as an Excel workbook (`.xlsx`).

## Open this page

1. Open `Menu Management` → `Menu Items`.
2. Select `Batch edit`.
3. Select `Excel workbook`.

See [Menu & Catalog Management](./overview.md) for related setup tasks.

## What the workbook controls

| Tab | What each row represents | What you can change |
| --- | --- | --- |
| `Shared item details` | One item for the entire brand | Item code, names, category, department, button style, display order, receipt and fulfilment settings, pricing rules, and notes |
| `Shop item settings` | One item at one shop | Regular and set-item prices, takeaway surcharge, supported online price overrides, availability, limited-item counts, printer and KDS slots, and print grouping |
| `Modifier Group prices` | One group member at one shop | The shop price override for that member in that group |
| `Meal Set prices` | One meal-set member at one shop | The shop price override for that member in that meal set |

`Instructions` explains how to edit the file. `Reference values` lists allowed category, department, button style, printer, and KDS values for the export. Keep the `X1 export data` sheet. HQ uses it to compare your edits with the exported values.

## Steps

### Download the workbook

1. Filter items by category, item type, or search in the Batch Edit grid.
2. Select individual items if you want a narrower scope. HQ exports the selected items when you have a selection, including any selected outside the current filter. With no selection, HQ exports all filtered items.
3. Open `Excel workbook` and check the item count.
4. Select the shops in `Target shops`. HQ starts with the shops selected in the grid. Clear the shop selection to export shared item details only.
5. Select `Download workbook`.

![Excel workbook dialog with one filtered item, the Central shop selected, and download and upload controls](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-download.png)

### Edit the workbook

1. Open the downloaded workbook in Excel or an editor that can save `.xlsx`.
2. Find the item, shop, or group on the appropriate tab.
3. Change the cells under the blue column headings. Leave the sheet names, column headings, IDs, and `X1 export data` sheet intact. Use the existing rows for the records you want to update.
4. Save a copy of the edited workbook in `.xlsx` format. If you use a formula to calculate a new price, paste its result as a value and remove the formula before uploading.

| If you want to… | Enter or do this |
| --- | --- |
| Leave a value as it is | Keep the exported value or leave the cell blank. |
| Remove an optional value | Enter `[CLEAR]` where the field supports clearing. In a group price column, this removes the override and lets the item price apply. |
| Enter a price or quantity | Enter a number without a currency symbol. For counts, keep limited availability enabled or turn it on in the same shop row. |
| Change an on/off setting | Enter `TRUE` or `FALSE`. |
| Choose a category, department, or button style | Copy the value for that field from `Reference values`. |
| Change a printer or KDS destination | Copy the value for the correct shop and device type from `Reference values`. Two shops can use the same device name. |
| Add shop settings where a regular price is missing | Set the regular price in that row along with the other supported shop settings. |

For example, to change an item's price and printer at Central, edit both cells on the Central row in `Shop item settings`. Leave its Harbour row as it is. To change the item's printed name across the brand, use its row in `Shared item details`.

Use the filter on the Shop column to work on one location. The following example shows three edits on the same row.

| Shop | Regular price | Out of Stock | Printer 1 |
| --- | --- | --- | --- |
| `Central` | `15.00` | `TRUE` | `8 \| Bar` |

![Microsoft Excel showing a price of 15.00, Out of Stock set to TRUE, and Printer 1 set to 8 | Bar on the Central shop row.](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-edit.png)

*The screenshot hides other columns to show the three edited cells together.*

### Check and apply

1. Return to `Excel workbook` in the same brand.
2. Select the edited file under `Excel file (.xlsx)`.
3. Select `Check workbook`. HQ prepares the batches and reports detected workbook errors. Checking the file saves no menu changes.
4. Select `Review next batch`.
5. Check the affected items and shops, the current and proposed values, and any additional effects shown in the review. A shared item detail can affect every shop that sells the item.
6. Confirm the scope when HQ asks, then select the apply button, such as `Apply 3 changes`.
7. Repeat the review for each remaining batch. HQ separates shared details, shop settings, and each group's prices. A batch can contain up to 500 operations. Large reviews can split further.

![Review of price, stock status, and printer changes for the Central shop, with the number of remaining batches](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-review.png)

If a review finds a value that changed since export, close the dialog and select `Discard remaining batches`. Download a fresh workbook before preparing the remaining edits.

## What changes after you save

HQ applies each batch when you confirm it. The workbook dialog shows how many batches you applied and how many remain. If you close the dialog and discard the remaining work, already applied batches stay saved.

For 30 days after applying a batch, you can restore the values it changed. Find Menu Item changes in `Batch history` in [Batch Edit Menu Items](./batch-edit-menu-items.md). Find group-price changes in `Batch price history` on `Shop Pricing` in the relevant [Modifier Group](./modifiers.md) or [Meal Set](./meal-sets.md). The restore preview flags newer values that confirming a restore would overwrite.

## How to check your change

1. Open a few of the affected items or groups in HQ.
2. Select each affected shop and check the saved values.
3. Check an affected item at the target POS if the change affects checkout or kitchen output. For routing, confirm that the item reaches the expected printer or KDS.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| HQ lists a sheet, row, or field | Open that sheet and fix the listed value. Check the workbook again. |
| A value has changed since export | Download a fresh workbook. Compare the latest value and re-enter the intended edit. |
| A target is unavailable or repeated | Check for copied or edited IDs, disabled items or shops, and items removed from a group. Re-export if the scope changed. |
| A field cannot be edited | Check the field dependencies. For example, a limited-item count needs limited availability, and routing needs a valid shop price and device. |
| The file contains formulas | Paste calculated results as values, remove formulas, and upload again. |
| The export or upload is too large | Narrow the item or shop scope and download separate workbooks. The workbook supports up to 25,000 editable rows and a 12 MiB file. |
| The menu changed after you reviewed it | Return to the workbook and review the batch again. If the exported value is stale, download a fresh workbook. |
| Some batches are already applied | Check the applied count and batch history before retrying. Uploading the same desired values again will report values that already match HQ. |

## When to ask an owner or admin

Ask before changing prices or availability across several shops, changing brand details used at every shop, or redirecting kitchen output. Ask for access if HQ blocks download or apply. If an applied batch is over 30 days old, agree on the correction before starting a new batch.
