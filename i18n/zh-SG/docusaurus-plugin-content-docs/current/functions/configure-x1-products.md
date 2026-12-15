---
title: 配置 X1 产品
---

import PosScreen from '@site/src/components/PosScreen';

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

:::info[适用对象]
配置 X1 产品设备的经理或授权员工。
:::

## 开始前

- 你已经使用设备设定权限登录
- `POS Code` 已设定

## 步骤

1. 打开`设备`。
2. 选择`X1 产品`。
3. 点按产品旁的`设置`或`管理`。
4. 保存配置。

## 你应该看到什么

每种产品都会显示连接摘要。已配对设备列在对应产品下方，名称旁会显示连接状态。

<PosScreen file="client/cl-36-devices-x1-products-tab-list.png" width={1056} height={740} caption="配对新设备前，先核对已连接的显示器和自助机。" />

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

<PosScreen file="functions/fn-x1-customer-display-host-dialog.png" width={1056} height={840} caption="核对顾客显示器上的收银机名称。图中已隐藏配对资料。" />

  </TabItem>
  <TabItem value="pickup-display" label="Pickup Display">

在员工 POS 上打开取餐显示设置，检查`启用取餐显示`和`控制模式`。将取餐显示和控制端注册到同一家门店，并连接到同一局域网。

1. 在取餐显示的`附近的控制端`列表中找到控制端。
2. 点按控制端名称旁的`配对`。
3. 在控制端核对请求配对的设备名称，然后点按`允许`。
4. 在两分钟内，将控制端显示的 8 位配对码输入取餐显示。
5. 点按`确认`。

确认取餐显示上出现控制端的取餐队列。如果找不到控制端，可点按`扫描二维码`（如果可用），也可将控制端的链接粘贴到`配对链接`，再点按`使用链接`。

<PosScreen file="functions/fn-x1-pickup-display-dialog.png" width={1056} height={840} caption="选择由本机控制显示器，或与其他控制器配对。" />

如果这台收银机负责控制显示设备，可在侧栏打开 `取餐` 管理队列。误将取餐单标记为已取餐时，点按 `撤销`。如果提示已消失，请在 `历史` 中找到该单并点按 `恢复`，确认该单重新出现在队列中。已结束的取餐单默认保留两天。经理可在 `取餐控制台` → `设置` → `历史` 选择保留 1 至 10 天。

{/* Screenshot pending: fn-pickup-history-restore.png */}

  </TabItem>
  <TabItem value="express-checkout" label="Express Checkout Kiosk">
会打开 Express 结账 Kiosk 配对对话框（`Express Checkout Kiosks`），用来配对或移除 Kiosk，并查看已连接／未连接状态。

<PosScreen file="functions/fn-x1-express-checkout-kiosk-dialog.png" width={1056} height={840} caption="新增配对前，先查看右侧的自助机列表。" />

  </TabItem>
</Tabs>

## 更改显示设备名称或重新连接

1. 在顾客显示或取餐显示的配对或重新连接画面中，点按`设备名称`旁的`编辑`。
2. 输入员工容易识别的名称，例如“前台显示”。
3. 点按`确认`。

确认新设备名称显示在屏幕底部的版本号旁。更改名称后，原有配对仍可使用。

重新连接时，请查看连接状态下方的终端或控制端名称。如果没有名称，显示设备会显示网络地址和端口。确认两台设备连接到同一局域网，再点按`重试`。需要再次配对或换一台终端时，点按`重新配对`。

![顾客显示正在重新连接，屏幕底部的版本号旁显示本机名称（英文界面）。](/img/manual/en/client/customer-display-reconnect.png)

### 更改员工 POS 的收银机代码

1. 在员工 POS 上打开`设置`。
2. 选择`常规`。
3. 输入此收银机专用的`收银机代码`。
4. 点按`保存`。

在附近设备列表中确认新代码。新的日志和部分交易记录也会使用此代码。

## 如果出现问题

:::warning[产品设备显示离线]
打开 `Info`，确认主机／控制器配对值后，再重试连接。
:::

## 什么时候要找经理／管理员

- 你不知道或没有正确的配对资料
- 重新配对／重试后，产品设备仍然离线
