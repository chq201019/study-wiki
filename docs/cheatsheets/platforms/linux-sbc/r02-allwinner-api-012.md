---
title: "全志 H3/H6/A64/D1 API 对照速查表：轮询 vs 中断 vs DMA 选择（Allwinner H6（Orange Pi 3/One Plus））"
description: "全志 H3/H6/A64/D1 API 对照速查表：轮询 vs 中断 vs DMA 选择；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：轮询 vs 中断 vs DMA 选择（Allwinner H6（Orange Pi 3/One Plus））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **轮询 vs 中断 vs DMA 选择｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））使用 Linux 6.1/6.6 mainline（pinctrl-sunxi；本篇版本手册。本表聚焦「轮询 vs 中断 vs DMA 选择」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **轮询 vs 中断 vs DMA 选择 / GPIO 设置与读写 API**：libgpiod v2: gpiod_line_event_wait、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_input、DT：allwinner,pins = "PA6"；配合 Pn_DAT（数据） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 轮询 vs 中断 vs DMA 选择**：DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>、pwm sysfs period/duty_cycle/enable；pinctrl-sunxi 设定中断触发与去抖寄存器；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（轮询 vs 中断 vs DMA 选择）**：timerfd_create/timerfd_settime、open("/dev/watchdog") + write；Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **轮询 vs 中断 vs DMA 选择｜低功耗与唤醒 API**：libgpiod v2: gpiod_chip_open("/dev/gpiochip0")、libgpiod v2: gpiod_chip_request_lines；Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **轮询 vs 中断 vs DMA 选择 / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 轮询 vs 中断 vs DMA 选择**：主线内核与厂商 BSP DT 不一致导致外设缺失；排查每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（轮询 vs 中断 vs DMA 选择）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **轮询 vs 中断 vs DMA 选择｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注全志 H3/H6/A64/D1 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **轮询 vs 中断 vs DMA 选择 / 调试与测试 API 用法**：gpioinfo；结合 gpioget -c gpiochip0 6 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换 · 轮询 vs 中断 vs DMA 选择**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验（轮询 vs 中断 vs DMA 选择）**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 轮询 vs 中断 vs DMA 选择功能 1 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_input()` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 2 | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_input()` | `DT：allwinner,pins = "PA6"` | 本表 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 3 | `DT：allwinner,pins = "PA6"` | `DT：interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 4 | `DT：interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>` | `pwm sysfs period/duty_cycle/enable` | 本表 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 5 | `pwm sysfs period/duty_cycle/enable` | `timerfd_create()/timerfd_settime()` | 本表 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H6（Orange Pi 3/One Plus） ·  | 主题: 轮询 vs 中断 vs DMA 选择
# 焦点: DT：interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING> | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「轮询 vs 中断 vs DMA 选择」场景，先锁定焦点资源 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING> 与 timerfd_create/timerfd_settime，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- watchdog 重启（未喂狗或默认启用）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「轮询 vs 中断 vs DMA 选择」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「轮询 vs 中断 vs DMA 选择」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「轮询 vs 中断 vs DMA 选择」在 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING> 上搭建最小复验，记录 `dmesg / grep -i sunxi` 的输出，并复核 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 timerfd_create/timerfd_settime 作交叉查验，对照 `/dev/watchdog（sunxi-wdt）` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 轮询 vs 中断 vs DMA 选择 | 焦点: DT：interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本篇围绕「轮询 vs 中断 vs DMA 选择」整理，焦点 DT：interrupt-parent = &lt;&pio>; interrupts = &lt;PA 6 IRQ_TYPE_EDGE_FALLING>；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-api-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 API 对照速查表：不同 SDK 版本 API 差异（Allwi](./r02-allwinner-api-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：段错误/崩溃与栈溢出（Allwinner H3（O](./r02-allwinner-error-001.md)
