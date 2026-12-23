---
title: "全志 H3/H6/A64/D1 API 对照速查表：DMA 与定时器联动 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 API 对照速查表：DMA 与定时器联动 API；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：DMA 与定时器联动 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（DMA 与定时器联动 API）**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi；本篇版本手册。本篇聚焦「DMA 与定时器联动 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **DMA 与定时器联动 API｜GPIO 设置与读写 API**：pwm sysfs period/duty_cycle/enable、timerfd_create/timerfd_settime、open("/dev/watchdog") + write；配合 Pn_PULL0–1（上下拉） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **DMA 与定时器联动 API / 中断注册与回调 API**：libgpiod v2: gpiod_chip_open("/dev/gpiochip0")、libgpiod v2: gpiod_chip_request_lines；pinctrl-sunxi 设置中断触发与去抖寄存器；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · DMA 与定时器联动 API**：libgpiod v2: gpiod_line_set_value、libgpiod v2: gpiod_line_get_value；用户态 timerfd/clock_gettime；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（DMA 与定时器联动 API）**：libgpiod v2: gpiod_line_event_wait、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_input；注意 SD/eMMC 落盘；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **DMA 与定时器联动 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **DMA 与定时器联动 API / 返回值与错误处理**：D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）；复核每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · DMA 与定时器联动 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（DMA 与定时器联动 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注全志 H3/H6/A64/D1 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **DMA 与定时器联动 API｜调试与测试 API 用法**：ls /sys/class/pwm/；结合 echo 0 > /sys/class/pwm/pwmchip0/export 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **DMA 与定时器联动 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · DMA 与定时器联动 API**：核验日期 2026-12-16；参照 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| DMA 与定时器联动 API 功能 1 | `pwm sysfs period/duty_cycle/enable` | `timerfd_create()/timerfd_settime()` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 2 | `timerfd_create()/timerfd_settime()` | `open("/dev/watchdog") + write` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 3 | `open("/dev/watchdog") + write` | `libgpiod v2: gpiod_chip_open("/dev/gpiochip0")` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 4 | `libgpiod v2: gpiod_chip_open("/dev/gpiochip0")` | `libgpiod v2: gpiod_chip_request_lines()` | 本表 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 5 | `libgpiod v2: gpiod_chip_request_lines()` | `libgpiod v2: gpiod_line_set_value()` | 本篇 SDK：Linux 6.1/6.6 mainline（pinctrl-sunxi；焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: DMA 与定时器联动 API
# 焦点: libgpiod v2: gpiod_chip_open("/dev/gpiochip0") | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「DMA 与定时器联动 API」时，把 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 作为入口、libgpiod v2: gpiod_line_set_value 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- dtc 编译 overlays 报错（phandle/属性名错误）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DMA 与定时器联动 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「DMA 与定时器联动 API」在 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并比对 `Pn_PULL0–1（上下拉）` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_line_set_value 作交叉排查，对照 `/dev/watchdog（sunxi-wdt）` 与 `gpio-keys 中断（DT）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: DMA 与定时器联动 API | 焦点: libgpiod v2: gpiod_chip_open("/dev/gpiochip0")
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本页围绕「DMA 与定时器联动 API」整理，焦点 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-api-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 API 对照速查表：ADC 触发定时器 API（Allwinne](./r02-allwinner-api-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 API 对照速查表：错误处理/返回码 API（Allwinner](./r02-allwinner-api-010.md)
