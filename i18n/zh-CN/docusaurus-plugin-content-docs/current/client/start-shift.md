---
sidebar_position: 2
title: 开班
---

import PosScreen from '@site/src/components/PosScreen';

:::info[适用对象]
收银员和班次经理，在接第一单前准备终端。
:::

## 开始前

- 终端已开机并联网
- 你知道登录 PIN
- 至少有一台打印机可用

## 步骤

1. 如店铺使用考勤功能，在登录画面打开考勤，点击 `上班打卡`。如有提示，请主管授权，再输入自己的员工代码，核对姓名和时间。未使用考勤的店铺可跳过此步骤。
2. 输入自己的 PIN，点击 `登录`，确认店铺正确。
3. 打开 `设备` → `打印机`，选择收据打印机，点击 `测试打印`。
4. 到正确的柜台查看是否出纸，确认文字清晰。如已发送但没有出纸，请[检查打印队列和连接](../functions/manage-printers.md)。
5. 打开 `点餐`，核对订单类型和菜单，再[接第一张订单](./sales-flow.md)。

## 你应该会看到

- `设备` 页面打开，打印机状态正常
- 出现 `测试打印` 成功消息
- `点餐` 页面正常载入桌台/订单画面

<PosScreen file="functions/fn-printer-status-badges.png" width={1040} height={425} caption="按名称找到收据打印机，查看状态并使用同一行的按钮。" />

![打印机信息状态对话框](/img/manual/en/client/cl-02-devices-printer-info-status.png)
![测试打印结果](/img/manual/en/client/cl-03-devices-test-print-result.png)

## 出现问题时

:::warning[`需要收银机代码`]
打开 `设置` -> `常规`，填写 `收银机代码`，然后点击 `保存`。
:::

<PosScreen file="client/cl-04-devices-pos-code-required.png" width={1056} height={420} caption="如果打印机列表提示需要收银机代码，先检查本机设置。" />

<PosScreen file="client/cl-47-settings-general-order-mode-toggles.png" width={1240} height={690} caption="输入分配给本机的收银机代码，再保存设置。" />

:::note[打印机未就绪]
先检查纸张、机盖和网络，然后再执行一次 `测试打印`。
:::

## 何时找经理/管理员

- 你无法编辑设置（`收银机代码`、系统字段）
- 经过本地检查后打印机仍然失败
- 登录/订阅警告阻止你开班
