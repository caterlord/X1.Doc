---
sidebar_position: 8
title: 會員登入
---

import PosScreen from '@site/src/components/PosScreen';

:::info[適用對象]
需要把顧客會員連結到目前訂單的收銀員。
:::

## 開始前

- 確認您已在 `點餐` 的有效訂單上。
- 確認顧客的會員編號 / QR 碼 / 條碼已準備好。
- 確認會員平台可用性（視門店設定而定）。

## 步驟

1. 在 `點餐` 開啟目標訂單。
2. 按功能選單（三點按鈕）。
3. 在 `選擇功能` 中按 `會員登入`。

   <PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="找不到所需功能時，點按右下角的箭頭查看下一頁。" />

4. 如果 `會員登入` 在其他頁，按 `上一頁` 或 `下一頁`。
5. 如果出現 `選擇會員平台`，請選擇顧客所屬的正確平台。

   <PosScreen file="functions/fn-member-login-select-provider.png" width={780} height={520} caption="如有多個會員平台，請選擇顧客所用的平台。" />

6. 掃描會員 QR 碼 / 條碼，或在輸入視窗輸入會員編號。
7. 如您是手動輸入編號，請按 `確認`。
8. 檢查畫面上顯示的 `會員詳情`。
9. 按 `確定` 返回訂單。

## 您會看到

- 會員資料會連結到訂單。
- 訂單畫面可能會顯示會員標籤 / 標記（視門店設定而定）。

<PosScreen file="functions/fn-member-login-member-details.png" width={700} height={320} caption="返回訂單前，核對會員編號和姓名。" />

## 如果出現問題

- 如果找不到 `會員登入`，會員整合可能未為您的門店啟用。
- 如果看到 `Member details unavailable`，請先確認顧客編號，再重試一次。
- 如果看到 `Invalid input`，請按要求格式重新輸入會員編號。

## 何時需要找經理／管理員

- 顧客表示會員有效，但查詢一直失敗。
- `選擇會員平台` 沒有需要的平台。
- 您需要移除或更換已連結到訂單的會員。
