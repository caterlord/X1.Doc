---
title: 在 X1 Floor 安排訂位入座
---

:::info[適用對象]
負責帶位的前場員工及核對帳單的收銀員。請按分店已啟用的功能操作。
:::

## 開始前

- 在 [HQ 訂位管理](../hq/store-settings/reservations.md) 或 X1 Floor 處理訂位。在 POS 處理堂食訂單和收款。
- 用已獲授權的電子郵件地址登入 X1 Floor。核對分店、營業日期、姓名、時間及人數。
- 向值班經理確認是否已開啟 `連接 X1 POS`。如果已關閉，請直接在 POS 處理帳單。
- 如已有帳單，請先與收銀員核對，避免重複開單。

## 安排訂位客人入座

1. 在 `The Book` 開啟訂位。如申請仍待處理，先確認有足夠座位才按 `Confirm`。
2. 客人到店後按 `Seat`。如已標記 `Arrived`，請按 `Seat party`。
3. 選擇座位足夠的空桌。
4. 在 `Confirm seating` 核對客人及桌號，然後按一次 `Seat party`。
5. 確認餐桌已顯示該組客人。如客人在等候名單，請在 `Waitlist` 選擇客人及餐桌，再按 `Confirm seating`。

![標示可供兩位客人入座的餐桌](/img/manual/en/client/booking-select.png)

*平面圖上方會顯示客人姓名和人數。請選擇座位足夠的亮框餐桌。*

![確認兩位客人入座 T4](/img/manual/en/client/booking-seat.png)

*按 `Seat party` 前，核對客人姓名、人數和桌號。*

## 完成後應看到什麼

| 情況 | 處理方法 |
|---|---|
| 未連接 POS 或使用併桌 | 確認 Floor 已顯示入座。在 POS 的 `堂食訂單` 核對餐桌，有需要才在 POS 開單。 |
| `Waiting for POS…` | 保留原來的要求。開單或轉桌前，請收銀員核對餐桌。 |
| `POS linked` | 在 POS 核對桌號及客人的帳單，繼續使用同一張帳單點餐。 |

入座及開單會分別顯示結果。訂位如未連結帳單，請先向收銀員確認沒有已開的帳單或較早的開單要求。只有畫面提供 `Request POS bill` 時才使用此選項。

## 如果出現問題

1. 出現 `POS not synced` 時，請保留客人的入座紀錄。與收銀員核對收銀機、連線、分店及桌號。
2. 如看到 `Check POS status`，請按此按鈕查詢原來的要求。
3. 如確認沒有帳單，且看到 `Check & retry`，請在**同一項要求**重試。看到 `POS linked` 後再繼續。
4. 如已有帳單，請停止操作。先請經理核對，避免再開一張帳單。

![收銀機離線時的入座紀錄](/img/manual/en/client/booking-pos-offline.png)

*收銀員檢查收銀機期間，餐桌仍顯示已入座。*

![POS 確認連結後的訂位](/img/manual/en/client/booking-pos-recovered.png)

*POS 確認後，請再次核對桌號。*

## 為已入座客人轉桌

1. 如分店允許轉桌，按 `Move table` 並選擇空桌。
2. 核對新舊桌號，按 `Confirm table move`。
3. 等候確認。如已連結帳單，請在 POS 核對帳單是否已移至新桌。未收到確認前，請經理檢查兩桌，避免重複轉單。

![確認從 T4 換到 T6](/img/manual/en/client/booking-move.png)

*按 `Confirm table move` 前，核對原桌號和新桌號。*

## 什麼時候應找經理

- 如看到 `POS needs review` 或 `Earlier POS request needs attention`，請經理核對實際帳單及訂位。請勿再發送要求。
- **只限經理。** 核對帳單及訂位後才按 `Mark reviewed`。此操作會記錄覆核結果，並保留目前的帳單及餐桌安排。如看到 `Dismiss request`，必須先確認該要求沒有開單、同事也已停止重試，才可略過。
- 如找不到分店、無法登入或座位數不符，請找經理協助。

## 相關指南

- [訂位規則及 X1 Floor 權限](../hq/store-settings/reservations.md)
- [在 POS 轉桌](../functions/change-table.md)
- [POS 概覽](./overview.md)
