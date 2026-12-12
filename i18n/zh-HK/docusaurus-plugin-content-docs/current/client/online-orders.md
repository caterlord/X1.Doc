---
title: 線上訂單
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
處理 marketplace / online channel 和取餐訂單狀態的員工。
:::

## 開始前

- 您已登入
- 門店已啟用線上渠道整合
- 您的 POS 使用者群組允許所需操作的 `網上訂單操作` 或 `ODO 取餐訂單`

## 此畫面用途

`線上訂單` 可幫助您監察線上訂單狀態，並處理取餐流程操作。

## 主要畫面

<Tabs>
  <TabItem value="server" label="伺服器">
顯示伺服器連線和訂單處理計數 / 狀態（`待處理`、`處理中`、`已完成`、`錯誤`、`資訊`）。

<PosScreen file="client/cl-28-online-orders-server-tab.png" width={1350} height={735} caption="查看最新收到的訂單狀態和時間。" />

  </TabItem>
  <TabItem value="pickup" label="取餐">
顯示取餐訂單和操作按鈕，例如 `檢視`、`拒絕`、`接受`、`備餐`、`取餐` 和 `建立`。

<PosScreen file="client/cl-29-online-orders-pickup-actions.png" width={1350} height={735} caption="核對訂單編號，再用同一列右側的按鈕處理訂單。" />

  </TabItem>
</Tabs>

## 步驟

1. 在左側選單按 `線上訂單`。
2. 選擇 `伺服器` 或 `取餐`。
3. 查看目前訂單狀態。
4. 開啟目標訂單並執行所需操作（`接受`、`備餐`、`取餐` 等）。
5. 確認操作後清單狀態有更新。

`接受`、`拒絕`、`備餐` 和 `取餐` 使用 `網上訂單操作` 權限。`建立` 使用 `ODO 取餐訂單` 權限。

## 您會看到

- 頁面上方有 `伺服器` 和 `取餐` 分頁
- 狀態和清單會依目前分頁而更新

## 如果出現問題

:::warning[狀態沒有更新]
請先重新整理一次，確認網絡正常，然後再重試操作。
:::

:::warning[`權限不足`]
請經理／管理員在 HQ `POS Users` 檢查您的 POS 使用者群組。除非門店政策允許，否則不要改用其他員工帳號處理線上訂單。
:::

## 何時需要找經理／管理員

- 重試後，訂單仍然卡在同一狀態
- 預期訂單缺少 channel / pickup 操作
- POS 對線上訂單操作顯示 `權限不足`
- 拒絕 / 取消處理需要門店政策決定
