---
sidebar_position: 7
title: 代收 / 代支
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
負責記錄營業期間錢櫃進出款的收銀員與班次經理。
`Manager only`：有些店舖會依角色與權限限制 `代收 / 代支`。
:::

## 開始前

- 確認您已登入
- 確認目前有啟用中的營業日
- 確認店舖已設定代收／代支原因

## 步驟

1. 點選 `更多工具`。

   <PosScreen file="client/cl-23-manager-tools-page.png" width={1120} height={650} caption="按需要選擇工具。可用的功能視收銀機設定而定。" />

2. 點選 `代收 / 代支`。

   <PosScreen file="functions/fn-pay-in-out-dialog.png" width={990} height={710} caption="記錄代收或代支前，先查看錢箱紀錄。" />

3. 點選 `代收` 或 `代支`。
4. 從 `請選擇代收原因` 或 `請選擇代支原因` 選擇原因。
5. 如果出現 `請輸入金額`，請輸入金額。

   <PosScreen file="functions/fn-pay-in-out-confirm-record.png" width={920} height={345} caption="確認前先核對是代收還是代支，以及金額是否正確。" />

6. 檢查 `確認儲存此記錄？`，然後點選 `確定`。

## 你應該看到什麼

- 新記錄會出現在 `代收 / 代支` 清單中，並更新 `Reason`、`Amount`、`User` 與 `Time`
- 如果店舖啟用了單據列印，代收／代支單會列印出來

## 如發生問題

- 如果出現 `目前沒有營業時段，請稍後再試。`，先停止並檢查營業日狀態
- 如果出現 `沒有可用的代收原因` 或 `沒有可用的代支原因`，表示原因設定不足
- 如果出現 `金額必須大於 0`，請輸入大於 0 的金額
- 如果出現 `無法儲存代收 / 代支記錄`，請先重試一次，確認網路後再交由經理／管理員處理

## 何時要找經理／管理員

- 因角色限制無法使用 `代收 / 代支`
- 原因清單缺少或不正確
- 儲存反覆失敗，或列印單與記錄金額不符
