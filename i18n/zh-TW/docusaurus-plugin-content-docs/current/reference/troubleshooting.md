---
sidebar_position: 2
title: 疑難排解
---

import PosScreen from '@site/src/components/PosScreen';

:::info[如何使用本頁]
先查看症狀索引，然後只展開下方對應的問題卡片。
:::

## 快速症狀索引

| 症狀 | 第一個動作 | 對應章節 |
| --- | --- | --- |
| 無法登入 | 先重試一次 PIN，並檢查網路 | [登入失敗](#login-fails) |
| 印表機／裝置未就緒 | 檢查狀態，並執行 `Test Print` | [印表機或裝置未就緒](#printer-or-device-not-ready) |
| `POS Code is required` | 在 `Settings` 填入 `POS Code` | [POS Code 需要](#pos-code-required) |
| 付款失敗或結果不明確 | 核對是否已扣款 | [無法完成付款](#payment-cannot-complete) |
| 無法修改已完成付款 | 檢查第三方／付款鎖定規則 | [修改付款被阻止](#modify-payment-is-blocked) |
| 無法分拆／合併／作廢 | 先送出待處理品項，清除編輯內容 | [分拆、合併或作廢被阻止](#split-merge-or-void-is-blocked) |
| 日結無法進行 | 重新檢查營業日期與待處理交易 | [日結無法進行](#day-end-cannot-proceed) |

## 全域處理原則

:::warning[停止反覆重試]
如付款結果不明，請停止操作。切勿重試、改用其他付款方式或另開新單。請經理[核對付款](../client/payment-errors-and-retry.md)。
:::

:::note[交由經理／管理員處理前先保留證據]
請保留交易號碼、終端機 POS 代碼、時間戳記，以及畫面上的完整訊息。
:::

關於日誌處理與保留時間，請參考 [資料保留與儲存](./data-retention-and-storage.md)。

## 依症狀分類的問題

### 登入失敗 {/* #login-fails */}

<details>
 <summary>展開步驟</summary>

1. 重新輸入 PIN，然後點選 `SIGN IN`。
2. 確認使用的是正確的員工帳號與角色。
3. 確認網路連線穩定。

何時要交由經理／管理員處理：

1. 兩次嘗試後仍無法登入。
2. 訂閱或離線警告阻擋登入。

</details>

### 印表機或裝置未就緒 {/* #printer-or-device-not-ready */}

<details>
 <summary>展開步驟</summary>

1. 開啟 `Devices` -> `Printer`。
2. 檢查狀態圓點，然後開啟 `Info`。
3. 執行 `Test Print`。
4. 檢查紙張、上蓋與網路。
5. 如果佇列卡住，請使用 `Manage Spooler`。
6. 開啟 spooler 工作詳情，檢查 `狀態`、`嘗試次數`、`下次重試` 和 `錯誤`。
7. 如果工作是 `等待自動重印`，請先讓印表機恢復連線並等候重試。如果工作是 `永久錯誤`，請在印表機就緒後移除失敗工作並重新送出列印請求。

何時要交由經理／管理員處理：

1. 測試列印持續失敗。
2. 本地檢查後，印表機仍然離線。
3. Spooler 工作在自動或手動重試後仍回到 `Error`。

<PosScreen file="functions/fn-printer-spooler-needs-attention-actions.png" width={1080} height={730} caption="重試前先核對需要處理的列印工作。" />

</details>

### POS Code 需要 {/* #pos-code-required */}

<details>
 <summary>展開步驟</summary>

1. 開啟 `Settings` -> `General`。
2. 填入 `POS Code`。
3. 點選 `Save`。
4. 返回 `Devices` 後再重試。

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="如果印表機清單提示需要收銀機代碼，先檢查本機設定。" />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="輸入分配給本機的收銀機代碼，再儲存設定。" />

何時要交由經理／管理員處理：

1. 收銀員無法編輯設定。
2. POS Code 不明或被拒絕。

</details>

### 無法完成付款 {/* #payment-cannot-complete */}

<details>
 <summary>展開步驟</summary>

1. 核對 POS 付款記錄和付款終端結果。若仍在處理中，請等候。
2. 如交易已完成但沒有收據，請[補印收據](../functions/reprint-receipt.md)。
3. 只有在付款失敗或已取消、確認沒有扣款，而且店舖允許時，才可重試一次。 八達通專屬折扣須使用八達通付款。

如付款結果不明，請停止操作。切勿重試、改用其他付款方式或另開新單。請經理[核對付款](../client/payment-errors-and-retry.md)。

何時要交由經理／管理員處理：

1. 付款結果不明確（有重複扣款風險）。
2. 付款流程看起來卡住。

<PosScreen file="client/cl-17-payment-failed-dialog.png" width={910} height={410} caption="即使畫面顯示失敗，重試前仍要核對是否已扣款。" />

</details>

### 修改付款被阻止 {/* #modify-payment-is-blocked */}

<details>
 <summary>展開步驟</summary>

1. 檢查付款是否與第三方服務連動。
2. 依店舖政策處理更正，通常會使用 `Return` 流程。
3. 在交接之前記錄交易詳細資料。

何時要交由經理／管理員處理：

1. 涉及金額影響，需要核准。
2. 修改與退回流程都被阻止。

<PosScreen file="client/cl-22-modify-payment-3rdparty-warning.png" width={930} height={350} caption="此提示表示只能更改付款方式的名稱。" />

</details>

### 分拆、合併或作廢被阻止 {/* #split-merge-or-void-is-blocked */}

<details>
 <summary>展開步驟</summary>

1. 先送出尚未送出的品項。
2. 清除待處理的編輯內容。
3. 再重試一次該操作。

何時要交由經理／管理員處理：

1. 清除後重試仍然被阻止。
2. 該操作需要經理核准。

</details>

### 日結無法進行 {/* #day-end-cannot-proceed */}

<details>
 <summary>展開步驟</summary>

1. 請經理核對營業時段，檢查未結訂單和結果不明的付款。
2. 如沒有待日結的營業日或該日已完成日結，請查看原有報表。切勿為了列印而結算其他日期。
3. 繼續前，先完成[經理日結檢查](../client/end-of-day.md)。

何時要交由管理員處理：

1. 營業日期看起來不正確。
2. 日結驗證仍然被阻止。
3. 成功日結後，所選日期的營收或報表輸出不一致。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核對左方待結時段，再決定是否需要使用右方的日期選擇器。" />

</details>

## 回報資料範本

請務必提供：

- 終端機 POS 代碼
- 使用者名稱
- 交易／收據號碼（如適用）
- 精確的畫面／操作內容
- 錯誤訊息文字
- 時間戳記
