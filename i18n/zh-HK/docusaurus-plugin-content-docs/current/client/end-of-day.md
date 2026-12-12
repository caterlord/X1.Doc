---
sidebar_position: 7
title: 日結
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[僅限經理]
日結無法撤銷。更換收銀員時，請按[交班清單](../client/daily-operations.md)交接。只要有一筆付款結果不明，請暫停日結。
:::

## 日結前核對

1. 開啟 `訂單總覽` → `未結賬`，與收銀員逐單核對。先處理未結訂單和[結果不明的付款](./payment-errors-and-retry.md)。
2. 核對[現金存入和支出](../functions/pay-in-pay-out.md)。以備用金加上現金銷售及其他存入款項，減去現金退款及支出，與錢箱實際金額比較。有差額時先查明原因。
3. 將電子付款與付款服務商同一時段的總額比較。如有差額，記錄差額並逐筆核對。
4. 檢查[印表機](../functions/manage-printers.md)及 `設定` → `報表` → `日報表列印部分`。需要時使用 `顯示進階部分`。

<PosScreen file="client/cl-49-settings-report-day-end-sections.png" width={1240} height={565} caption="日結前先確認報表包含所需的區段。" />

## 結算正確的營業日

開啟 `更多工具` → `日結`。

<PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="按需要選擇工具。可用的功能視收銀機設定而定。" />

- `當前日結` 會結算畫面顯示的待結營業時段。請按[店舖營業時間](../hq/store-settings/workday-schedule.md)核對開始和結束時間。凌晨打烊時，可能仍屬前一個營業日。
- `選定日期日結` 會結算所選營業日。只在確認哪一天尚未日結後才選用，營業額會記入該日。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核對左方待結時段，再決定是否需要使用右方的日期選擇器。" />

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="這是最後取消機會。核對營業時段後才確認。" />

閱讀警告。確認時段正確且已完成所有檢查，才確認一次。等候畫面顯示 `日結完成`。日結成功後，POS 會自動登出。

## 核對日結結果

重新登入，開啟 `報表` → `銷售報表`，查看同一營業時段。核對日期和總額，將報表與現金盤點記錄和付款終端總額一同保存。

- **未結訂單阻止日結。** 在[訂單總覽](./orders-overview.md)找到訂單，先向收銀員查證。切勿為了消除警告而作廢真實交易。
- **沒有待結營業日或該日已日結。** 核對原有報表和營業時間。系統會阻止重複日結，切勿改選其他日期來略過提示。
- **沒有出紙。** 檢查[列印佇列](../functions/manage-printers.md)。如要列印銷售報表，在[報表](./reports.md)使用 `列印`。切勿為了列印而重做日結。如有缺少的報表區段，在下次日結前調整設定。
- **日期或金額有誤，或無法確認日結結果。** 停止操作，向管理員提供店舖、收銀機、營業時段、完整提示、預期及實際金額。

日結後，系統可能按 `設定` → `操作` → `結算` 的設定清除較舊的本機記錄。[清理範圍](../reference/data-retention-and-storage.md)不包括未結的營業日和訂單。
