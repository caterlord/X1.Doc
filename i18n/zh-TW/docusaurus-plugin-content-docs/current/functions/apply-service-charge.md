---
sidebar_position: 8
title: 套用服務費
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[適用對象]
需要在結帳前新增或移除服務費的收銀員。
:::

## 開始前

- 您已登入，且目前在 `Ordering`
- 您已開啟正確的訂單
- 已確認店舖的服務費規則

## 步驟

<PosScreen file="client/cl-58-adjustments-menu.png" width={1000} height={590} caption="開啟三點選單。第三和第四個按鈕可套用或取消服務費。" />

<Tabs>
  <TabItem value="apply-service-charge" label="套用服務費">
1. 在 `Ordering` 開啟目標訂單。
2. 點選功能按鈕。
3. 在 `選擇功能` 中點選 `套用服務費`。
4. 如果 `套用服務費` 在其他頁面，請點選 `上一頁` 或 `下一頁`。
5. 選擇服務費選項。
6. 確認服務費。

<PosScreen file="client/cl-10-apply-service-charge-dialog.png" width={690} height={535} caption="選擇服務費前先核對比率。可用的比率由店舖設定。" />

  </TabItem>
  <TabItem value="cancel-service-charge" label="取消服務費">
1. 在 `Ordering` 開啟目標訂單。
2. 點選功能按鈕。
3. 在 `選擇功能` 中點選 `取消服務費`。
4. 如果 `取消服務費` 在其他頁面，請點選 `上一頁` 或 `下一頁`。
5. 核對服務費已移除，總額已更新。
  </TabItem>
</Tabs>

## 你應該看到什麼

- 套用服務費後，訂單會出現服務費行，總額也會變高
- 取消服務費後，服務費行會移除，總額會恢復

## 如發生問題

- 如果 `套用服務費` 或 `取消服務費` 不見了，請檢查該帳號的角色權限
- 如果服務費清單是空的，請檢查店舖設定並重新開啟訂單
- 如果確認後總額沒有更新，請關閉訂單再重新開啟檢查一次

## 何時要找經理／管理員

- 出現 `Manager only` 的授權提示，且您無法繼續
- 服務費選項與店舖政策不符
- 已套用服務費，但結帳驗證仍阻擋付款
