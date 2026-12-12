---
title: 報表
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
經理與店主，用來檢視店舖績效與稽核紀錄。
:::

## 開始前

- 您已登入且具備報表存取權限
- 如果需要紙本，印表機已就緒

## 此畫面用途

使用 `Reports` 選擇報表類型、設定日期或條件、查看結果，並在需要時列印。

## 儀表板報表

v1.8.0 儀表板將摘要卡、圖表和詳細資料表放在一起，讓您不用只查看長篇列印清單，也能檢視報表。

`Sales Dashboard` 可顯示以下摘要卡：`GROSS SALES`、`NET SALES`、`TOTAL DISCOUNT`、`SERVICE CHARGE`、`DINE-IN SALES`、`TAKEAWAY SALES`、`TRANSACTIONS`、`AVG TICKET SIZE` 和 `CASHIERS ACTIVE`。

圖表包括 `Hourly Sales Trend`、`Payment Mix`、`Sales by Category` 和 `Sales by Department`。將指標移到長條或圓環區段上，可查看標籤和數值；在觸控裝置上，使用裝置支援的圖表操作查看資料點或區段。

儀表板下方的 `DETAILS` 表格提供逐列數值，可能包括 `Period`、`Tx Count`、`Sales`、`Category`、`Department`、`Cashier`、`Discount`、`Amount`、`Hour` 或 `Sales Amount`。

<PosScreen file="client/cl-55-reports-sales-dashboard-charts.png" width={1200} height={1450} caption="對照圖表上方的總額，查看每小時銷售額和付款方式分佈。" />

## 步驟

1. 點選 `Reports`。
2. 從報表清單選擇報表類型。
3. 選擇日期與需要的選項（例如如果有提示就輸入抽屜代碼）。
4. 等待報表載入。
5. 如顯示儀表板，查看摘要卡、圖表和 `DETAILS` 表格；將指標移到相關長條或區段上查看數值。
6. 如果需要紙本，點選 `Print`。

## 查看全單取消紀錄

1. 點選 `報表`。
2. 選擇 `14. 全單取消報表`。
3. 選擇所需日期或報表條件。
4. 查看 `取消時間`、`交易`、`餐檯`、`操作人員`、`員工編號`、`取消原因`、`品項明細` 與 `原品項總額`。
5. 如需紙本稽核紀錄，點選 `列印`。

當您需要確認整張訂單由誰取消、取消原因，以及涉及哪些品項和原始金額時，請使用此報表。

<PosScreen file="client/cl-32-reports-selector-and-print.png" width={1200} height={465} caption="列印第 14 號報表前，核對日期、操作員和取消原因。" />

## 你應該看到什麼

- 報表選擇器、日期控制項與 `Print` 按鈕
- 報表內容區會依照所選報表更新
- 如所選報表提供儀表板，會顯示摘要卡、圖表和 `DETAILS` 表格
- `全單取消報表` 會顯示每張全單取消訂單的操作人員、原因、原品項總額與品項明細

## 如發生問題

:::warning[報表是空白或載入很慢]
先確認日期／範圍，再重試一次。
:::

## 何時要找經理／管理員

- 需要的報表類型缺少
- 列印出的報表與畫面結果不一致
