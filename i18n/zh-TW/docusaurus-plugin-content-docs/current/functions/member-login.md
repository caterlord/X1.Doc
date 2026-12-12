---
sidebar_position: 8
title: 會員登入
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
需要把客戶會員資料綁定到目前訂單的收銀員。
:::

## 開始前

- 確認您目前有一筆進行中的訂單，且在 `點餐`
- 確認客戶的會員 ID／QR code／條碼已準備好
- 確認會員平台可用（取決於店舖設定）

## 步驟

1. 在 `點餐` 開啟目標訂單。
2. 點選功能選單（三點）。
3. 在 `選擇功能` 中點選 `會員登入`。

   <PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="找不到所需功能時，點按右下角的箭頭查看下一頁。" />

4. 如果 `會員登入` 在其他頁面，請點選 `上一頁` 或 `下一頁`。
5. 如果出現 `選擇會員平台`，請為該客戶選擇正確的平台。

   <PosScreen file="functions/fn-member-login-select-provider.png" width={780} height={520} caption="如有多個會員平台，請選擇顧客所用的平台。" />

6. 掃描會員 QR code／條碼，或在輸入對話框中輸入會員 ID。
7. 如果是手動輸入，請點選 `確認`。
8. 檢查畫面上的 `會員詳情`。
9. 點選 `確定` 回到訂單。

## 你應該看到什麼

- 會員資訊會綁定到訂單上
- 依店舖設定，訂單畫面上可能會顯示會員標籤

<PosScreen file="functions/fn-member-login-member-details.png" width={700} height={320} caption="返回訂單前，核對會員編號和姓名。" />

## 如發生問題

- 如果 `會員登入` 不見了，可能是該店舖尚未啟用會員整合
- 如果出現 `Member details unavailable`，請確認客戶 ID 後重試一次
- 如果出現 `Invalid input`，請依需要格式重新輸入會員 ID

## 何時要找經理／管理員

- 客戶表示會員有效，但查詢一直失敗
- `選擇會員平台` 缺少需要的平台
- 您需要從訂單中移除或替換已綁定會員
