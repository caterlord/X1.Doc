---
title: 設定 X1 Products
---

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
負責設定 X1 產品設備的經理或授權員工。
:::

## 開始前

- 您已登入，且具備裝置設定權限
- `收銀機代碼` 已設定

## 步驟

1. 開啟 `裝置`。
2. 開啟 `X1 Products` 分頁。
3. 如果需要，點選 `Info` 查看狀態詳細資料。
4. 點選目標產品設備上的編輯圖示。
5. 儲存設定並確認連線狀態。

## 你應該看到什麼

- X1 產品清單與狀態指示器
- 每一列都有 `Info` 與編輯動作

> 截圖待補：`client/cl-36-devices-x1-products-tab-list.png`

## 產品相關對話框

<Tabs>
  <TabItem value="customer-display" label="顧客顯示">

在員工 POS 的裝置頁面開啟`顧客顯示`。將兩台裝置註冊到同一間門店，並連接到同一區域網路。

在員工 POS 上開啟`啟用顧客顯示主機`。

如果顧客顯示上有`附近的 POS 終端`，請依下列步驟操作。

1. 查看`顧客顯示上的名稱`。
2. 在顧客顯示上點按該名稱旁的`配對`。
3. 在員工 POS 上核對要求配對的裝置名稱，點按`允許`。
4. 在兩分鐘內，將 POS 上顯示的 8 碼配對碼輸入顧客顯示。
5. 點按`確認`。

在 POS 的測試訂單中加入一個商品，確認顧客顯示上出現該商品。透過附近終端完成配對後，即使任一裝置在同一網路上取得新的網路位址，顧客顯示也能重新連接原來的 POS。

如果要求過期，請再次點按`配對`。如果找不到 POS，或應用程式沒有顯示附近的終端，可點按`掃描 QR`（如果可用），也可將 POS 上的連結貼到`配對連結`，再點按`使用連結`。

![點按附近終端清單中對應收銀機旁的配對按鈕（英文介面）。](/img/manual/en/client/customer-display-nearby-pos.png)

> 截圖待補：`functions/fn-x1-customer-display-host-dialog.png`
  </TabItem>
  <TabItem value="pickup-display" label="取餐顯示器">
會開啟取餐顯示器設定對話框，內容包含 `Enable pickup display`、`Controller mode` 與配對選項（`Use link`、`Pair`、`Scan QR`、`Retry`、`Re-pair`）。

> 截圖待補：`functions/fn-x1-pickup-display-dialog.png`
  </TabItem>
  <TabItem value="express-checkout" label="快速結帳自助機">
會開啟自助機配對對話框（`Express Checkout Kiosks`），用來配對或移除自助機，並檢查已連線／未連線狀態。

> 截圖待補：`functions/fn-x1-express-checkout-kiosk-dialog.png`
  </TabItem>
</Tabs>

## 如發生問題

:::warning[產品設備顯示已中斷連線]
開啟 `Info`，確認主機／控制器配對值，然後重試連線。
:::

## 何時要找經理／管理員

- 配對資料未知或無效
- 重新配對或重試後，產品設備仍然離線
