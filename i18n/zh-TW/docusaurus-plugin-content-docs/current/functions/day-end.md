---
sidebar_position: 6
title: 日結
---

import PosScreen from '@site/src/components/PosScreen';

:::danger[僅限經理]
日結無法撤銷。更換收銀員時，請按[交班清單](../client/daily-operations.md)交接。只要有一筆付款結果不明，請暫停日結。
:::

1. 完成[日結前檢查](../client/end-of-day.md)，核對未結訂單、現金、電子付款和報表設定。
2. 開啟 `更多工具` → `日結`。選擇操作前先核對營業時段。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核對左方待結時段，再決定是否需要使用右方的日期選擇器。" />

- `當前日結` 會結算畫面顯示的待結營業時段。請按[店舖營業時間](../hq/store-settings/workday-schedule.md)核對開始和結束時間。凌晨打烊時，可能仍屬前一個營業日。
- `選定日期日結` 會結算所選營業日。只在確認哪一天尚未日結後才選用，營業額會記入該日。

<PosScreen file="client/cl-25-day-end-warning.png" width={920} height={400} caption="這是最後取消機會。核對營業時段後才確認。" />

閱讀警告。確認時段正確且已完成所有檢查，才確認一次。等候畫面顯示 `日結完成`。日結成功後，POS 會自動登出。

核對該營業時段的報表。如已日結、列印失敗或金額不符，請先[核對結果](../client/end-of-day.md)。切勿為了補印而結算其他日期。
