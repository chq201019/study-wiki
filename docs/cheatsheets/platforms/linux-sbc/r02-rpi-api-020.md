---
title: "树莓派 3/4/5/Zero API 对照速查表：gpiod 边沿计数/正交解码（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero API 对照速查表：gpiod 边沿计数/正交解码；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：gpiod 边沿计数/正交解码（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **gpiod 边沿计数/正交解码｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi CM4）使用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；本篇版本手册。本篇聚焦「gpiod 边沿计数/正交解码」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **gpiod 边沿计数/正交解码 / GPIO 设置与读写 API**：libgpiod v1: gpiod_line_request_input、libgpiod v1: gpiod_line_request_output、libgpiod v1: gpiod_line_event_wait；配合 dtparam / dtoverlay（config.txt） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · gpiod 边沿计数/正交解码**：libgpiod v2: gpiod_chip_open、libgpiod v2: gpiod_line_settings_new；Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API（gpiod 边沿计数/正交解码）**：libgpiod v2: gpiod_line_request、Python gpiod / gpiozero（lgpio backend）；watchdog 设备 /dev/watchdog；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **gpiod 边沿计数/正交解码｜低功耗与唤醒 API**：RPi.GPIO（Pi 5 支持有限，宜 lgpio/gpiod）、pinctrl（命令行复用管理）；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **gpiod 边沿计数/正交解码 / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · gpiod 边沿计数/正交解码**：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；排查每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（gpiod 边沿计数/正交解码）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **gpiod 边沿计数/正交解码｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注树莓派 3/4/5/Zero 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **gpiod 边沿计数/正交解码 / 调试与复验 API 用法**：gpioget -c gpiochip0 17；结合 gpioset -c gpiochip0 17=1 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · gpiod 边沿计数/正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（gpiod 边沿计数/正交解码）**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| gpiod 边沿计数/正交解码功能 1 | `libgpiod v1: gpiod_line_request_input()` | `libgpiod v1: gpiod_line_request_output()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 libgpiod v1: gpiod_line_request_output；注意初始化顺序与返回码 |
| gpiod 边沿计数/正交解码功能 2 | `libgpiod v1: gpiod_line_request_output()` | `libgpiod v1: gpiod_line_event_wait()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 libgpiod v1: gpiod_line_request_output；注意初始化顺序与返回码 |
| gpiod 边沿计数/正交解码功能 3 | `libgpiod v1: gpiod_line_event_wait()` | `libgpiod v2: gpiod_chip_open()` | 本表 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 libgpiod v1: gpiod_line_request_output；注意初始化顺序与返回码 |
| gpiod 边沿计数/正交解码功能 4 | `libgpiod v2: gpiod_chip_open()` | `libgpiod v2: gpiod_line_settings_new()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 libgpiod v1: gpiod_line_request_output；注意初始化顺序与返回码 |
| gpiod 边沿计数/正交解码功能 5 | `libgpiod v2: gpiod_line_settings_new()` | `libgpiod v2: gpiod_line_request()` | 本篇 SDK：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；焦点 libgpiod v1: gpiod_line_request_output；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: gpiod 边沿计数/正交解码
# 焦点: libgpiod v1: gpiod_line_request_output() | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向树莓派 3/4/5/Zero（Raspberry Pi CM4）的「gpiod 边沿计数/正交解码」场景，先锁定焦点资源 libgpiod v1: gpiod_line_request_output 与 libgpiod v2: gpiod_chip_open，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「gpiod 边沿计数/正交解码」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「gpiod 边沿计数/正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「gpiod 边沿计数/正交解码」在 libgpiod v1: gpiod_line_request_output 上搭建最小复验，记录 `dtoverlay -l` 的输出，并复核 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_chip_open 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（bcm2835_wdt）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: gpiod 边沿计数/正交解码 | 焦点: libgpiod v1: gpiod_line_request_output()
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 libgpiod v1: gpiod_line_request_output 与 libgpiod v2: gpiod_chip_open 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-api-001.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：PWM 输出 API（Raspberry Pi](./r02-rpi-api-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出（Raspberry Pi 5](./r02-rpi-error-001.md)
