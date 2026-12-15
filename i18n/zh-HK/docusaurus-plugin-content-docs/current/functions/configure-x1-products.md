---
title: 設定 X1 產品
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
設定 X1 產品裝置的經理或授權員工。
:::

## 開始前

- 您已登入並具備裝置設定權限
- 已設定 `POS Code`

## 步驟

1. 開啟`裝置`。
2. 選擇`X1 產品`。
3. 點按產品旁的`設定`或`管理`。
4. 儲存設定。

## 您會看到

每種產品都會顯示連線摘要。已配對的裝置列在對應產品下方，名稱旁會顯示連線狀態。

<PosScreen file="client/cl-36-devices-x1-products-tab-list.png" width={1056} height={740} caption="配對新裝置前，先核對已連線的顯示器和自助機。" />

## 產品專用視窗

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

<PosScreen file="functions/fn-x1-customer-display-host-dialog.png" width={1056} height={840} caption="核對顧客顯示器上的收銀機名稱。圖中已隱藏配對資料。" />

  </TabItem>
  <TabItem value="pickup-display" label="取餐顯示器">

在員工 POS 上開啟取餐顯示設定，檢查`啟用取餐顯示`和`控制模式`。將取餐顯示器和控制端註冊到同一間門店，並連接到同一區域網路。

1. 在取餐顯示器的`附近的控制端`清單中找到控制端。
2. 點按控制端名稱旁的`配對`。
3. 在控制端核對要求配對的裝置名稱，然後點按`允許`。
4. 在兩分鐘內，將控制端顯示的 8 碼配對碼輸入取餐顯示器。
5. 點按`確認`。

確認取餐顯示器上出現控制端的取餐佇列。如果找不到控制端，可點按`掃描 QR`（如果可用），也可將控制端的連結貼到`配對連結`，再點按`使用連結`。

<PosScreen file="functions/fn-x1-pickup-display-dialog.png" width={1056} height={840} caption="選擇由本機控制顯示器，或與其他控制器配對。" />

如這部收銀機負責控制顯示器，可在側欄開啟 `取餐` 管理佇列。如誤將取餐單標記為已取餐，請點選 `復原`。如提示已消失，請在 `歷史` 找出該單並點選 `還原`，確認該單重新出現在佇列。已結束的取餐單預設保留兩天。經理可在 `取餐控制台` → `設定` → `歷史` 選擇保留 1 至 10 天。

{/* Screenshot pending: fn-pickup-history-restore.png */}

  </TabItem>
  <TabItem value="express-checkout" label="Express Checkout Kiosk">
會開啟 kiosk 配對視窗（`Express Checkout Kiosks`），用於配對 / 移除 kiosk，並查看已連線 / 未連線狀態。

<PosScreen file="functions/fn-x1-express-checkout-kiosk-dialog.png" width={1056} height={840} caption="新增配對前，先查看右側的自助機清單。" />

  </TabItem>
</Tabs>

## 變更顯示裝置名稱或重新連線

1. 在顧客顯示或取餐顯示的配對或重新連線畫面中，點按`裝置名稱`旁的`編輯`。
2. 輸入員工容易辨識的名稱，例如「前台顯示」。
3. 點按`確認`。

確認新裝置名稱顯示在畫面底部的版本號碼旁。變更名稱後，原有配對仍可使用。

重新連線時，請查看連線狀態下方的終端機或控制端名稱。如果沒有名稱，顯示裝置會顯示網路位址和連接埠。確認兩台裝置連接到同一區域網路，再點按`重試`。需要再次配對或更換終端機時，點按`重新配對`。

![顧客顯示正在重新連線，畫面底部的版本號碼旁顯示本機名稱（英文介面）。](/img/manual/en/client/customer-display-reconnect.png)

### 變更員工 POS 的收銀機代碼

1. 在員工 POS 上開啟`設定`。
2. 選擇`一般`。
3. 輸入此收銀機專用的`收銀機代碼`。
4. 點按`儲存`。

在附近裝置清單中確認新代碼。新的日誌和部分交易記錄也會使用此代碼。

## 如果出現問題

:::warning[產品裝置顯示 disconnected]
請先開啟 `Info`，確認主機 / 控制器配對值，然後重試連線。
:::

## 何時需要找經理／管理員

- 配對資料未知或無效
- 重新配對 / 重試後，產品裝置仍然 disconnected
