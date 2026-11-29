---
title: 批量编辑工作簿字段参考
---

编辑从 HQ 下载的工作簿时，用本页核对字段。下载和上传步骤请参阅[使用 Excel 工作簿导入和导出批量编辑](./batch-edit-workbook.md)。

## 编辑前

先从要更改的品牌下载新的 `.xlsx`，并保留原文件以核对导出值。筛选或排序时保留完整数据行。`Shared item details` 的项目编号可以编辑，菜品 ID、门店 ID 和群组 ID 要留在原数据行。

## 识别工作表标题

每个可编辑列的标题都包含 HQ 标签及方括号中的固定字段名称，例如 `原价 [price]`。标签采用导出时的语言。使用其他语言时，可以根据方括号内的名称找到同一列。请保留完整标题。灰色列标识现有项目、门店或群组，蓝色列用于填写更改。

## 在 Excel 中输入值

| 数据类型 | 输入方式 | 示例 |
| --- | --- | --- |
| 文本 | 项目编号以零开头时，保留为文本。从另一个文件复制时，使用粘贴值。 | `00100` |
| 数字 | 使用数字单元格，或输入以小数点分隔的数字。省略货币符号、百分号和千位分隔符。 | `15.50` |
| 开关 | 输入 Excel 布尔值，或输入 `TRUE`、`FALSE` 文本。 | `FALSE` |
| 现有选项 | 从 `Reference values` 复制该字段的完整值。分隔符前的数字标识具体选项。设备必须与门店和设备类型匹配。 | `8 \| 吧台` |
| 保留原值 | 保留导出的值或留空。原样上传工作簿会得到零项更改。 | 空白单元格 |
| 清除 | 在支持清除的字段输入 `[CLEAR]`。如果文本字段需要保存字面上的 `[CLEAR]`，输入 `\[CLEAR]`。 | `[CLEAR]` |

## Shared item details

每行更改整个品牌共享的一个项目。需要在各门店使用相同名称、分类或规则时，使用此工作表。

| 工作簿字段 | 影响范围和输入方式 |
| --- | --- |
| `项目编号 [itemCode]` | 保留为文本，最多 20 个字符。粘贴后确认开头的零仍然存在，并确认品牌内其他已启用项目没有使用相同编号。 |
| `项目名称 [itemName]` | 输入主要名称，最多 100 个字符。其他显示场景请使用相应的名称列。 |
| `厨房名称 [kitchenName]`, `商品名称（备用） [alternateName]`, `厨房名称（备用） [kitchenAlternateName]`, `商品备注 [remarks]` | 输入厨房名称、备用名称或备注。每列最多 100 个字符，或输入 `[CLEAR]`。 |
| `分类 [categoryId]`, `部门 [departmentId]`, `按钮样式 [buttonStyleId]` | 从 `Reference values` 复制现有分类、部门或按钮样式。 |
| `显示顺序 [displayIndex]` | 输入非负整数设置显示顺序，例如 `10`。 |
| `POS 显示名称 [posName]` | 输入 POS 显示名称，最多 50 个字符。使用 `[CLEAR]` 清除。 |
| `POS 显示名称（备用） [posAlternateName]`, `公开显示名称 [publicName]`, `公开显示名称（备用） [publicAlternateName]`, `POS 打印名称 [printedName]` | 在相应列输入 POS 备用名称、公开显示名称、备用公开名称或 POS 打印名称。每列最多 100 个字符，或输入 `[CLEAR]`。 |
| `员工备注 [description]` | 输入最多 4,000 个字符的员工备注，或使用 `[CLEAR]`。 |
| `收据/发票商品 [showOnReceipt]`, `收据/发票价格 [showPriceOnReceipt]` | 分别用 `TRUE` 或 `FALSE` 设置小票是否显示项目和价格。 |
| `堂食订单 [dineIn]`, `外带订单 [takeaway]`, `外送订单 [delivery]` | 在品牌中支持的订单类型输入 `TRUE`，要关闭的类型输入 `FALSE`。 |
| `厨房清单 [kitchenChecklist]`, `必须组合 [comboRequired]` | 用 `TRUE` 或 `FALSE` 设置厨房清单和套餐要求。应用后在受影响的 POS 流程中核对。 |
| `份量 [servingSize]`, `制作秒数 [productionSeconds]` | 份量可用非负数，最多两位小数。制作秒数使用非负整数。两列均可用 `[CLEAR]` 清除。 |
| `手动价格 [manualPrice]`, `手动名称 [manualName]` | 用 `TRUE` 或 `FALSE` 设置手动输入价格或名称。应用后确认 POS 提示。 |
| `不可折扣 [nonDiscountable]`, `不收服务费 [nonServiceCharge]`, `不计税 [nonTaxable]` | 输入 `TRUE` 启用对应的豁免。更改收费或税项前先取得同意。 |
| `可用积分付款 [allowPointsPayment]`, `不计积分 [noPointEarning]` | 各积分规则均用 `TRUE` 或 `FALSE`。更改积分使用或获取方式时，请同时核对两列。 |
| `系统备注 [systemRemark]` | 输入最多 200 个字符，或使用 `[CLEAR]`。 |

## Shop item settings

每行只更改一家门店的一个项目。需要在多家门店设置相同值时，逐行修改指定门店，并在 HQ 中检查每家门店。

| 工作簿字段 | 影响范围和输入方式 |
| --- | --- |
| `原价 [price]` | 输入门店原价，最多两位小数。如果该项目在此门店没有原价，请在同一行输入原价和需要原价的其他设置。 |
| `套餐价格 [setItemPrice]` | 输入项目在本店作为套餐成员出售时的默认价格。使用非负数，最多两位小数。用 `[CLEAR]` 移除默认价后，没有群组自定义价时使用原价。 |
| `外带附加费 [takeawaySurcharge]` | 输入非负金额，最多两位小数。设置 `0` 可取消附加费。 |
| `Foodpanda 外送价 [foodpandaDeliveryPrice]`, `Foodpanda 自取价 [foodpandaPickupPrice]`, `Keeta 外送价 [keetaDeliveryPrice]`, `Keeta 自取价 [keetaPickupPrice]` | 设置或清除指定渠道和订单类型的自定义价格。使用非负金额，最多两位小数，或输入 `[CLEAR]`。如果 HQ 阻止更改，请检查同一门店其他未启用的渠道价格。 |
| `在门店启用 [enabled]`, `售罄 [outOfStock]` | 使用 `在门店启用 [enabled]` 控制这家门店是否发布该项目，使用 `售罄 [outOfStock]` 设置售罄状态。两列均用 `TRUE` 或 `FALSE`。 |
| `限量 [limited]` | 输入 `TRUE` 开启限量供应。关闭后，两个数量字段可能重置为零。请在预览中核对额外更改。 |
| `原始数量 [quantity]`, `剩余数量 [soldCount]` | 输入初始数量或当前剩余数量。使用非负数，最多三位小数。保持限量供应开启，或在同一门店数据行开启。 |
| `群组打印 [groupPrintByPrinter]` | 在支持的项目中用 `TRUE` 或 `FALSE` 设置该门店的分组出单。 |
| `打印机 1 [printer1]`, `打印机 2 [printer2]`, `打印机 3 [printer3]`, `打印机 4 [printer4]`, `打印机 5 [printer5]` | 从 `Reference values` 复制这家门店的打印机值。使用 `[CLEAR]` 移除该列的分配。应用后在 POS 测试受影响的项目。 |
| `KDS 1 [kds1]`, `KDS 2 [kds2]`, `KDS 3 [kds3]`, `KDS 4 [kds4]`, `KDS 5 [kds5]` | 复制同一家门店的 KDS 值。使用 `[CLEAR]` 移除该列的分配。口味项目无法使用这些工作簿字段设置出单。 |

## Modifier Group prices 和 Meal Set prices

每行代表一个群组、一个现有群组成员和一家门店。价格列为 `原价 [groupPrice]`。

| 工作簿字段 | 影响范围和输入方式 |
| --- | --- |
| 设置自定义价格 | 输入大于或等于零的金额，最多两位小数，例如 `4.50`。`0` 表示明确设置零价。 |
| 移除自定义价格 | 在群组价格字段输入 `[CLEAR]`。X1 先使用项目在该门店的套餐价，再使用原价。 |
| 保留价格 | 保留导出的值或留空。导出的群组价格为空，表示沿用项目价格。 |
| 选择其他群组或门店 | 找到对应群组、成员和门店的现有数据行。如果工作簿中没有该行，请选择该成员项目和目标门店后重新导出。 |

如果上传或检查时遇到问题，请参阅[排查批量编辑工作簿问题](./batch-edit-workbook-troubleshooting.md)。
