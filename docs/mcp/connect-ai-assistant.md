---
sidebar_position: 2
title: Connect an AI Assistant
---

# Connect an AI Assistant

:::info[Who this is for]
Admins who are setting up ChatGPT, Cursor, Claude, or another MCP-capable AI client to work with X1 HQ.
:::

## Before you start

- Use an AI client that supports remote MCP servers over HTTPS.
- Have an X1 account with the correct brand and shop permissions.
- For Gemini, use `https://mcp.posx1.ai/gemini/mcp`. For other clients, use `https://mcp.posx1.ai/mcp`.
- Do not use `https://mcp.posx1.ai/mcp/openapi.json`. X1 MCP is a remote MCP server, not a Custom GPT Actions OpenAPI endpoint.

## Connect from Gemini

Use the Gemini web app with a Google account that can add custom connectors. You will also need your X1 HQ sign-in.

1. Open [Gemini Connectors](https://gemini.google.com/customize/connectors) on your computer.
2. Select `+ Custom`.
3. Enter `https://mcp.posx1.ai/gemini/mcp` in `MCP Server URL`. Leave `Client ID` and `Client secret` blank under `Additional settings`.
4. Select `Next`.
5. Review Google's consent screens. If you agree, tick the acknowledgement, select `Connect`, and then select `Agree and continue` when prompted.
6. Review the requested permissions on `Connect Gemini to X1 HQ`. Use `Language` to switch languages if needed.
7. Select `Continue to X1 sign-in`. Sign in with your X1 HQ account and select `Allow` on the X1 authorization screen.
8. On `Save your custom app` in Gemini, check that the name is `X1 HQ`. You can edit the name before selecting `Connect`.
9. Open a new Gemini chat, type `@`, and select `X1 HQ`. Ask “List the five HQ workflow skills and load the menu operations guide.”

To try a preview, name your shop, item and proposed price. Ask for the preview ID. The preview shows the proposed change and leaves the live menu price in place. If Gemini returns to the URL form, check that the address ends in `/gemini/mcp`. If `+ Custom` is missing, check [Google's custom app requirements](https://support.google.com/gemini/answer/17209137).

{/* Screenshot pending: mcp-gemini-connect.png */}
{/* Screenshot pending: mcp-gemini-x1-consent.png */}
{/* Screenshot pending: mcp-gemini-save-app.png */}

## Connect from ChatGPT

ChatGPT labels may vary by workspace. Some workspaces show `Apps & Connectors`; others show `Connectors`.

1. Open ChatGPT.
2. Open `Settings`.
3. Open `Apps & Connectors`.
4. If needed, open `Advanced settings` and turn on developer mode for your workspace.
5. Select `Create`.
6. Enter a clear name such as `X1 HQ Agent`.
7. Enter a description that explains the app can help inspect and manage X1 HQ data.
8. Enter the MCP server URL: `https://mcp.posx1.ai/mcp`.
9. Select `Create`.
10. Complete the X1 sign-in or authorization screen.
11. Confirm ChatGPT shows the X1 tools after the connection succeeds.

## Try it in ChatGPT

1. Open a new chat.
2. Select the `+` button near the message box.
3. Select `More`.
4. Choose `X1 HQ Agent` or the X1 app/connector name shown in your workspace.
5. Ask a read-only question first, such as "List the brands and shops I can access."
6. Confirm the assistant returns only brands and shops you expect to see.

## Connect from Cursor, Claude, or another MCP client

Use the client's remote MCP server setup screen. Enter this server URL when the client asks for an MCP endpoint:

```text
https://mcp.posx1.ai/mcp
```

If your client asks for a JSON configuration, start with this shape and adjust it to the client's current MCP documentation:

```json
{
  "mcpServers": {
    "x1-hq": {
      "url": "https://mcp.posx1.ai/mcp"
    }
  }
}
```

Some clients require a local bridge command instead of a direct remote URL. Use only an X1-approved bridge package or client configuration.

## What you should see

After connection, the assistant should be able to:

- list accessible brands and shops
- ask you to sign in if authorization is missing
- show X1 tool calls before using them
- require confirmation before write actions

## If something goes wrong

- For Gemini, use `https://mcp.posx1.ai/gemini/mcp`. For other clients, use `https://mcp.posx1.ai/mcp`.
- Confirm your AI client supports remote MCP servers.
- Sign out and sign in again if authorization fails.
- Ask the assistant to list accessible brands and shops before attempting changes.
- Contact X1 support if your account cannot see the expected brand or shop.

## When to ask owner/admin

- Your workspace blocks custom apps, connectors, or MCP servers.
- You do not know whether the AI client is approved for business data.
- The connection requests broader access than your role should have.
