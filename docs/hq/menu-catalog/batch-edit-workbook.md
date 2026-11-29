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

Use the [workbook field reference](./batch-edit-workbook-fields.md) to check the exact column headings, formats, limits, and which fields accept `[CLEAR]`. See [workbook troubleshooting](./batch-edit-workbook-troubleshooting.md) if HQ flags a file or a value.

## Steps

### Download the workbook

1. Filter items by category, item type, or search in the Batch Edit grid.
2. Select individual items if you want a narrower scope. HQ exports the selected items when you have a selection, including any selected outside the current filter. With no selection, HQ exports all filtered items.
3. Open `Excel workbook` and check the item count.
4. Select the shops in `Target shops`. HQ starts with the shops selected in the grid. Clear the shop selection to export shared item details only.
5. Select `Download workbook`.

![Excel workbook dialog with one filtered item, the Central shop selected, and download and upload controls](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-download.png)

### Choose the export scope

| Task | Items to include | Shops to include |
| --- | --- | --- |
| Rename an item across the brand | Select the items whose shared details should change. | Clear `Target shops` if you only need the shared details. |
| Change a category's prices in two shops | Filter by the category and use the filtered items, or select specific rows. Check for selections made under other filters. | Select both shops. Excel has a separate row per item and shop. |
| Update prices for members of a Modifier Group or Meal Set | Include the member items themselves. Selecting a parent item only includes rows for that selected item. | Select the shops where those group prices should change. |

Changing the filters after a download does not change the workbook you already have. To add a shop or an item, make a new export. Start with a small scope when making your first live changes.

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

Use the filter on the Shop column to work on one location. The following example shows three edits on the same row.

| Shop | Regular price | Out of Stock | Printer 1 |
| --- | --- | --- | --- |
| `Central` | `15.00` | `TRUE` | `8 \| Bar` |

![Microsoft Excel showing a price of 15.00, Out of Stock set to TRUE, and Printer 1 set to 8 | Bar on the Central shop row.](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-edit.png)

*The screenshot hides other columns to show the three edited cells together.*

### Check and apply

1. Return to `Excel workbook` in the same brand.
2. Select the edited file under `Excel file (.xlsx)`.
3. Select `Check workbook`. HQ checks the file and groups the proposed changes. This step saves no menu changes. If HQ lists cell errors, fix those before proceeding.
4. Read the remaining batch and operation counts. An operation can contain several cell edits. HQ separates brand details, shop details, and each group's prices. A batch can contain up to 500 operations, and large reviews can split further.

![The Excel workbook dialog shows four batches waiting for review](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-queue.png)

*Each batch waits for its own review and confirmation.*

5. Select `Review next batch`. Check the item or group name, the shops listed, and the current and proposed values.
6. Expand `Show all effects and synchronization details` in a Menu Items review if you need to check related changes, such as stock counts reset by a switch.
7. Select `I reviewed the changes for the full scope` if asked. Then select the apply button, such as `Apply 3 changes`.
8. Check the applied count. Repeat from `Review next batch` until all intended batches have been applied.

![Review of price, stock status, and printer changes for the Central shop, with the number of remaining batches](/img/hq/menu-catalog/batch-workbook/en/batch-workbook-review.png)

To leave a preview without applying, select `Back to workbook`. If a value changed since export, [use a fresh workbook for the remaining edits](./batch-edit-workbook-troubleshooting.md).

## Worked examples

### Change a price, stock status, and printer at one shop

1. Locate the item and shop together in `Shop item settings`. Use the shop filter in Excel to isolate the shop.
2. Change `Regular price` to `15.00`.
3. Set `Out of Stock` to `TRUE`.
4. Copy the value for the shop's printer from `Reference values` into `Printer 1`.
5. In HQ review, open the affected shop and check all three changes. The item's rows at other shops keep their own values.

### Set a limited stock count with a new price

On the same shop row, set `Limited` to `TRUE` and set `Original Qty` and `Remaining Qty` to the intended counts. Enter `Regular price` on that row if it is missing. For example, enter an original quantity of `20` and a remaining quantity of `12` when eight units have already sold. If you turn limited availability off, check the preview for quantity resets.

### Remove a Meal Set price override

1. Open `Meal Set prices`.
2. Find the existing group, member, and shop on the same row.
3. Enter `[CLEAR]` in the group price cell. The item's `Set Price` at that shop applies when available, followed by the regular price. Enter `0` only when you intend a zero-price override.
4. At preview, verify the group name and shop. Other groups using the same item keep their own prices.

### Change the name shown on POS across the brand

Find the item in `Shared item details` and enter the approved name in `POS Display Name`. In review, verify that the change is in the brand-level batch. To change the kitchen name or printed name, use its own column in the [field reference](./batch-edit-workbook-fields.md).

## What changes after you save

HQ applies each batch when you confirm it. The workbook dialog shows how many batches you applied and how many remain. If you close the dialog and discard the remaining work, already applied batches stay saved.

For 30 days after applying a batch, you can restore the values it changed. Find Menu Item changes in `Batch history` in [Batch Edit Menu Items](./batch-edit-menu-items.md). Find group-price changes in `Batch price history` on `Shop Pricing` in the relevant [Modifier Group](./modifiers.md) or [Meal Set](./meal-sets.md). The restore preview flags newer values that confirming a restore would overwrite.

### Restore one applied batch

1. Open `Batch history` in [Batch Edit Menu Items](./batch-edit-menu-items.md), or open `Batch price history` on `Shop Pricing` for the [Modifier Group](./modifiers.md) or [Meal Set](./meal-sets.md).
2. Match the batch using its scope and `Applied` time. Check `Restore until` for the 30-day deadline.
3. Select `Review restore`.
4. Read the warning and compare the current values with the values to restore. Confirm only after deciding that any newer values flagged by the preview can be overwritten.
5. Select `Restore batch` for Menu Item changes or `Restore prices` for group prices.
6. Verify the affected shop settings, prices, or shared item details again.

## How to check your change

1. Open a few of the affected items or groups in HQ.
2. Select each affected shop and check the saved values.
3. Check an affected item at the target POS if the change affects checkout or kitchen output. For routing, confirm that the item reaches the expected printer or KDS.

## If something goes wrong

Use the [workbook troubleshooting guide](./batch-edit-workbook-troubleshooting.md) to fix a sheet, row, or column error, resolve changes made after export, or recover when some batches have already been applied.

## When to ask an owner or admin

Ask before changing prices or availability across several shops, changing brand details used at every shop, or redirecting kitchen output. Ask for access if HQ blocks download or apply. If an applied batch is over 30 days old, agree on the correction before starting a new batch.
