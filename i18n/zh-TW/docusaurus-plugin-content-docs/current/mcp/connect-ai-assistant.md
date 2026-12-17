---
sidebar_position: 2
title: 連接 AI 助理
---

# 連接 AI 助理

:::info[適合對象]
需要設定 ChatGPT、Cursor、Claude 或其他支援 MCP 的 AI 工具來使用 X1 HQ 的管理員。
:::

## 開始之前

- 使用支援遠端 HTTPS MCP 伺服器的 AI 工具。
- 準備有正確品牌及店鋪權限的 X1 帳戶。
- ChatGPT 桌面版的外掛程式已提供連接設定。如需手動設定，Gemini 請使用 `https://mcp.posx1.ai/gemini/mcp`，其他工具請使用 `https://mcp.posx1.ai/mcp`。
- 不要使用 `https://mcp.posx1.ai/mcp/openapi.json`。X1 MCP 是遠端 MCP 伺服器，不是 Custom GPT Actions OpenAPI 端點。

## ChatGPT Desktop

使用 `X1 HQ` 外掛程式查閱銷售額。整個設定過程可在 ChatGPT 桌面版完成，不必輸入指令或建立自訂連接器。

1. 在 ChatGPT 桌面版開啟 `Plugins`。
2. 尋找 `X1 Plugins`。如果清單中沒有這個市集，請使用 `https://github.com/caterlord/X1.AgentPlugins` 新增市集，或請工作區管理員協助。
3. 從 `X1 Plugins` 安裝或更新 `X1 HQ`。
4. 按提示登入 X1。
5. 確認讀取工作區設定、報表、門店設定與菜單的四項權限。報表會從門店設定讀取幣別，並從菜單辨識類別和品項。確認同意後再授權。
6. 開啟新對話，選擇 `X1 HQ`。
7. 提供工作區與分店名稱，然後問「請列出這間分店今天的淨銷售額、交易筆數及熱銷品項。」
8. 使用報表數據前，請確認分店、日期與幣別。

這些權限只可讓你在 [HQ 權限範圍](./overview.md)內查閱資料，不能更改資料或處理訂位。如能選擇分店卻無法查看報表，請[檢查已儲存的登入授權](./troubleshooting.md#chatgpt-desktop)。

{/* Screenshot pending: mcp-chatgpt-desktop-plugin.png */}
{/* Screenshot pending: mcp-chatgpt-desktop-permissions.png */}

## 從 Gemini 連接

請在電腦使用 Gemini 網頁版，並準備可新增自訂連接器的 Google 帳戶和 X1 HQ 登入資料。

1. 開啟 [Gemini Connectors](https://gemini.google.com/customize/connectors)。
2. 選擇 `+ Custom`。
3. 在 `MCP Server URL` 輸入 `https://mcp.posx1.ai/gemini/mcp`。`Additional settings` 內的 `Client ID` 和 `Client secret` 請留空。
4. 選擇 `Next`。
5. 閱讀 Google 顯示的授權內容。同意後，勾選確認方塊，選擇 `Connect`，再依提示選擇 `Agree and continue`。
6. 在「將 Gemini 連接至 X1 HQ」畫面查看要求的權限。需要切換語言時，請使用「語言」選單。
7. 選擇「繼續登入 X1」。使用你的 X1 HQ 帳戶登入，並在 X1 授權畫面允許存取。
8. 回到 Gemini 的 `Save your custom app` 畫面後，確認名稱為 `X1 HQ`。選擇 `Connect` 前可以修改名稱。
9. 開啟新的 Gemini 對話，輸入 `@`，然後選擇 `X1 HQ`。試問「列出五項 HQ 工作流程，並載入菜單操作指南。」

試用預覽時，請提供分店、項目和建議價格，並要求顯示預覽編號。預覽會顯示建議變更，現行價格會維持原值。如果 Gemini 返回網址輸入畫面，請確認網址以 `/gemini/mcp` 結尾。如果沒有 `+ Custom`，請查閱 [Google 自訂應用程式使用條件](https://support.google.com/gemini/answer/17209137)。

{/* Screenshot pending: mcp-gemini-connect.png */}
{/* Screenshot pending: mcp-gemini-x1-consent.png */}
{/* Screenshot pending: mcp-gemini-save-app.png */}

## 在 ChatGPT 連接自訂應用程式

ChatGPT 的標籤可能因工作區而不同。部分工作區顯示 `Apps & Connectors`，部分顯示 `Connectors`。

1. 開啟 ChatGPT。
2. 開啟 `Settings`。
3. 開啟 `Apps & Connectors`。
4. 如有需要，開啟 `Advanced settings`，並為工作區啟用 developer mode。
5. 選擇 `Create`。
6. 輸入清楚名稱，例如 `X1 HQ Agent`。
7. 輸入描述，說明此應用可協助檢查及管理 X1 HQ 資料。
8. 輸入 MCP 伺服器網址：`https://mcp.posx1.ai/mcp`。
9. 選擇 `Create`。
10. 完成 X1 登入或授權畫面。
11. 確認連接成功後，ChatGPT 顯示 X1 工具。

### 在 ChatGPT 試用自訂應用程式

1. 開啟新對話。
2. 選擇訊息輸入框旁的 `+` 按鈕。
3. 選擇 `More`。
4. 選擇 `X1 HQ Agent`，或工作區中顯示的 X1 app/connector 名稱。
5. 先提出只讀問題，例如「列出我可存取的品牌及店鋪。」
6. 確認助理只回傳你預期可見的品牌及店鋪。

## 從 Cursor、Claude 或其他 MCP 工具連接

使用該工具的遠端 MCP 伺服器設定畫面。當工具要求 MCP endpoint 時，輸入：

```text
https://mcp.posx1.ai/mcp
```

如果工具要求 JSON 設定，可先使用以下格式，並按該工具目前的 MCP 文件調整：

```json
{
  "mcpServers": {
    "x1-hq": {
      "url": "https://mcp.posx1.ai/mcp"
    }
  }
}
```

部分工具需要本機 bridge command，而不是直接遠端網址。只使用 X1 已批准的 bridge package 或客戶端設定。

## 你應該看到什麼

連接後，助理應該可以：

- 列出可存取品牌及店鋪
- 在缺少授權時要求你登入
- 使用工具前顯示 X1 tool call
- 在寫入動作前要求確認

## 如出現問題

- 如桌面版外掛程式顯示 `insufficient_scope`，請[重新登入 X1 並授權](./troubleshooting.md#chatgpt-desktop)。
- 確認 AI 工具支援遠端 MCP 伺服器。
- 如授權失敗，請登出後重新登入。
- 嘗試更改前，先要求助理列出可存取品牌及店鋪。
- 如果帳戶看不到預期品牌或店鋪，請聯絡 X1 支援。

## 何時要求店主/管理員協助

- 你的工作區封鎖自訂 app、connector 或 MCP 伺服器。
- 你不確定該 AI 工具是否獲批准處理業務資料。
- 連接要求的存取權限比你的角色應有權限更廣。
