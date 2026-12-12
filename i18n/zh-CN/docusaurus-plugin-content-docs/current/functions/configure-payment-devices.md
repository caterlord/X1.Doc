---
title: 配置支付设备
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
经理或授权员工在 `设备` -> `支付设备` 中配置付款终端机时使用。
:::

## 开始前

- 你已登录，并拥有设备设置权限。
- `收银机代码` 已设置。
- 相关付款方式/网关已在门店设置中启用。

## 步骤

1. 打开 `设备`。
2. 打开 `支付设备` 页签。
3. 选择目标设备行。
4. 点按 `信息` 检查状态，或点按编辑图标进行配置。
5. 保存更改后，再次检查状态。

## 你应该看到什么

- 支付设备列表会显示状态指示。
- 每一行都会显示 `信息` 和编辑操作。
- 不可用设备上会显示不可用状态标记（`!`）。

<PosScreen file="client/cl-34-devices-payments-tab-list.png" width={1056} height={360} caption="选择需要设置的支付终端，再点按右侧的编辑图标。" />

## 常见编辑对话框

<Tabs>
  <TabItem value="linkly-eftpos" label="Linkly EFTPOS 终端机">
常见字段和操作包括：

- `环境`（`生产环境` / `沙盒环境`）
- `用户名`
- `密码`
- `配对码`
- `配对` / `取消配对`
- `POS 名称`、`POS 版本`、`POS ID`、`POS 供应商 ID`

配对成功后，请保存设置，并确认设备仍然显示为 `支付设备` 页签中的可用状态。

<PosScreen file="functions/fn-payment-linkly-terminal-dialog.png" width={1000} height={710} caption="输入配对资料前，先核对 Linkly 环境。" />

  </TabItem>
  <TabItem value="octopus-v3" label="八达通 V3 读卡器">
常见字段包括 `IP 地址`、`端口`、`设备编号`、`API ID`、`API Token` 以及八达通相关开关。

1. 在 `IP 地址` 和 `端口` 输入读卡器网络资料。
2. 在 `设备编号` 输入八达通读卡器编号。
3. 输入 `API ID` 和 `API Token`。
4. 检查八达通相关开关。
5. 保存设置。

:::warning[`设备编号` 为必填]
八达通 V3 读卡器设置必须填写 `设备编号`、`API ID` 和 `API Token` 后才能保存。
:::

<PosScreen file="functions/fn-payment-octopus-v3-reader-dialog.png" width={820} height={700} caption="核对读卡器和 API 标识符是否与此终端的资料相符。" />

  </TabItem>
  <TabItem value="other-ecr" label="其他支付终端机">
通用对话框通常包含 `连接`、`IP 地址` 和 `端口` 等连接设置。

<PosScreen file="functions/fn-payment-generic-device-dialog.png" width={650} height={450} caption="核对支付终端的 IP 地址和端口。" />

  </TabItem>
</Tabs>

## 如果出现问题

:::warning[设备未显示在支付设备页签中]
支付设备是否显示，可能取决于是否已启用关联网关。
:::

## 何时需要找经理／管理员

- 缺少需要的付款终端机类型
- 设置保存成功，但设备仍然不可用
