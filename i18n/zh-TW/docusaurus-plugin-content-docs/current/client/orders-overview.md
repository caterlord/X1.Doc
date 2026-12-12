---
title: 訂單總覽
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
收銀員與經理，用來快速找出既有交易。
:::

## 開始前

- 您已登入
- 您可以從左側選單開啟 `訂單總覽`

## 此畫面用途

使用 `訂單總覽` 找出未結、已完成、訂金或搜尋到的交易，然後開啟目標訂單進行後續操作。

## 主要畫面

<Tabs>
  <TabItem value="open" label="未結賬">
顯示尚未完成的進行中交易。

<PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="開啟訂單前，先核對餐檯、交易編號和總額。" />

  </TabItem>
  <TabItem value="closed" label="已結賬">
顯示已完成的交易，可用於退回、重印或重開流程。

<PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="選擇訂單前，先核對交易編號和結帳時間。" />

  </TabItem>
  <TabItem value="deposit" label="預付">
顯示與訂金相關的交易。

<PosScreen file="client/cl-59-orders-deposit.png" width={1190} height={370} caption="核對已付訂金 20 和訂單總額 42。" />

  </TabItem>
  <TabItem value="search" label="搜尋">
可從搜尋對話框使用支援的欄位查詢。

<PosScreen file="client/cl-27-orders-overview-search-dialog.png" width={760} height={860} caption="先選日期範圍，再按時間或交易狀態縮小搜尋範圍。" />

  </TabItem>
</Tabs>

## 步驟

1. 從左側選單點選 `訂單總覽`。
2. 選擇正確的分頁（`未結賬`、`已結賬`、`預付` 或 `搜尋`）。
3. 視需要使用搜尋、篩選或排序。
4. 點選目標交易。
5. 接著執行需要的動作，例如檢視、退回、重開或重印。

## 你應該看到什麼

- 清單會依選取的分頁／篩選條件更新
- 點選某筆資料後，會開啟訂單詳細內容供下一步操作

## 如發生問題

:::warning[找不到交易]
先切換分頁（`未結賬` 與 `已結賬`），再搭配搜尋條件重試。
:::

## 何時要找經理／管理員

- 經過分頁與搜尋檢查後，交易看起來仍然缺失
- 已完成訂單的動作受到政策限制
