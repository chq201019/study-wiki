---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——时钟树与延时迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-015）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：时钟树与延时迁移；适用 ESP32-S3 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/gpio"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / ESP32-S3 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——时钟树与延时迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：ESP32-S3 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-015

## 适用范围与版本

- 适用型号：ESP32-S3 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/测试（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台 / 迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本表围绕「时钟树与延时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台**：源 GPIO 模型 RTC_GPIO_OUT/ENABLE/STATUS；目标 GPIO 模型 sysfs /sys/class/gpio（已弃用）；源中断：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；目标中断：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台）**：源引脚条件 GPIO33–GPIO37（Octal PSRAM 模组占用），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 物理 11/13：GPIO17/GPIO27，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜GPIO 初始化改写**：把源侧 esp_deep_sleep_start() 改写为目标侧 Python gpiod / gpiozero（lgpio backend），并且按 sysfs /sys/class/gpio（已弃用） 设置方向/上下拉/复用；目标侧 I2C 引脚 GPIO2/3 板载 1.8k 上拉
5. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台 / 中断与回调改写**：源运用 LP_GPIO 唤醒中断，目标运用 RP1 IRQ（Pi 5）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器 watchdog 设备 /dev/watchdog；将源寄存器 LP_TIMER 相关寄存器（按 TRM） 与目标 clock_gettime(CLOCK_MONOTONIC) 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台）**：源低功耗 Deep-sleep 可用 RTC 内存保存状态；目标低功耗 可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建改写**：目标构建命令 dtc -I fs -O dts /proc/device-tree > board.dts；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 esptool.py --chip esp32s3 read_mac）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cat /sys/kernel/debug/gpio 的构建与烧录记录。
11. **易错边界与回滚（从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜来源与核验**：核验日期 2026-12-16；源平台参照 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台参照 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | RTC_GPIO_OUT/ENABLE/STATUS | sysfs /sys/class/gpio（已弃用） | 按 时钟树与延时迁移 改写并回归复验；R02-015 目标 树莓派 3/4/5/Zero |
| 中断与回调 | LP_GPIO 唤醒中断 | RP1 IRQ（Pi 5） | 按 时钟树与延时迁移 改写并回归测试；R02-015 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | LP_TIMER 相关寄存器（按 TRM） | clock_gettime(CLOCK_MONOTONIC) | 按 时钟树与延时迁移 改写并回归测试；R02-015 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | LP_AON 相关寄存器（按 TRM） | /sys/class/gpio（已弃用，改用 libgpiod） | 按 时钟树与延时迁移 改写并回归复验；R02-015 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | esptool.py --chip esp32s3 read_mac | dtc -I fs -O dts /proc/device-tree > board.dts | 按 时钟树与延时迁移 改写并回归复验；R02-015 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · ESP32-S3 → 树莓派 3/4/5/Zero · R02-015 | 主题: 时钟树与延时迁移
# 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「时钟树与延时迁移」，先在实板或仿真中测试 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD），再对照 物理 12：GPIO18（PWM0/时钟） 与下方表格完成设定复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 复现边界：R02-015 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 RTC_GPIO_OUT/ENABLE/STATUS / esp_deep_sleep_start() 改为目标侧 sysfs /sys/class/gpio（已弃用） / Python gpiod / gpiozero（lgpio backend），并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 LP_GPIO 唤醒中断 到 RP1 IRQ（Pi 5）、LP_TIMER 相关寄存器（按 TRM） 到 clock_gettime(CLOCK_MONOTONIC)，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/gpio（已弃用，改用 libgpiod） 设定低功耗与唤醒，按 dtc -I fs -O dts /proc/device-tree > board.dts 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-015）

- 任务 A（ESP32-S3 → 树莓派 3/4/5/Zero）：围绕「时钟树与延时迁移」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）` 的读回值。
- 任务 B：以 物理 12：GPIO18（PWM0/时钟） 作交叉查验，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录 R02-015 实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-015｜核验人/日期：______。

```bash
# R02-015 复核命令单 | 树莓派 3/4/5/Zero | ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: 时钟树与延时迁移 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
echo 'verify R02-015 done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本篇围绕「时钟树与延时迁移」整理，焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-001（同系列同表型）](./r02-rpi-porting-001.md)
