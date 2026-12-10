---
title: 配置 X1 产品
---

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
配置 X1 产品设备的经理或授权员工。
:::

## 开始前

- 你已经使用设备设定权限登录
- `POS Code` 已设定

## 步骤

1. 打开 `Devices`。
2. 打开 `X1 Products` 页签。
3. 需要时点按 `Info` 查看状态细节。
4. 点按目标产品设备的编辑图示。
5. 保存配置并确认连接状态。

## 你应该会看到

- X1 产品列表与状态指示
- 每一列都有 `Info` 与编辑动作

> 待补截图：`client/cl-36-devices-x1-products-tab-list.png`

## 各产品对话框

<Tabs>
  <TabItem value="customer-display" label="顾客显示">

在员工 POS 的设备页面打开`顾客显示`。将两台设备注册到同一家门店，并连接到同一局域网。

在员工 POS 上打开`启用顾客显示主机`。

如果顾客显示上有`附近的 POS 终端`，请按以下步骤操作。

1. 查看`顾客显示上的名称`。
2. 在顾客显示上点按该名称旁的`配对`。
3. 在员工 POS 上核对请求配对的设备名称，点按`允许`。
4. 在两分钟内，将 POS 上显示的 8 位配对码输入顾客显示。
5. 点按`确认`。

在 POS 的测试订单中添加一个商品，确认顾客显示上出现该商品。通过附近终端完成配对后，即使任一设备在同一网络上获得新的网络地址，顾客显示也能重新连接原来的 POS。

如果请求过期，请再次点按`配对`。如果找不到 POS，或应用没有显示附近的终端，可点按`扫描二维码`（如果可用），也可将 POS 上的链接粘贴到`配对链接`，再点按`使用链接`。

![点按附近终端名单中对应收银机旁的配对按钮（英文界面）。](/img/manual/en/client/customer-display-nearby-pos.png)

> 待补截图：`functions/fn-x1-customer-display-host-dialog.png`
  </TabItem>
  <TabItem value="pickup-display" label="Pickup Display">
会打开取餐屏设定对话框，里面有 `Enable pickup display`、`Controller mode`，以及 `Use link`、`Pair`、`Scan QR`、`Retry`、`Re-pair` 等配对选项。

> 待补截图：`functions/fn-x1-pickup-display-dialog.png`
  </TabItem>
  <TabItem value="express-checkout" label="Express Checkout Kiosk">
会打开 Express 结账 Kiosk 配对对话框（`Express Checkout Kiosks`），用来配对或移除 Kiosk，并查看已连接／未连接状态。

> 待补截图：`functions/fn-x1-express-checkout-kiosk-dialog.png`
  </TabItem>
</Tabs>

## 如果出现问题

:::warning[产品设备显示离线]
打开 `Info`，确认主机／控制器配对值后，再重试连接。
:::

## 什么时候要找经理／管理员

- 你不知道或没有正确的配对资料
- 重新配对／重试后，产品设备仍然离线
