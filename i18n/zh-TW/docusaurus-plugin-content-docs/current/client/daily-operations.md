---
sidebar_position: 2
title: 日常作業 SOP
---

import PosScreen from '@site/src/components/PosScreen';

適用於收銀員和當班經理。請在[已啟用](../getting-started/first-time-initialization.md)的收銀機使用此清單。新員工可先看[第一筆交易範例](../getting-started/quick-start-15-mins.md)。

## 開店檢查

1. 核對店名和營業日期。如有錯誤，先停止操作，請經理檢查[營業時段](../hq/store-settings/workday-schedule.md)和收銀機所屬門店。
2. [按需要打卡，再用自己的 PIN 登入](./start-shift.md)。
3. 查看[裝置警示](./devices.md)。試印後確認是哪台印表機出紙，並檢查準備使用的付款終端。
4. 開啟 `點餐`。核對餐檯或訂單類型，再找一件熟悉的商品確認價格。缺少商品時先向經理反映。

**開始接單前**，確認員工能找到正確菜單並使用所需設備。無需建立真實交易來測試收銀機。

<PosScreen file="client/cl-52-devices-alert-badges.png" width={1160} height={940} caption="紅色標記表示有設備需要處理。營業前先開啟有標記的分頁。" />

## 營業期間

- [接受訂單](./sales-flow.md)，送單前向顧客覆述特別要求。
- 按編號[跟進取餐訂單](./online-orders.md)，或核對客人和時間後[在 X1 Floor 安排訂位入座](./reservations.md)。
- 商品用完時[更新供應狀態](./inventory.md)。先確認是全部售罄還是只剩少量。
- [收取款項](./checkout-and-payments.md)。如結果不明，指定一人[核對付款](./payment-errors-and-retry.md)，並通知其他收銀員暫停處理該訂單。

## 交班時保留營業日

1. 暫停在本機建立新交易，等待處理中的付款結束。
2. 與接班同事開啟 `訂單總覽` → `未結賬`。逐一核對未完成訂單的餐檯或取餐資料，確認由誰跟進。

   <PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="交接未結訂單前，核對餐檯、交易編號和總額。" />

3. 交代待授權事項、印表機問題和仍在核對的付款。記下下一步和負責人。
4. 確認本機沒有處理中的結帳後[登出](../getting-started/access-and-navigation.md)。接班同事須用自己的 PIN 登入。

**交班範例** — A02，交易 1042，18:10，金額 42。付款終端已批准，POS 結果未明。由 Sam 跟進，請勿再次收款。

## 結束營業日

**僅限經理。** 核對同一營業日的付款、[錢箱收支](../functions/pay-in-pay-out.md)和[報表](./reports.md)。查清差額後才[執行日結](./end-of-day.md)。若下一班繼續營業，完成交班即可。

[按問題查找解決方法](../reference/troubleshooting.md) · [POS 畫面指南](./overview.md)
