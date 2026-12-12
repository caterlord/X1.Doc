---
sidebar_position: 1
title: 快速開始（15 分鐘）
---

import PosScreen from '@site/src/components/PosScreen';

適用於使用已啟用收銀機的收銀員。請備妥自己的 PIN，並確認需要授權時有經理在場。[首次設定](./first-time-initialization.md)需另預留時間。

**請在紙上或培訓環境練習。** 正式營業的收銀機只可輸入真實訂單。送單可能通知廚房備餐，收款可能會向顧客扣款。

## 1. 檢查收銀機

1. 核對登入畫面上的店名。如不正確，先停止操作。

   <PosScreen file="getting-started/gs-10-login-quick-language-switch.png" width={1050} height={745} caption="輸入 PIN 前，先核對右上方的店舖名稱。" />

2. 如需打卡，開啟考勤選單，點按 `上班打卡`。按提示取得授權後輸入員工代碼，核對姓名和時間。
3. 輸入自己的 PIN，點按 `登入`。
4. 開啟 `裝置` → `印表機`，在準備使用的印表機上執行 `測試列印`。

**準備就緒的標準**是指定印表機印出清晰的單據。沒有出紙時，[檢查列印佇列和連線](../functions/manage-printers.md)。無法登入時，[檢查登入方式](./access-and-navigation.md)。

## 2. 接受訂單

假設 A02 的顧客點了一杯單價 42 的飲品，要求去冰。

1. 開啟 `點餐`，選擇 `堂食` 和 A02。外賣訂單則選 `外賣`。若收銀機自動開單，加入商品前先核對訂單類型和編號。
2. 選擇飲品。如有冰量選項，選擇去冰，並完成其他必選項目。
3. 與顧客核對商品、數量、特別要求和總額。如價格有差異，先檢查商品和加配項目，再請經理協助。
4. 如需廚房立即備餐，點按 `傳送`。即時收款可開啟 `結帳`。稍後才收款時，請先[找回原訂單](../client/orders-overview.md)。

[查看點餐畫面](../client/sales-flow.md) · [更正餐檯](../functions/change-table.md)

<PosScreen file="client/cl-41-order-item-name-language-mapping.png" width={1120} height={655} caption="在 A02 餐檯結帳前，核對左側飲品及去冰備註。" />

## 3. 收取款項

1. 核對畫面上調整後的應付總額。此例的總額為 42。
2. 一人付款時使用 `金額`，選擇顧客指定的付款方式。如未顯示，點按 `更多`。
3. 輸入實收金額。此例若剛好收足，輸入 42。
4. 點按一次 `付款`。按照付款終端的提示操作，等待 POS 完成處理。
5. 確認訂單已完成且沒有未付餘額，再核對收據編號和金額。

**沒有收據？** 如交易已完成，可[重印收據](../functions/reprint-receipt.md)。若結果不明，請先[核對付款](../client/payment-errors-and-retry.md)，切勿再次收款。

<PosScreen file="getting-started/gs-13-first-payment.png" width={940} height={710} caption="A02 合計 42。在右方選擇付款方式，核對金額後再點選綠色按鈕。" />

## 4. 找回這筆交易

開啟 `訂單總覽` → `已結賬`，核對交易編號、時間和總額。找不到時，使用 `搜尋` 並檢查日期範圍。清單沒有顯示交易，並不足以判斷付款失敗。

<PosScreen file="getting-started/gs-14-first-sale-closed.png" width={1190} height={370} caption="在已結帳清單找到 A02 和交易 T1002。核對總額與實收的 42 是否相符。" />

接下來可查看[分單及訂金](../client/checkout-and-payments.md)，或使用[當班工作清單](../client/daily-operations.md)。
