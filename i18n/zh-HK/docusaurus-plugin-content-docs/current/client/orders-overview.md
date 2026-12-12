---
title: 訂單總覽
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
需要快速查找現有交易的收銀員和經理。
:::

## 開始前

- 您已登入
- 您可從左側選單進入 `訂單總覽`

## 此畫面用途

使用 `訂單總覽` 找到開啟中、已完成、訂金或已搜尋的交易，然後開啟目標訂單執行後續操作。

## 主要畫面

<Tabs>
  <TabItem value="open" label="未結賬">
顯示尚未完成的進行中交易。

<PosScreen file="client/cl-26-orders-overview-tabs-list.png" width={1150} height={540} caption="開啟訂單前，先核對餐檯、交易編號和總額。" />

  </TabItem>
  <TabItem value="closed" label="已結賬">
顯示已完成交易，用於退回 / 重印 / 重開流程。

<PosScreen file="functions/fn-reprint-receipt-select-completed-transaction.png" width={1190} height={370} caption="選擇訂單前，先核對交易編號和結帳時間。" />

  </TabItem>
  <TabItem value="deposit" label="預付">
顯示與訂金相關的交易。

<PosScreen file="client/cl-59-orders-deposit.png" width={1190} height={370} caption="核對已付訂金 20 和訂單總額 42。" />

  </TabItem>
  <TabItem value="search" label="搜尋">
可在搜尋視窗中按支援欄位搜尋。

<PosScreen file="client/cl-27-orders-overview-search-dialog.png" width={760} height={860} caption="先選日期範圍，再按時間或交易狀態縮小搜尋範圍。" />

  </TabItem>
</Tabs>

## 步驟

1. 在左側選單按 `訂單總覽`。
2. 選擇正確的分頁（`未結賬`、`已結賬`、`預付` 或 `搜尋`）。
3. 如有需要，使用搜尋 / 篩選 / 排序。
4. 按目標交易。
5. 繼續所需操作（查看、退回、重開、重印等）。

## 您會看到

- 清單會按所選分頁 / 篩選條件更新
- 按下某一項後，會開啟訂單詳細內容，方便進行下一步

## 如果出現問題

:::warning[找不到交易]
先切換分頁（`未結賬` / `已結賬`），再用搜尋篩選重試。
:::

## 何時需要找經理／管理員

- 經過分頁 / 搜尋檢查後，交易仍然不見
- 已完成訂單操作受政策限制
