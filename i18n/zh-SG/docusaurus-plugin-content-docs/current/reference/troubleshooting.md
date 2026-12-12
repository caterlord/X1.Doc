---
sidebar_position: 2
title: 故障排查
---

import PosScreen from '@site/src/components/PosScreen';

:::info[如何使用本页]
先查看症状索引，再只打开下方对应的问题卡片。
:::

## 快速症状索引

| 症状 | 第一步动作 | 对应章节 |
| --- | --- | --- |
| 无法登录 | 重试 PIN 一次，检查网络 | [登录失败](#login-fails) |
| 打印机／设备未就绪 | 检查状态，执行 `Test Print` | [打印机或设备未就绪](#printer-or-device-not-ready) |
| `POS Code is required` | 在 `Settings` 填写 `POS Code` | [需要 POS Code](#pos-code-required) |
| 付款失败或结果不明确 | 核对是否已扣款 | [付款无法完成](#payment-cannot-complete) |
| 无法修改已完成的付款 | 检查第三方／付款锁定规则 | [修改付款被阻止](#modify-payment-is-blocked) |
| 无法分拆／合并／作废 | 先送出未处理品项，再清除编辑内容 | [分拆、合并或作废被阻止](#split-merge-or-void-is-blocked) |
| 日结无法继续 | 重新检查营业日期和待处理交易 | [日结无法继续](#day-end-cannot-proceed) |

## 全局处理规则

:::warning[不要反复重试]
如付款结果不明，请停止操作。切勿重试、改用其他付款方式或另开新单。请经理[核对付款](../client/payment-errors-and-retry.md)。
:::

:::note[交由经理/管理员处理前先保留证据]
请保留交易编号、终端 POS Code、时间戳，以及画面上的原始提示信息。
:::

如需查看日志处理与保留要求，请参阅 [数据保留与存储](./data-retention-and-storage.md)。

## 按症状查看问题

### 登录失败 {/* #login-fails */}

<details>
  <summary>展开步骤</summary>

1. 仔细重新输入 PIN，然后点击 `SIGN IN`。
2. 确认正在使用正确的员工账号／角色。
3. 确认网络连接稳定。

出现以下情况时，请交由经理／管理员处理：

1. 两次尝试后仍然无法登录。
2. 订阅或离线提示阻止登录。

</details>

### 打印机或设备未就绪 {/* #printer-or-device-not-ready */}

<details>
  <summary>展开步骤</summary>

1. 打开 `Devices` -> `Printer`。
2. 检查状态点，然后打开 `Info`。
3. 执行 `Test Print`。
4. 检查纸张、盖子和网络。
5. 如果队列卡住，请使用 `Manage Spooler`。
6. 打开打印队列任务详情，检查 `状态`、`尝试次数`、`下次重试` 和 `错误`。
7. 如果任务是 `等待自动重印`，请先让打印机恢复连接并等待重试。如果任务是 `永久错误`，请在打印机就绪后删除失败任务并重新发送打印请求。

出现以下情况时，请交由经理／管理员处理：

1. 测试打印持续失败。
2. 完成本地检查后，打印机仍然离线。
3. 打印队列任务在自动或手动重试后仍回到 `错误`。

<PosScreen file="functions/fn-printer-spooler-needs-attention-actions.png" width={1080} height={730} caption="重试前先核对需要处理的打印工作。" />

</details>

### 需要 POS Code {/* #pos-code-required */}

<details>
  <summary>展开步骤</summary>

1. 打开 `Settings` -> `General`。
2. 填写 `POS Code`。
3. 点击 `Save`。
4. 返回 `Devices` 再重试。

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="如果打印机列表提示需要收银机代码，先检查本机设置。" />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="输入分配给本机的收银机代码，再保存设置。" />

出现以下情况时，请交由经理／管理员处理：

1. 收银员无法编辑设定。
2. POS Code 不明或被拒绝。

</details>

### 付款无法完成 {/* #payment-cannot-complete */}

<details>
  <summary>展开步骤</summary>

1. 核对 POS 付款记录和付款终端结果。若仍在处理中，请等候。
2. 如交易已完成但没有收据，请[补印收据](../functions/reprint-receipt.md)。
3. 只有在付款失败或已取消、确认没有扣款，而且店铺允许时，才可重试一次。 八达通专属折扣须使用八达通付款。

如付款结果不明，请停止操作。切勿重试、改用其他付款方式或另开新单。请经理[核对付款](../client/payment-errors-and-retry.md)。

出现以下情况时，请交由经理／管理员处理：

1. 付款结果不明确，存在重复扣款风险。
2. 付款流程看起来卡住。

<PosScreen file="client/cl-17-payment-failed-dialog.png" width={910} height={410} caption="即使画面显示失败，重试前仍要核对是否已扣款。" />

</details>

### 修改付款被阻止 {/* #modify-payment-is-blocked */}

<details>
  <summary>展开步骤</summary>

1. 检查该付款是否已连结第三方。
2. 按店铺政策处理更正，通常使用 `Return` 流程。
3. 交接前先记录交易详情。

出现以下情况时，请交由经理／管理员处理：

1. 涉及财务影响，需要批准。
2. 修改和退回路径都被阻止。

<PosScreen file="client/cl-22-modify-payment-3rdparty-warning.png" width={930} height={350} caption="此提示表示只能更改付款方式的名称。" />

</details>

### 分拆、合并或作废被阻止 {/* #split-merge-or-void-is-blocked */}

<details>
  <summary>展开步骤</summary>

1. 送出未发送的品项。
2. 清除待处理的编辑内容。
3. 再重试一次该操作。

出现以下情况时，请交由经理／管理员处理：

1. 完成干净重试后，操作仍然被阻止。
2. 该操作需要经理批准。

</details>

### 日结无法继续 {/* #day-end-cannot-proceed */}

<details>
  <summary>展开步骤</summary>

1. 请经理核对营业时段，检查未结订单和结果不明的付款。
2. 如没有待日结的营业日或该日已完成日结，请查看原有报表。切勿为了打印而结算其他日期。
3. 继续前，先完成[经理日结检查](../client/end-of-day.md)。

出现以下情况时，请交由管理员处理：

1. 营业日期看起来不正确。
2. 日结验证仍被阻止。
3. 成功日结后，所选日期的营业额／报表结果不一致。

<PosScreen file="client/cl-24-day-end-dialog.png" width={980} height={660} caption="先核对左方待结时段，再决定是否需要使用右方的日期选择器。" />

</details>

## 回报资料模板

请一律提供：

- 终端 POS Code
- 用户名称
- 交易／收据编号（如适用）
- 确切画面／操作
- 错误讯息文字
- 时间戳
