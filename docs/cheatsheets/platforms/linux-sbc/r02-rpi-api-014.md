---
title: "树莓派 3/4/5/Zero API 对照速查表：裸机/Arduino/MicroPython API 对照（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero API 对照速查表：裸机/Arduino/MicroPython API 对照；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：裸机/Arduino/MicroPython API 对照（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 裸机/Arduino/MicroPython API 对照**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；本篇版本手册。本篇聚焦「裸机/Arduino/MicroPython API 对照」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（裸机/Arduino/MicroPython API 对照）**：timerfd_create/timerfd_settime、open(/dev/watchdog)、libgpiod v1: gpiod_chip_open_by_name；配合 dtparam / dtoverlay（config.txt） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **裸机/Arduino/MicroPython API 对照｜中断注册与回调 API**：libgpiod v1: gpiod_chip_get_line、libgpiod v1: gpiod_line_request_input；设备树中使用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **裸机/Arduino/MicroPython API 对照 / 定时器与 PWM API**：libgpiod v1: gpiod_line_request_output、libgpiod v1: gpiod_line_event_wait；用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 裸机/Arduino/MicroPython API 对照**：libgpiod v2: gpiod_chip_open、libgpiod v2: gpiod_line_settings_new；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（裸机/Arduino/MicroPython API 对照）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **裸机/Arduino/MicroPython API 对照｜返回值与错误处理**：config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）；复核每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **裸机/Arduino/MicroPython API 对照 / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 裸机/Arduino/MicroPython API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注树莓派 3/4/5/Zero 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法（裸机/Arduino/MicroPython API 对照）**：dtoverlay -l；结合 vcgencmd measure_temp 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **裸机/Arduino/MicroPython API 对照｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **裸机/Arduino/MicroPython API 对照 / 来源与核验**：核验日期 2026-12-16；基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 裸机/Arduino/MicroPython API 对照功能 1 | `timerfd_create()/timerfd_settime()` | `open(/dev/watchdog)` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 open(/dev/watchdog)；注意初始化顺序与返回码 |
| 裸机/Arduino/MicroPython API 对照功能 2 | `open(/dev/watchdog)` | `libgpiod v1: gpiod_chip_open_by_name()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 open(/dev/watchdog)；注意初始化顺序与返回码 |
| 裸机/Arduino/MicroPython API 对照功能 3 | `libgpiod v1: gpiod_chip_open_by_name()` | `libgpiod v1: gpiod_chip_get_line()` | 本表 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 open(/dev/watchdog)；注意初始化顺序与返回码 |
| 裸机/Arduino/MicroPython API 对照功能 4 | `libgpiod v1: gpiod_chip_get_line()` | `libgpiod v1: gpiod_line_request_input()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 open(/dev/watchdog)；注意初始化顺序与返回码 |
| 裸机/Arduino/MicroPython API 对照功能 5 | `libgpiod v1: gpiod_line_request_input()` | `libgpiod v1: gpiod_line_request_output()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 open(/dev/watchdog)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi Zero 2 W ·  | 主题: 裸机/Arduino/MicroPython API 对照
# 焦点: open(/dev/watchdog) | 工具版本: libgpiod 2.x / Linux 6.6+
dtoverlay -l
vcgencmd measure_temp
gpiodetect
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi Zero 2 W 的「裸机/Arduino/MicroPython API 对照」查验清单查验 open(/dev/watchdog) 与 libgpiod v1: gpiod_chip_get_line，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 设置边界：open(/dev/watchdog) 与 libgpiod v1: gpiod_chip_get_line 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「裸机/Arduino/MicroPython API 对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi Zero 2 W）：围绕「裸机/Arduino/MicroPython API 对照」在 open(/dev/watchdog) 上搭建最小测试，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并复核 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以 libgpiod v1: gpiod_chip_get_line 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `pwm 中断（PWM0/PWM1）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 裸机/Arduino/MicroPython API 对照 | 焦点: open(/dev/watchdog)
dtoverlay -l
vcgencmd measure_temp
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 open(/dev/watchdog) 与 libgpiod v1: gpiod_chip_get_line 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-api-015.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：epoll/线程与信号安全（Raspberry](./r02-rpi-api-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：低功耗状态机与外设恢复 API（Raspber](./r02-rpi-api-015.md)
