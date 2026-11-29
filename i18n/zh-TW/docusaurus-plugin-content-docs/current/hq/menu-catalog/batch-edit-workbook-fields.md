---
title: 批次編輯活頁簿欄位參考
---

編輯從 HQ 下載的活頁簿時，請用本頁核對欄位。下載和上傳步驟請參閱[以 Excel 活頁簿匯入及匯出批次編輯](./batch-edit-workbook.md)。

## 編輯前

先從要更改的品牌下載新的 `.xlsx`，並保留原檔以核對匯出值。篩選或排序時保留完整資料列。`Shared item details` 的項目編號可編輯，品項 ID、門市 ID 及群組 ID 則須留在原有資料列。

## 辨識工作表標題

每個可編輯欄位都以 HQ 標籤開頭，括號內是固定欄位名稱，例如 `原價 [price]`。標籤會跟隨匯出時的語言。切換語言時，可以用括號內的名稱辨識同一欄。請保留完整標題。灰色欄辨識現有項目、門市或群組，藍色欄可輸入變更。

## 在 Excel 輸入數值

| 資料類型 | 輸入方式 | 例子 |
| --- | --- | --- |
| 文字 | 若項目編號以零開頭，請將它保留為文字。從另一個檔案複製時，使用貼上值。 | `00100` |
| 數字 | 使用數字儲存格，或輸入以小數點分隔的數字。省略貨幣符號、百分號和千位分隔符號。 | `15.50` |
| 開關 | 輸入 Excel 布林值，或輸入 `TRUE`、`FALSE` 文字。 | `FALSE` |
| 現有選項 | 從 `Reference values` 複製該欄位的完整值。分隔符號前的數字代表指定選項。裝置必須符合門市及類型。 | `8 \| 吧台` |
| 保留原值 | 保留匯出值或留空。原樣上傳活頁簿會得到零項變更。 | 空白儲存格 |
| 清除 | 在支援清除的欄位輸入 `[CLEAR]`。若文字欄位要保存字面上的 `[CLEAR]`，輸入 `\[CLEAR]`。 | `[CLEAR]` |

## Shared item details

每列更改整個品牌共用的一個項目。需要在各門市使用相同名稱、分類或規則時，使用這張工作表。

| 活頁簿欄位 | 影響範圍及輸入方式 |
| --- | --- |
| `項目編號 [itemCode]` | 保留為文字，最多 20 個字元。貼上後確認開頭的零仍在，並確認品牌內其他已啟用項目沒有使用相同編號。 |
| `項目名稱 [itemName]` | 輸入主要名稱，最多 100 個字元。其他顯示場合請用相應的名稱欄。 |
| `廚房名稱 [kitchenName]`, `商品名稱（備用） [alternateName]`, `廚房名稱（備用） [kitchenAlternateName]`, `商品備註 [remarks]` | 輸入出單名稱、第二名稱或備註。各欄最多 100 個字元，或輸入 `[CLEAR]`。 |
| `分類 [categoryId]`, `部門 [departmentId]`, `按鈕樣式 [buttonStyleId]` | 從 `Reference values` 複製現有分類、部門或按鈕樣式。 |
| `顯示順序 [displayIndex]` | 輸入非負整數設定顯示順序，例如 `10`。 |
| `POS 顯示名稱 [posName]` | 輸入 POS 顯示名稱，最多 50 個字元。使用 `[CLEAR]` 清除。 |
| `POS 顯示名稱（備用） [posAlternateName]`, `公開顯示名稱 [publicName]`, `公開顯示名稱（備用） [publicAlternateName]`, `POS 列印名稱 [printedName]` | 在相應欄輸入 POS 第二名稱、公開顯示名稱、第二公開名稱或 POS 列印名稱。各欄最多 100 個字元，或輸入 `[CLEAR]`。 |
| `員工備註 [description]` | 輸入最多 4,000 個字元的員工備註，或使用 `[CLEAR]`。 |
| `收據／發票商品 [showOnReceipt]`, `收據／發票價格 [showPriceOnReceipt]` | 分別用 `TRUE` 或 `FALSE` 設定收據是否顯示項目及價格。 |
| `堂食訂單 [dineIn]`, `外帶訂單 [takeaway]`, `外送訂單 [delivery]` | 在品牌中支援的訂單類型輸入 `TRUE`，要關閉的類型輸入 `FALSE`。 |
| `廚房清單 [kitchenChecklist]`, `必須組合 [comboRequired]` | 用 `TRUE` 或 `FALSE` 設定廚房清單及套餐要求。套用後在受影響的 POS 流程核對。 |
| `份量 [servingSize]`, `製作秒數 [productionSeconds]` | 份量可用非負數，最多兩位小數。製作秒數使用非負整數。兩欄均可用 `[CLEAR]` 清除。 |
| `手動價格 [manualPrice]`, `手動名稱 [manualName]` | 用 `TRUE` 或 `FALSE` 設定手動輸入價格或名稱。套用後確認 POS 提示。 |
| `不可折扣 [nonDiscountable]`, `不收服務費 [nonServiceCharge]`, `不計稅 [nonTaxable]` | 輸入 `TRUE` 啟用該欄所指的豁免。更改收費或稅項前先取得同意。 |
| `可用積分付款 [allowPointsPayment]`, `不計積分 [noPointEarning]` | 各積分規則均用 `TRUE` 或 `FALSE`。更改積分使用或賺取方式時，請同時核對兩欄。 |
| `系統備註 [systemRemark]` | 輸入最多 200 個字元，或使用 `[CLEAR]`。 |

## Shop item settings

每列只更改一間門市的一個項目。需要在多間門市設定相同值時，逐列修改指定門市，並在 HQ 檢查每間門市。

| 活頁簿欄位 | 影響範圍及輸入方式 |
| --- | --- |
| `原價 [price]` | 輸入門市的原價，最多兩位小數。如果該項目在此門市沒有原價，請在同一列輸入原價及需要它的其他設定。 |
| `套餐價格 [setItemPrice]` | 輸入項目在此門市作為套餐成員時的預設價格。使用非負數，最多兩位小數。輸入 `[CLEAR]` 移除預設價後，沒有群組自訂價時會使用原價。 |
| `外帶附加費 [takeawaySurcharge]` | 輸入非負金額，最多兩位小數。設定 `0` 可取消附加費。 |
| `Foodpanda 外送價 [foodpandaDeliveryPrice]`, `Foodpanda 自取價 [foodpandaPickupPrice]`, `Keeta 外送價 [keetaDeliveryPrice]`, `Keeta 自取價 [keetaPickupPrice]` | 設定或清除指定渠道及訂單類型的自訂價格。使用非負金額，最多兩位小數，或輸入 `[CLEAR]`。如果 HQ 阻止更改，請檢查同一門市其他未啟用的渠道價格。 |
| `在門市啟用 [enabled]`, `售罄 [outOfStock]` | 使用 `在門市啟用 [enabled]` 控制這間門市是否發布該項目，使用 `售罄 [outOfStock]` 設定售罄狀態。兩欄均用 `TRUE` 或 `FALSE`。 |
| `限量 [limited]` | 輸入 `TRUE` 啟用限量供應。關閉後，兩個數量欄可能重設為零。請在預覽核對額外變更。 |
| `原始數量 [quantity]`, `剩餘數量 [soldCount]` | 輸入初始數量或目前剩餘數量。使用非負數，最多三位小數。保持限量供應啟用，或在同一門市資料列開啟。 |
| `群組打印 [groupPrintByPrinter]` | 在支援的項目用 `TRUE` 或 `FALSE` 設定該門市的分組出單。 |
| `印表機 1 [printer1]`, `印表機 2 [printer2]`, `印表機 3 [printer3]`, `印表機 4 [printer4]`, `印表機 5 [printer5]` | 從 `Reference values` 複製這間門市的印表機值。使用 `[CLEAR]` 移除該欄所指的指派。套用後在 POS 測試受影響項目。 |
| `KDS 1 [kds1]`, `KDS 2 [kds2]`, `KDS 3 [kds3]`, `KDS 4 [kds4]`, `KDS 5 [kds5]` | 複製同一間門市的 KDS 值。使用 `[CLEAR]` 移除該欄的指派。口味項目無法用這些活頁簿欄位設定出單。 |

## Modifier Group prices 與 Meal Set prices

每列代表一個群組、一個現有群組成員及一間門市。價格欄為 `原價 [groupPrice]`。

| 活頁簿欄位 | 影響範圍及輸入方式 |
| --- | --- |
| 設定自訂價格 | 輸入大於或等於零的金額，最多兩位小數，例如 `4.50`。`0` 代表明確設定零元價格。 |
| 移除自訂價格 | 在群組價格欄輸入 `[CLEAR]`。X1 會先使用該項目在這間門市的套餐價，再使用原價。 |
| 保留價格 | 保留匯出值或留空。匯出的群組價格若為空白，代表沿用項目價格。 |
| 選擇其他群組或門市 | 找到該群組、成員及門市對應的現有資料列。如果活頁簿中沒有這列，請選取該成員項目和目標門市再匯出。 |

如遇到上傳或檢查問題，請參閱[排解批次編輯活頁簿問題](./batch-edit-workbook-troubleshooting.md)。
