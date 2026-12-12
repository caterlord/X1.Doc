---
sidebar_position: 3
title: 銷售流程
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
在付款前接單的收銀員。
:::

## 開始前

- 您已成功登入
- 您已位於 `點餐` 頁面
- 菜單資料已載入

## 步驟

<Tabs>
  <TabItem value="dine-in" label="堂食訂單">
1. 按 `堂食`。
2. 按目標桌台圖示。
3. 加入品項和需要的 modifiers。
4. 確認品項已出現在訂單清單。
5. 按 `傳送` 或按 `結帳`。
  </TabItem>
  <TabItem value="takeaway" label="外賣訂單">
1. 按 `外賣`。
2. 開啟目標外賣訂單。
3. 加入品項和需要的 modifiers。
4. 確認品項已出現在訂單清單。
5. 按 `傳送` 或按 `結帳`。
  </TabItem>
</Tabs>

:::note[外賣聯絡資料]
如果您需要在外賣列印單上顯示顧客姓名或電話，請在功能選單使用 `訂單聯絡資料`。詳見 [功能指南](../functions/order-contact)。
:::

## 您會看到

<PosScreen file="client/cl-41-order-item-name-language-mapping.png" width={1120} height={655} caption="核對商品按鈕和訂單清單上的名稱是否正確。" />

- 每次選擇品項後，數量和行總額都會更新
- `傳送` 和 `結帳` 操作可用
- 品項名稱會依照目前語言和 `設定` 內的品項名稱對應（`Main` / `Alt`）顯示
- 如果商品已連結改碼組別，且 HQ 中該商品的 `POS 自動顯示改碼組別` 已開啟，加入商品後會立即開啟改碼選擇
- 如果商品已連結套餐組別，會開啟套餐選擇，讓員工選擇需要的套餐項目
- 外賣訂單的已儲存聯絡資料會顯示在訂單標題下方

## 桌台畫面切換

當 `設定` 已啟用 `樓層平面圖模式` 時，堂食桌台畫面右下角會出現圓形切換按鈕：

- 方格圖示：切換到 `檯號列表`
- 地圖圖示：切換到 `樓層平面圖`

這樣可以讓員工不用離開點餐流程，也能快速切換版面。

<PosScreen file="client/cl-37-ordering-table-view-toggle-floorplan-tablelist.png" width={1080} height={580} caption="點按右下角的圓形地圖按鈕，切換餐檯檢視。" />

## 功能選單（需要時）

<PosScreen file="client/cl-42-select-function-dialog-pagination.png" width={1000} height={600} caption="找不到所需功能時，點按右下角的箭頭查看下一頁。" />

按三點功能按鈕開啟 `選擇功能`。

如果您設定了很多功能，`選擇功能` 可能會顯示 `上一頁` 和 `下一頁` 方塊，方便您翻頁。

按三點功能按鈕可使用：

- `套用折扣`
- `取消折扣`
- `套用服務費`
- `取消服務費`
- `轉枱`
- `訂單聯絡資料`
- `訂單備註`
- `轉為堂食` / `轉為外賣`
- `分拆 / 合併交易`
- `取消交易`
- `代收 / 代支`
- `會員登入`
- `八達通結算`（啟用 Octopus V3 且讀卡器可用時）

相關詳細指南：

- `套用折扣`：[功能指南](../functions/apply-discount)
- `套用服務費`：[功能指南](../functions/apply-service-charge)
- `轉枱`：[功能指南](../functions/change-table)
- `訂單聯絡資料`：[功能指南](../functions/order-contact)
- `轉為堂食` / `轉為外賣`：[功能指南](../functions/to-dine-in-to-takeaway)
- `分拆 / 合併交易`：[功能指南](../functions/split-merge-transaction)
- `會員登入`：[功能指南](../functions/member-login)
- `代收 / 代支`：[功能指南](../functions/pay-in-pay-out)
- `八達通結算`：[功能指南](../functions/octopus-settlement)

![套用 Discount dialog](/img/manual/en/client/cl-09-apply-discount-dialog.png)
![套用 Service Charge dialog](/img/manual/en/client/cl-10-apply-service-charge-dialog.png)
![訂單 action 按鈕: 傳送 / 連結 ODO / Checkout](/img/manual/en/client/cl-11-order-send-close-checkout.png)

## 加入訂單備註

1. 按三點功能按鈕。
2. 在 `選擇功能` 中按 `訂單備註`。
3. 如果 `訂單備註` 在其他頁，按 `上一頁` 或 `下一頁`。

   <PosScreen file="client/cl-42-select-function-second-page.png" width={999} height={600} caption="在下一頁選擇所需功能，或點按向左箭頭返回。" />

4. 輸入備註，然後確認。
5. 確認備註已顯示在訂單標題下方。
6. 如果您需要再次編輯，按備註旁邊的鉛筆圖示。

<PosScreen file="client/cl-43-order-remark-display-edit.png" width={440} height={590} caption="已儲存的備註顯示在總額上方，點按鉛筆即可修改。" />

## 如果出現問題

:::warning[無法分拆 / 合併或作廢]
先送出尚未處理的品項，再重試。
:::

:::note[選錯桌台]
結賬前可先在功能選單使用 `轉枱`。
:::

:::note[改碼或套餐提示沒有出現]
請選擇商品列，確認是否可以手動調整改碼。如果提示仍然不正確，請經理／管理員在 HQ 檢查該商品的 `管理關聯` 設定和 `POS 自動顯示改碼組別`。
:::

## 何時需要找經理／管理員

- 作廢 / 退回需要經理政策批准
- 折扣 / 服務費選項不見了，但應該可用
- 訂單行為與門店規則不一致
