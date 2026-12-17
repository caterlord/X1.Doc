---
sidebar_position: 2
title: 连接 AI 助理
---

# 连接 AI 助理

:::info[适合对象]
需要设置 ChatGPT、Cursor、Claude 或其他支持 MCP 的 AI 客户端来使用 X1 HQ 的管理员。
:::

## 开始之前

- 使用支持远程 HTTPS MCP 服务器的 AI 客户端。
- 准备有正确品牌和门店权限的 X1 账号。
- ChatGPT 桌面版插件自带连接设置。如需手动设置，Gemini 请使用 `https://mcp.posx1.ai/gemini/mcp`，其他客户端请使用 `https://mcp.posx1.ai/mcp`。
- 不要使用 `https://mcp.posx1.ai/mcp/openapi.json`。X1 MCP 是远程 MCP 服务器，不是 Custom GPT Actions OpenAPI 端点。

## ChatGPT Desktop

使用 `X1 HQ` 插件查看销售额。你可以在 ChatGPT 桌面版完成设置，无需输入命令或创建自定义连接器。

1. 在 ChatGPT 桌面版打开 `Plugins`。
2. 查找 `X1 Plugins`。如果列表中没有此插件市场，请使用 `https://github.com/caterlord/X1.AgentPlugins` 添加市场，或请工作区管理员协助。
3. 从 `X1 Plugins` 安装或更新 `X1 HQ`。
4. 按提示登录 X1。
5. 核对读取工作区设置、报表、门店设置和菜单的四项权限。报表会从门店设置读取币种，并从菜单识别分类和菜单项。确认同意后再授权。
6. 打开新对话，选择 `X1 HQ`。
7. 提供工作区和门店名称，然后问“请列出这家门店今天的净销售额、交易笔数和热销菜单项。”
8. 使用报表数据前，请核对门店、日期和币种。

这些权限只允许你在 [HQ 权限范围](./overview.md)内查看数据，不能更改数据或处理订位。如果可以选择门店却无法查看报表，请[检查已保存的登录授权](./troubleshooting.md#chatgpt-desktop)。

{/* Screenshot pending: mcp-chatgpt-desktop-plugin.png */}
{/* Screenshot pending: mcp-chatgpt-desktop-permissions.png */}

## 从 Gemini 连接

请在电脑上使用 Gemini 网页版，并准备可添加自定义连接器的 Google 账号和 X1 HQ 登录信息。

1. 打开 [Gemini Connectors](https://gemini.google.com/customize/connectors)。
2. 选择 `+ Custom`。
3. 在 `MCP Server URL` 输入 `https://mcp.posx1.ai/gemini/mcp`。`Additional settings` 下的 `Client ID` 和 `Client secret` 请留空。
4. 选择 `Next`。
5. 查看 Google 显示的授权内容。同意后，勾选确认框，选择 `Connect`，再按提示选择 `Agree and continue`。
6. 在“将 Gemini 连接到 X1 HQ”页面查看请求的权限。需要切换语言时，请使用“语言”菜单。
7. 选择“继续登录 X1”。使用你的 X1 HQ 账号登录，并在 X1 授权页面允许访问。
8. 返回 Gemini 的 `Save your custom app` 页面后，确认名称为 `X1 HQ`。选择 `Connect` 前可以修改名称。
9. 打开新的 Gemini 对话，输入 `@`，然后选择 `X1 HQ`。试问“列出五项 HQ 工作流程，并加载菜单操作指南。”

试用预览时，请提供门店、菜单项和建议价格，并要求显示预览编号。预览会显示建议变更，当前价格保持原值。如果 Gemini 返回网址输入页面，请确认网址以 `/gemini/mcp` 结尾。如果没有 `+ Custom`，请查看 [Google 自定义应用使用条件](https://support.google.com/gemini/answer/17209137)。

{/* Screenshot pending: mcp-gemini-connect.png */}
{/* Screenshot pending: mcp-gemini-x1-consent.png */}
{/* Screenshot pending: mcp-gemini-save-app.png */}

## 在 ChatGPT 中连接自定义应用

ChatGPT 的标签可能因工作区而不同。部分工作区显示 `Apps & Connectors`，部分显示 `Connectors`。

1. 打开 ChatGPT。
2. 打开 `Settings`。
3. 打开 `Apps & Connectors`。
4. 如有需要，打开 `Advanced settings`，并为工作区启用 developer mode。
5. 选择 `Create`。
6. 输入清楚名称，例如 `X1 HQ Agent`。
7. 输入描述，说明此应用可以协助检查和管理 X1 HQ 数据。
8. 输入 MCP 服务器地址：`https://mcp.posx1.ai/mcp`。
9. 选择 `Create`。
10. 完成 X1 登录或授权页面。
11. 确认连接成功后，ChatGPT 显示 X1 工具。

### 在 ChatGPT 中试用自定义应用

1. 打开新对话。
2. 选择消息输入框旁边的 `+` 按钮。
3. 选择 `More`。
4. 选择 `X1 HQ Agent`，或工作区中显示的 X1 app/connector 名称。
5. 先提出只读问题，例如“列出我可以访问的品牌和门店。”
6. 确认助理只返回你预期可见的品牌和门店。

## 从 Cursor、Claude 或其他 MCP 客户端连接

使用该客户端的远程 MCP 服务器设置页面。当客户端要求 MCP endpoint 时，输入：

```text
https://mcp.posx1.ai/mcp
```

如果客户端要求 JSON 配置，可先使用以下格式，并按该客户端当前 MCP 文档调整：

```json
{
  "mcpServers": {
    "x1-hq": {
      "url": "https://mcp.posx1.ai/mcp"
    }
  }
}
```

部分客户端需要本地 bridge command，而不是直接远程地址。只使用 X1 已批准的 bridge package 或客户端配置。

## 你应该看到什么

连接后，助理应该可以：

- 列出可访问品牌和门店
- 在缺少授权时要求你登录
- 使用工具前显示 X1 tool call
- 在写入动作前要求确认

## 如出现问题

- 如果桌面版插件显示 `insufficient_scope`，请[重新登录 X1 并授权](./troubleshooting.md#chatgpt-desktop)。
- 确认 AI 客户端支持远程 MCP 服务器。
- 如授权失败，请登出后重新登录。
- 尝试更改前，先要求助理列出可访问品牌和门店。
- 如果账号看不到预期品牌或门店，请联系 X1 支持。

## 何时要求店主/管理员协助

- 你的工作区阻止自定义 app、connector 或 MCP 服务器。
- 你不确定该 AI 客户端是否获准处理业务数据。
- 连接请求的访问权限比你的角色应有权限更广。
