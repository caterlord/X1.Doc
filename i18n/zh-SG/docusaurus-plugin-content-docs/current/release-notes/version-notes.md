---
sidebar_position: 1
title: 版本说明
toc_max_heading_level: 2
---

使用指南前，请先查看[已安装的 POS 版本](../client/info.md)。[Google Play](https://play.google.com/store/apps/details?id=com.everyware.MobilePosApp) 和 [App Store](https://apps.apple.com/hk/app/pos-x1/id6749440472) 提供的版本可能不同。标有 **指南更新** 的日期表示操作说明的更新日期。

## 2026 年 12 月

### 2026-12-31 · X1 HQ 更新

[菜单项目](../hq/menu-catalog/menu-items.md)和[批量编辑](../hq/menu-catalog/batch-edit-menu-items.md)不再显示 `堂食订单`、`外带订单` 和 `外送订单`。这三个选项目前不会改变 POS 或线上点餐显示的商品，所以暂时隐藏。已保存的设置会保留。[工作簿字段参考](../hq/menu-catalog/batch-edit-workbook-fields.md)也已移除这三列。

### 2026-12-18 · X1 HQ 更新

现在可以[为每间店铺设计 Apple Wallet 排队卡](../hq/store-settings/queue-wallet.md)。选择标志及配色，预览等候和叫号状态，并在 `卡片详情` 填写等候须知和联系方式。

### 2026-12-17 · X1 HQ 插件 v0.9.3

[在 ChatGPT 桌面版设置 X1 HQ](../mcp/connect-ai-assistant.md#chatgpt-desktop) 时，可以一次核对查看销售额、货币和菜单项详情所需的四项权限。如果原来可以选择店铺却无法查看报表，请[在桌面版重新授权](../mcp/troubleshooting.md#chatgpt-desktop)，无需输入命令。

### 2026-12-15 · 订位指南更新

分享订位链接前，请按 [HQ 指南](../hq/store-settings/reservations.md) 核对座位数、当地时间和休息日。[X1 Floor 指南](../client/reservations.md) 说明重试开单请求前如何核对已有的 POS 账单。只有已提供连接选项的门店才需按照连接步骤操作。

### 2026-12-14 · Google Play 和浏览器沙盒版 POS v1.9.3

- **点单布局**　按钮会自动适应屏幕空间。要看清较长的名称，可在[设置](../client/settings.md)中调整按钮大小，以及分类、商品和配料各自占用的空间。保存和备份的布局只适用于这台收银机。
- **Android 平板设置**　激活前先[选择产品和收银机模式](../getting-started/first-time-initialization.md)。新收银机完成首次同步后，员工才可登录。下载中断时，重新联网即可继续。
- **配对码**　[配对显示设备](../functions/configure-x1-products.md)时，收银机或取餐控制端会自动刷新已过期的二维码。
- **沿用 v1.9.2 的改进**　收银机显示找零金额时，顾客显示会保留已付款订单及付款明细。打印提醒已移至 `设置` → `打印`。修复了加载[未结订单](../client/orders-overview.md)时画面卡住的问题，并纠正了平面图上的餐桌形状。

### 2026-12-13 · POS 指南更新

[平板设置指南](../getting-started/first-time-initialization.md)介绍如何选择产品卡片。主要收银机选 `主机`，连接到主机的收银机选 `分机`。显示设备会跳过这一步。

### 2026-12-12 · X1 HQ 插件 v0.9.2 和 POS 指南更新

- 使用 Gemini 专用的连接器地址[将 Gemini 连接到 X1 HQ](../mcp/connect-ai-assistant.md)。核对请求的权限，再试着预览价格调整。预览不会更改正在使用的菜单。
- 新增中文版截图，演示如何[调整点单布局](../client/settings.md)、[交班](../client/daily-operations.md)、[核对结果不明的付款](../client/payment-errors-and-retry.md)和[恢复打印任务](../functions/manage-printers.md)。打开截图可放大查看。

### 2026-12-11 · 显示设备和套餐指南更新

- [为显示设备命名并配对](../functions/configure-x1-products.md)时，可选择附近的收银机或取餐控制端。输入 8 位配对码前，先核对两台设备上的名称。更名后仍会保留配对。
- [菜单项目](../hq/menu-catalog/menu-items.md)中的店铺 `套餐价格` 是该商品在套餐中的默认价格。分组专属价格优先。没有分组专属价格时，留空会使用常规售价，输入 `0` 则免费。

### 2026-12-09 · Google Play 版 POS v1.9.1

- **取餐**　从 v1.9.0 起，取餐显示屏会以更大的字号显示取餐号码。平板可用作[取餐显示](../functions/configure-x1-products.md)的控制端。可从侧栏将订单标记为待取餐或已取餐。误标为已取餐时，可点按 `撤销` 或从 `历史` 恢复取餐单。可在控制端设置已结束取餐单的保留天数。
- **配对**　兼容的 iPad 显示设备可在 `附近的控制端` 中找到同一局域网内的 Android 控制端。

### 2026-12-01 · HQ 指南更新

店主和管理员可通过 [HQ 日志](../hq/logs.md)查看过去 90 天内谁改过菜单项目，并比较更改前后的值。如果结果未明，请先核对该项目，再决定是否重复操作。

## 2026 年 11 月

### 2026-11-29 · HQ 菜单和店铺指南更新

- **批量调价**　可按店铺更新[口味群组](../hq/menu-catalog/modifiers.md)和[套餐群组](../hq/menu-catalog/meal-sets.md)的价格。可在 30 天内[还原整个批次](../hq/menu-catalog/batch-edit-menu-items.md)。还原可能覆盖后续更改，请先核对。
- **Excel**　[导出、编辑和上传工作簿](../hq/menu-catalog/batch-edit-workbook.md)时，单元格留空会保留原值。仅在[支持清空的字段](../hq/menu-catalog/batch-edit-workbook-fields.md)中使用 `[CLEAR]`。应用更改前，请先[解决导入错误](../hq/menu-catalog/batch-edit-workbook-troubleshooting.md)。
- **假期营业时间**　在[特别日期](../hq/store-settings/workday-schedule.md)中选择年份和假期名称语言，核对哪些日期使用假期时间表。复制时，所选店铺会收到所有已保存的日期，各店使用自己的假期时间表。
- **餐桌二维码**　可[批量预览和打印餐桌二维码](../hq/online-ordering/general-settings.md)，也可另存为 PDF。预览会显示因没有有效二维码而跳过的餐桌数量。
- **新店铺**　可从同品牌的另一家店铺[复制选定的设置](../hq/organization.md)，包括店面图片、营业时间、收据标志和可用的付款方式。付款服务商的凭据需另行设置。

### 2026-11-28 · X1 HQ 插件 v0.9.1

可按店铺[预览 Foodpanda 和 Keeta 的外送及自取价格](../hq/menu-catalog/menu-items.md)。批准更改或清除单独设置的价格前，请先核对店铺和渠道。

### 2026-11-28 · HQ 平面图

[平面图](../hq/store-settings/tables-and-floorplan.md)会自动调整显示范围，完整显示所有已放置的餐桌，包括靠近边缘的餐桌。

### 2026-11-21（X1 HQ 更新）

- 更换[收据标志](../hq/store-settings/general-info.md)，或删除后重新添加时，现在会显示最新图片。
- 在 `渠道价格` 中为各店铺设定 Foodpanda 和 Keeta 的外送及自取价格。外送价格留空时使用基础价格。自取价格留空时，优先使用同一平台的外送价格，未设定外送价格时使用基础价格。[菜单项目](../hq/menu-catalog/menu-items.md)
- 线上点餐现可设定 KPay 信用卡、Apple Pay、Google Pay、Octopus App 和 FPS 付款。可以选择 KPay 环境并启用服务商模式。[通用设置](../hq/online-ordering/general-settings.md)

### 2026-11-21 · X1 HQ 插件 v0.9.0

如果支持在后台生成[报表](../mcp/capabilities.md)，可向助理查询报表结果或尚未完成的任务进度。

### 2026-11-19（HQ 文档更新）

- 新增操作截图，说明如何查看 POS 设备席位、配对平板、重新生成配对码、取消配对及释放设备。[我的订阅](../hq/marketplace/my-subscriptions.md)
- 新增冰柠檬茶示例，演示如何浏览项目、加入已发布的线上分类、保存更改，并核对顾客看到的菜单。[分类与项目](../hq/online-ordering/categories-and-items.md)
- [渠道价格](../hq/menu-catalog/menu-items.md)和 [KPay](../hq/online-ordering/general-settings.md) 指南介绍了 11 月 21 日发布的设置。
- [设置向导指南](../hq/organization.md)介绍如何将设置和图片复制到新品牌或新店铺，以及如何继续未完成的店铺设置。

### 2026-11-14 · App Store 版 POS v1.8.9 和 v1.8.8

- **v1.8.9** 在点按 `停止等待` 后会核查原 KPay 交易。可在已结账的账单上完成对账。若结果未明，再次收款前请先[与经理核对付款](../client/payment-errors-and-retry.md)。
- **v1.8.8** 在更换付款方式时会将结果未明的 KPay 付款标记为待对账，并改善了取消付款或退款后的恢复处理。

### 2026-11-13 · X1 HQ 插件 v0.8.11–v0.8.18

使用助理[同时编辑多个菜单项目](../mcp/capabilities.md)时，可按项目编号区分同名项目。批准前，请核对各店铺价格和套餐群组的单独定价。

### 2026-11-12 · App Store 版 POS v1.8.7

修复了结账时漏打厨房单、配料翻页时漏项，以及分配餐桌时未按设置免收服务费的问题。[八达通 V3 配对](../functions/configure-payment-devices.md)错误更容易辨认，[上传日志](../client/info.md)后也会显示完成状态。

### 2026-11-06 · App Store 版 POS v1.8.6 和 HQ 指南更新

- 收据、项目清单和外卖打印可分别设置[自动额外打印份数](../client/settings.md)。`店存联` 有独立标题，省略商品明细。堂食和外卖的厨房单现采用相同版式。
- 使用新加坡元（SGD）且已完成配置的店铺可使用 FOMO Pay。付款恢复、移台和打印队列处理也有改进。
- 使用 HQ 的[批量编辑](../hq/menu-catalog/batch-edit-menu-items.md)时，可在应用更改前核对所选店铺的价格、供应状态、打印机分配和共享商品资料。

### 2026-11-03 · HQ 线上点餐和付款

- 为当地支持的每种付款方式[选择付款服务商](../hq/online-ordering/general-settings.md)。指南涵盖 Global Payments EFT Pay、Aigens 和 QFPay。
- 品牌管理员可将 [Keeta 共享凭据](../hq/online-ordering/third-party-platforms.md)与店铺设置分开管理。重新同步前，请先在 [API 日志](../hq/logs.md)中核对店铺的菜单同步结果。

## 2026 年 10 月

### 2026-10-25 · HQ 指南更新

[工作区邀请指南](../hq/organization.md)说明何时应为受邀成员指定业务范围，何时应授予整个工作区的访问权限。

### 2026-10-21 · X1 HQ 插件 v0.8.8–v0.8.10

如果直接连接仍使用旧地址，请[重新连接 X1 HQ](../mcp/connect-ai-assistant.md)。添加打印机时，请先确认助理支持哪些设置。

### 2026-10-20 · App Store 版 POS v1.8.5

- 在 iPad 上激活前，可先核对所选店铺和设备。线上订单现在也能导入未在 POS 菜单中显示的配料。
- [设置打印机](../functions/manage-printers.md)时会过滤掉不支持的 Epson 型号，并保留已确认未发送的打印任务。可调整标签的水平和垂直位置，再试印检查边框。

### 2026-10-12 · App Store 版 POS v1.8.4

已启用此功能的店铺可[使用 X1 HQ 提供的配对码配对设备](../hq/marketplace/my-subscriptions.md)，也可使用 X1 HQ 登录。已有 Caterlord HQ 账户的用户仍可按原方式登录。

### 2026-10-06 · HQ 订位管理指南更新

[设置订位](../hq/store-settings/reservations.md)并发布订位页面后，请先以顾客身份核对可选时段，再分享链接。

### 2026-10-03 · HQ 仪表板指南更新

可[比较 28 天或 12 个月的销售趋势](../hq/dashboard.md)，也可比较连续四周中同一星期几（如每周一）的销售情况。

### 2026-10-02 · App Store 版 POS v1.8.3 和助理指南更新

- 改进了设备注册、订阅检查，以及连接中断后的订单恢复和同步。
- [助理设置指南](../mcp/connect-ai-assistant.md)列出了新的 X1 连接地址。旧连接失效时，请[重新连接助理](../mcp/troubleshooting.md)。

## 2026 年 9 月

### 2026-09-30 · X1 HQ 插件 v0.8.7

使用助理预览[设备设置](../hq/integrations/device-settings.md)时，可逐一核对厨房打印机、厨房显示屏和标签打印机。

### 2026-09-23 · HQ 洞察指南更新

可在同一日期范围内[比较最多四种商品](../hq/insights.md)，或比较同一种商品在最多四家店铺的销售情况。按下单小时和星期几查看销售额，并与上一时段比较。

### 2026-09-22 · X1 HQ 插件 v0.8.1–v0.8.6

可请助理[按分类或项目列出销售明细](../mcp/capabilities.md)。批量修改菜单时，请一并核对价格和口味群组的关联，再批准更改。

### 2026-09-17 · HQ 服务费指南更新

品牌可设置[外带桌位免收服务费](../hq/pos-settings/tax-and-surcharge.md)。收银机同步后，请核对一张尚未完成的外带订单。已完成的订单保留原有服务费。

### 2026-09-16 · App Store 版 POS v1.8.2

修正了更改数量或取消订单后的原料库存计算错误。[选择配料的提示](../client/sales-flow.md)不再反复弹出导致操作无法继续。本地更改与重试同时发生时，同步也更可靠。

### 2026-09-16 · HQ 菜单和订阅

更新后的[商品图片](../hq/menu-catalog/menu-items.md)会出现在线上菜单中。新增商品时，默认商品类型取自所属分类。查看[市集订阅](../hq/marketplace/my-subscriptions.md)时，请核对所选品牌。

### 2026-09-10 · X1 HQ 插件 v0.8.0

可请助理预览[推广活动](../hq/menu-catalog/promotions.md)或店铺的[餐桌和平面图](../hq/store-settings/tables-and-floorplan.md)更改。批准前请核对受影响的店铺。

### 2026-09-09 · App Store 版 POS v1.8.1

付款期间更改或重新加载订单明细时，[结账](../client/checkout-and-payments.md)过程更稳定。

### 2026-09-07 · POS 标签打印指南更新

[按标签纸设置标签尺寸和间距](../client/settings.md)，再用兼容的 203 dpi TSPL 网络打印机试印边框。缩小字号前，请先检查文字换行情况。

### 2026-09-06 · X1 HQ 插件 v0.7.1

批准导入菜单前，请先[核对要导入的商品、价格和口味](../mcp/capabilities.md)。发布线上点餐菜单和图片前，请[核对目标店铺和更改内容](../mcp/safe-use.md)。

## 2026 年 8 月

### 2026-08-09（POS v1.8.0 与 HQ 公开商户后台对齐）

- `报表`：补充 v1.8.0 仪表板卡片、柱状图与环形图、图表数值查看，以及 `DETAILS` 明细表。
- `设备` 和 `管理打印机`：将打印队列分页对齐为 `队列`、`历史` 和 `需要处理`；补充打印预览、缩放／平移、安全重试、重复打印风险提示、`标记为已打印`、`取消` 及任务详情。
- `付款方式`：补充 `猛兽模式` 每批最多 100 行，以及整批验证失败时不会建立部分资料的说明。
- `菜单项目`：补充每家门店的 `外带附加费` 和可展开的 `其他设置`。
- `智能分类`、`线上分类` 和 `线上菜单`：补充 `已发布`、`公开显示`、`显示未发布`、`显示于 ODO`，以及新门店映射的默认发布状态。
- `第三方平台`：补充 Foodpanda 的商户优先表单、可搜寻 ID 选择器、`无法使用的 ID（{id}）`、项目选择器、保存后同步要求，以及手动 `菜单同步`。
- `折扣`：补充标准 `折扣：百分比` 保留价格倍率和 `套用到商品层级` 行为。
- 改善了 PAX 拆分付款和更改订单后重新核对整单折扣的处理。[结账前请核对总额](../client/checkout-and-payments.md)。

## 2026 年 7 月

### 2026-07-29 · POS v1.7.21（App Store）

改善了 iPad 加载图片、同步数据和重新连接网络时的稳定性。

### 2026-07-27 · POS v1.7.20（App Store）

Android 和 iPad 可搜索支持的 Epson ePOS 和 StarIO10 网络打印机。补纸、合上机盖或重新连接后，请[检查打印队列](../functions/manage-printers.md)。如果结果不明，重试前先确认单据是否已打印。

### 2026-07-19（POS v1.7.19 与 HQ 正式环境对齐）

- `设置`：补充 `付款后保留餐台`、已付款订单查看与调整、余额结清，以及 `释放餐台`。
- `报表`：补充 `14. 整单取消报表`，包括操作人员、取消原因、项目明细和原项目总额查看。
- `加购项` 和 `套餐群组`：补充新的 `使用此群组的菜品` 页签，以及检查或更改父菜品连结的关联操作。
- `促销`：补充 `保存并继续`、`保存并关闭`，以及规则编辑器会记住上次保存操作的行为。
- `第三方平台`：补充恢复的 `MeiTuan` Webhook 字段，包括 `API URL`、`Shop ID`、机密 Token 字段和 `Token 到期日期/时间`。

### 2026-07-17 · POS v1.7.18

[整单取消报表](../client/reports.md)列出操作员、作废原因、项目和原始总额。收据打印失败时，厨房单仍可打印。

## 2026 年 6 月

### 2026-06-29 · HQ 订位和套餐

可按店铺[授予或撤销 X1 Floor 权限](../hq/store-settings/reservations.md)。在[菜单项目](../hq/menu-catalog/menu-items.md)选择哪些项目可加入套餐。[套餐群组](../hq/menu-catalog/meal-sets.md)会显示必选项目和渠道、阻止循环关联，并在移除已关联项目的群组前发出提示。

### 2026-06-23 · POS v1.7.17

店铺可[在付款后保留堂食餐桌](../client/settings.md)，等客人离开后再释放餐桌。已启用订位的店铺可[在 POS 查看订位](../client/reservations.md)。此版本还修正了手动输入百分比折扣的计算。

### 2026-06-14 · 订位指南更新

[HQ 订位指南](../hq/store-settings/reservations.md)涵盖顾客更改订位、取消规则、订位记录和报表。[POS 指南](../client/reservations.md)介绍如何记录客人到达、入座和未到场的情况。

### 2026-06-10（HQ 商户后台文档更新）

- `仪表板`：补充空工作区 onboarding 提示、引导式设置、当前指标卡、日期控件，以及仪表板表现区块。
- `Insights`：新增 HQ 指南，说明跨店铺发现、预设筛选、日期比较、图表 drilldown 和表格查看。
- `报表`、`销售报表` 和 `营运报表`：补充当前报表导航、导出动作、销售趋势视图、付款／桌号／堂食及外卖分析、出勤和员工成本效率。
- `智能分类`、`工作区管理` 和 `HQ 用户手册`：将智能分类管理、工作区／成员指引、onboarding 顺序和侧边栏结构，对齐已部署的商户 HQ。
- 新增或替换 HQ 截图，涵盖空工作区 onboarding、引导式工作区设置、`Insights`、`智能分类`、`销售报表` 和 `营运报表`。

## 2026 年 5 月

### 2026-05-27 · POS v1.7.16 和 HQ 指南更新 {/* #2026-05-27v1716-pos-重新发布hq-修复和-hq-agent-复查 */}

- `设置` 和 `功能与特性地图`：补充模板字体设定现在包含 `八达通增值单` 和 `入账 / 出账单`，这些单据可按已保存的字号设定输出。
- `连接 AI 助理`：将 ChatGPT 设置示例与 HQ Agent 提交资料中的 `X1 HQ Agent` app 名称对齐。
- 首次同步更快，结账、作废和转台更稳定。打印机超时后也更容易恢复打印。

### 2026-05-21（v1.7.16 POS 与 HQ 对齐）

- `销售流程`：补充加入商品后当前的口味/套餐提示行为。
- `菜单项目`：补充 `POS 自动显示口味组别`、`商品关联`，以及在 `管理关联` 检查口味组别与套餐组别的说明。
- `加购项` 和 `套餐群组`：补充 `显示最近已移除`、24 小时还原范围、已移除行只显示还原动作，以及同名群组会阻止还原的说明。
- `菜单分类`、`智能分类`、`菜单项目`、`POS Menus`、`付款方式`、`税项及附加费` 和 `桌位与区域`：补充最近移除还原流程、24 小时显示范围、已移除行只显示还原动作，以及还原前的后端验证。
- `管理打印机`、`设置`、`疑难排解` 和 `功能与特性地图`：补充打印队列重试详情、自动重试状态，以及 `自动重印时显示「自动重印」标签`。
- `店铺资料`：补充收据标志打印类型可套用到 `ODO 配对纸`。

### 2026-05-19 · POS v1.7.15

打开订单时会从项目列表顶部显示。切换订单或调整面板大小时，列表不会再变成空白或显示不全。

### 2026-05-17 · 新增订位指南

使用 [HQ 订位看板](../hq/store-settings/reservations.md)管理订位，并在接待处通过 [POS 列表](../client/reservations.md)查看当天的订位。

### 2026-05-11 · POS v1.7.14 和 HQ 日志

打印机离线时，系统会暂停自动重试。再次打印前，请先[查看重试详情](../functions/manage-printers.md)。新增的 HQ 指南介绍如何[查找收银机上传的日志](../hq/logs.md)。

### 2026-05-09（v1.7.13 POS 重新发布）

- `配置输入设备`：补充条码/二维码扫描器的扫描输入来源选择，包括 `相机`、`USB / 蓝牙`、`测试 USB/蓝牙扫描器` 和 `启用相机备用`。
- `设备` 和 `功能与特性地图`：把扫描输入来源选择加入 `输入设备` 范围。

### 2026-05-06（v1.7.13 POS 对齐）

- `设备`：补充设备警示标记、打印失败任务数量、`需要设置`、HQ 管理打印机的 `HQ` 标记，以及 `尚未配置` 打印机行。
- `管理打印机`：新增 HQ 管理打印机设置流程，并说明打印队列错误任务会触发打印机警示标记，直到 `Error` 队列清空。
- `我的订阅` 和 `首次初始化`：说明 POS 设备名称现在会在启用/验证订阅时记录，并说明删除 POS 店铺配置前会释放相关 X1 POS 订阅席位。
- `功能与特性地图`：把设备警示标记和 HQ 管理打印机设置状态加入 `设备` 范围。

### 2026-05-04（HQ X1 POS 订阅席位）

- `我的订阅`：补充 `X1 产品` 分页、X1 POS 席位数量、已占用／可用席位状态、缩短设备 ID fallback，以及替换平板使用的 `释放设备` 操作。
- `我的订阅`：说明释放 POS 设备席位不会取消订阅；它只会清除旧设备，让替换平板可以注册。
- `我的订阅`：保留 `市集` 分页中的市集订阅检查和取消订阅指引。

### 2026-05-01（v1.7.12 POS 对齐）

- `管理打印机` 和 `设备`：补充打印机编辑窗口中的高级打印机输出设置，包括 `打印缩放 (%)`、走纸行数控制，以及针式打印密度/颜色选项。
- `设置`：说明 `自动打印收据` 只控制收据打印。付款方式已设置为开钱箱时，即使收据自动打印关闭，结账后钱箱仍会打开。
- `功能与模块索引`：更新 `设备` 范围，加入高级打印机输出设置。

## 2026 年 4 月

### 2026-04-29（v1.7.11 POS 对齐）

- `设置`：补充 `打印` -> `模板` -> `标签` -> `启用自适应文字大小`，用于较长标签品项／配料名称。
- `配置付款设备` 和 `设备`：补充 Octopus V3 Reader `设备编号` 栏位和保存要求。
- 新增功能指南：订单功能菜单中的 `八达通结算`。
- `销售流程` 和 `功能与模块索引`：将 `八达通结算` 加入订单功能说明。

### 2026-04-25（HQ POS 使用者批量建立和工作区存取）

- `POS Users`：补充在同一个 `New POS User` 窗口使用 `Beast Mode` 建立多个 POS 使用者的说明，包括每行栏位，以及共用 `User Groups`、`Shop`、登入方式和状态设定。
- `Workspace Administration`：补充 `Workspace admin` 存取状态说明，并说明工作区管理员即使没有直接公司、品牌或店铺分配，也已拥有当前工作区的存取权限。

### 2026-04-23 · POS v1.7.10

更多操作会根据员工群组权限决定是否需要授权，包括折扣、作废和转台。[了解何时需要经理授权](../getting-started/roles-and-permissions.md)。KPay 付款被拒时会显示更详细的原因。

### 2026-04-23（HQ 品牌和菜单项目流程调整）

- `Workspace Administration` 和 `Brand, Shop, and Channel Scope`：补充品牌记录可包含收据品牌资料，例如打印收据使用的标志。
- `Menu Items`：补充抽屉标题中的当前记录信息、`Skip to Next` / `Update & Next` 会保留当前分页的流程，以及各店铺启用状态相关的店铺设定文字。

### 2026-04-22 · 新增 AI 助理指南

[连接助理](../mcp/connect-ai-assistant.md)后，可[比较销售数据或导入菜单](../mcp/capabilities.md)，并在批准前[核对建议更改](../mcp/safe-use.md)。

### 2026-04-19 · HQ/POS 权限调整

查看[员工群组权限](../hq/pos-settings/pos-users.md)和[员工授权提示](../getting-started/roles-and-permissions.md)，了解哪些操作需要另一位员工授权。编辑项目或分类时，也可直接[创建按钮样式](../hq/menu-catalog/button-styles.md)。

### 2026-04-18（HQ 猛兽模式批量建立）

- `Categories`：补充 `Category Code`、分类 `Shop Settings`，以及用共用设定一次建立多个分类的 `猛兽模式` 说明。
- `Smart Categories`：补充用共用设定一次建立多个智能分类的 `猛兽模式` 说明。
- `Payment Methods`：补充以 `Code` 和 `Name` 一次建立多个付款方式的 `猛兽模式` 说明。
- `Departments`：补充 `Departments`、`Sub-Departments` 和 `Revenue Centers` 以 `Code`、`Name`、`Description` 批量建立的说明。
- `Reasons`：补充以 `Reason Code` 和 `Description` 一次建立多个原因的 `猛兽模式` 说明。
- `Device Settings`：补充以 `Printer Name` 一次建立多个打印机/KDS 记录的 `猛兽模式` 说明。
- `Online Categories`：补充以 `Name` 和 `Name Alt` 一次建立多个线上分类的 `猛兽模式` 说明。
- `Menu Items`：补充复制动作、深度复制行为、`猛兽模式` 多行复制、共用目标分类／部门，以及重复 `Item Code` 检查说明。
- 复制[口味群组](../hq/menu-catalog/modifiers.md)时，可一并复制已关联的项目和各店铺价格。
- 复制[套餐群组](../hq/menu-catalog/meal-sets.md)时，可一并复制已关联的项目和各店铺价格。
- 复制窗口中的闪电图标表示已启用 `猛兽模式`。

### 2026-04-17（HQ 导航与帐单调整）

- `市集与帐单`：将 HQ 文档章节名称调整为与后台侧边栏一致。
- `My Subscriptions`：将进入路径更新为顶层 `My Subscriptions` 侧边栏项目。
- `Billing`：将进入路径更新为顶层 `Billing` 侧边栏项目，并补充自订线下合约帐单说明。
- `Billing`：移除免费／推广方案说法，改为说明 `Custom Contract` 与 `Offline Contract`。
- `Promotions` 与 `Discounts`：将文档中的进入路径由 `Menu Management` 更新为 `POS Settings`。

### 2026-04-14 · POS v1.7.9 · 交易记录

经理可在[设置](../client/settings.md)调整 `本机交易保留天数`。[日结](../client/end-of-day.md)后，POS 可从这台设备清除超过期限的已结业日交易，未结订单不受影响。详见[数据保留和存储](../reference/data-retention-and-storage.md)。点餐时不再显示已停用的配料群组。

### 2026-04-13 · POS v1.7.8

厨房单会使用所选的打印名称，线上点餐链接会按店铺设置显示。修复了 KPay 付款问题，并改善发票上的 KPay 信息显示。

### 2026-04-12（HQ Marketplace 与渠道设置检查）

- `Online Ordering`：重写 `General Settings`，使其符合当前门店列表与 `Shop Settings` 工作流。
- `Online Ordering`：新增 `3rd Party Platforms` 页面，用于门店级平台订阅与设置。
- `Online Ordering`：重写 `Channel Settings`，使其符合新的 `By Category`、`By Shop` 与 `By Channel` 矩阵视图。
- `Online Ordering`：将 `Categories and Items`、`Call to Action`、`Menus and Combinations` 与 `UI Translations` 改写为当前 HQ 任务／设置参考格式。
- `Marketplace`：更新 `Marketplace` 与 `My Subscriptions` 指引，补充平台订阅及其对后续设置的影响。
- 新增 HQ 的 `Channel Settings` 矩阵视图与 `3rd Party Platforms` 门店页面截图。

### 2026-04-10 · HQ 指南和语言选项

[HQ 手册](../hq/overview.md)新增设置和店铺运营指南。可选择英文或适用于香港、台湾、中国大陆和新加坡的中文版本。

### 2026-04-02 · POS v1.7.7 · 收据和日结 {/* #2026-04-02v177-对齐 */}

- `Settings`：补充 `Printing` -> `Setting` -> `Auto Print Receipt`。
- `Settings`：补充 `Report` -> `Daily Report Sections`、`Show advanced sections`，以及相关的日结报表内容控制。
- `Day-end`（`client` 和 `functions`）：说明打印的日结内容遵循 `Report` 设置。
- `Function and Feature Map`：更新 `Settings` 范围，纳入收据自动打印和可配置的日结报表区块。
- 手动输入价格时，可用 `±` 切换正负数。

## 2026 年 3 月

### 2026-03-25 · POS 终端模式指南更新 {/* #2026-03-25issue-82-设置模式指引 */}

- `Settings`：补充在 `Restaurant` 与 `Quick Order` 终端模式之间切换的操作说明，并包含控制“先选桌”与“直接点单”流程的相关 `General` 设置。
- `Function and Feature Map`：更新 `Settings` 范围，纳入终端模式与快速点餐相关的通用开关。

### 2026-03-24 · POS v1.7.6 · 外卖联系信息 {/* #2026-03-24v176-对齐 */}

- `Sales Flow`：在功能菜单中补充外卖 `Order Contact` 的可用性，并说明已保存的联系人信息会显示在外卖订单标题下。
- 新功能页：`Order Contact`，用于在外卖订单中保存客户 `Name` 和 `Phone`。
- `Settings`：补充 `Printing` -> `Setting` 中 `Show Order Contact On Receipt` 与 `Show Order Contact On Kitchen Output` 的开关，以及收据模板字体设置中的 `Customer Contact` 行。
- `Function and Feature Map`：更新点餐与设置范围，纳入外卖联系人采集与打印控制。

### 2026-03-15 · POS v1.7.5 · 对话框布局 {/* #2026-03-15v175-复查 */}

修复了弹窗间距和标题对齐问题。选择功能的步骤保持不变。

### 2026-03-13 · POS v1.7.4 · 订单和付款备注 {/* #2026-03-13v174-对齐 */}

- `Sales Flow`：记录分页式 `Select Function` 行为，新增 `Order Remark`，并说明已保存的订单备注在哪里可以编辑。
- `Checkout and Payments`：记录从 `More` 打开分页式 `Payment Methods` 的选择流程，以及当前 `Payment Remark` / `Deposit Remark` 的输入入口。
- 功能菜单指南（`Apply Discount`、`Apply Service Charge`、`Member Login`、`Split or Merge Transaction`、`To Dine-In or To Takeaway`、`Void vs Return`、`Refunds and Voids`）：更新进入步骤，使其符合分页式 `Select Function` 对话框。
- `Change Table`：记录选择器对话框在 `Table List` 和 `Floor Plan` 之间的切换，以及 `Show Split` / `Hide Split` 行为。
- `Function and Feature Map`：更新点餐与结账范围，涵盖选择器分页与备注流程。

### 2026-03-10 · POS v1.7.3 · 设置和备份 {/* #2026-03-10v173-对齐 */}

- `Settings`：扩展以覆盖当前区块布局（`General`、`Operation`、`System`、`Printing`、`Third Party Platform`、`ODO`、`Report`）、从备份还原流程、`Printing` -> `Template` 中的打印语言覆盖，以及已映射/已启用的筛选行为。
- `Function and Feature Map`：更新 `Settings` 范围，纳入还原操作、打印语言覆盖、仅显示已启用的集成列表，以及仅显示已映射的 ODO 通路映射列表。

### 2026-03-06 · POS v1.7.2 · 现金四舍五入 {/* #2026-03-06v172-对齐 */}

- `Settings`：补充 `System` -> `Number` 中 `Rounding Method`、`Decimal Places` 和 `Round For Cash Only` 的说明。
- `Checkout and Payments`：说明仅现金四舍五入的行为，以及结账变更过程中 `Rounding` 总额应实时更新。
- `Payment Errors and Retry`：说明通过返回或导航离开结账时桌台的预期解锁行为，并补充仅现金四舍五入规则的背景。

### 2026-03-05 · POS v1.7.1 · 语言选项 {/* #2026-03-05v171-对齐 */}

- `Settings`：记录重新设计的语言配置布局和任务流程。
- `Access and Navigation` + `Sign In`：补充登录时快速切换语言的说明。
- `Sales Flow`：说明品项名称会跟随所选语言，以及品项映射（`Main` / `Alt`）。
- `Function and Feature Map` + `Terminology`：补充语言/品项映射/快速切换参考。

### 2026-03-05 · POS v1.7.0 · Linkly 和拆分付款 {/* #2026-03-05v170-对齐 */}

- `Configure Payment Devices`：新增 `Linkly EFTPOS Terminal` 设置流程（配对与保存检查清单）。
- `Devices`：说明 `Payments` 标签页包含 Linkly EFTPOS 终端设置。
- `Checkout and Payments`：说明即使有未送出的行，`Split By Item` 也可以继续。
- `Payment Errors and Retry`：新增 EFTPOS 终端处理说明（重试前先等待终端/POS 结果）。
- `Info`：说明日志导出在可用时包含 Octopus 日志。

## 2026 年 2 月

### 2026-02-27 · 数据保留指南 {/* #2026-02-27新增数据保留指南 */}

- 新增参考页面：`Data Retention and Storage`，说明本地日志、媒体缓存、本地数据库保留以及支持上传。
- `Info`、`Troubleshooting` 和 `Function and Feature Map` 现在都会链接到保留指南，方便快速查找政策。

### 2026-02-27 · POS v1.6.6 · 餐桌视图和日志 {/* #2026-02-27v166-对齐 */}

- `Sales Flow`：补充桌台页面上的 `Floor Plan`/`Table List` 切换行为。
- `Info`：更新日志流程，以匹配当前应用的 `Export`、`Upload` 和 `Remove` 已选日志文件操作。
- `Info`：说明本地导出与云端上传的支持路径预期。

### 2026-02-22 · POS v1.6.5 · 初始设置和日结 {/* #2026-02-22v165-对齐 */}

- `First-Time Initialization`：说明在设置过程中选择的语言会立即生效，且设置文字会本地化。
- `Day-end`（`client` 和 `functions`）：说明所选日期的处理行为，以及已结账日期会被阻止重复日结。
- `Troubleshooting`：新增 `Day-end has already been processed for the selected day` 的说明。

### 2026-02-21 · POS v1.6.4

修复了快速更改订单时的项目显示、点按平面图餐桌时的反馈，以及批量更改后库存列表未刷新的问题。

### 2026-02-21（英文草稿刷新）

- 新增入门指南：`Quick Start (15 mins)`
- 新增 SOP 页面：`Daily Operations`
- 新增完整功能索引：`Function and Feature Map`
- 新增版本跟踪页面
- 初始化流程更新为 7 步，并加入语言选择
- 初始化后的订单数据同步流程
- 故障排查改写为决策式指引
- 退货/作废和日结页面现在包含 `Do / Don't` 规则
- 角色/权限指引改写为更贴近操作的收银员 vs 经理边界
- 截图映射已与最新提供的截图对齐
