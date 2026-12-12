---
sidebar_position: 2
title: 開班
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
收銀員及班次經理，在開始第一筆訂單前準備收銀機。
:::

## 開始前

- 收銀機已開機並連線
- 您知道自己的登入 PIN
- 至少有一台印表機可用

## 步驟

1. 如店舖使用考勤功能，在登入畫面開啟考勤，點選 `上班打卡`。如有提示，請主管授權，再輸入自己的員工代碼，核對姓名和時間。未使用考勤的店舖可跳過此步驟。
2. 輸入自己的 PIN，點選 `登入`，確認店舖正確。
3. 開啟 `裝置` → `印表機`，選擇收據印表機，點選 `測試列印`。
4. 到正確的櫃檯查看是否出紙，確認文字清晰。如已傳送但沒有出紙，請[檢查列印佇列和連線](../functions/manage-printers.md)。
5. 開啟 `點餐`，核對訂單類型和菜單，再[接第一張訂單](./sales-flow.md)。

## 你應該看到什麼

- `裝置` 頁面會開啟，且印表機狀態正常
- 會顯示 `Test print sent ... successfully` 訊息
- `點餐` 畫面會正常載入桌台／訂單畫面

<PosScreen file="functions/fn-printer-status-badges.png" width={1040} height={425} caption="按名稱找到收據印表機，查看狀態並使用同一行的按鈕。" />

![Printer Info status dialog](/img/manual/en/client/cl-02-devices-printer-info-status.png)
![Test Print result](/img/manual/en/client/cl-03-devices-test-print-result.png)

## 如發生問題

:::warning[`需要收銀機代碼`]
前往 `設定` -> `一般`，填入 `收銀機代碼`，然後點選 `儲存`。
:::

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="如果印表機清單提示需要收銀機代碼，先檢查本機設定。" />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="輸入分配給本機的收銀機代碼，再儲存設定。" />

:::note[印表機尚未就緒]
先檢查紙張、上蓋與網路，然後再執行一次 `測試列印`。
:::

## 何時要找經理／管理員

- 您無法編輯設定，例如 `收銀機代碼` 或系統欄位
- 印表機在基本檢查後仍然失敗
- 登入或訂閱警告阻止您開班
