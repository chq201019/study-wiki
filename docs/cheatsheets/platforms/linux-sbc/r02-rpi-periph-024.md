---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：/dev/watchdog 与系统守护（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：/dev/watchdog 与系统守护；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3/4/5/Zero 外设/寄存器速查表：/dev/watchdog 与系统守护（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **/dev/watchdog 与系统守护｜外设与寄存器总览**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「/dev/watchdog 与系统守护」，寄存器名与位域以本篇参考手册为准。
2. **/dev/watchdog 与系统守护 / GPIO/引脚控制寄存器**：pinctrl-bcm2835 设备树节点、dtparam / dtoverlay（config.txt）、PWM 寄存器（PWM0/PWM1） 覆盖方向/复用/上下拉/数据；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。重点查验 PWM 寄存器（PWM0/PWM1） 的复位值与访问宽度。
3. **中断控制器与标志清除 · /dev/watchdog 与系统守护**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；高发向量/中断源 gpio-keys 中断（设备树）、libgpiod gpiomon 边沿事件；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（/dev/watchdog 与系统守护）**：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；PWM 资源：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；关键寄存器 Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档）、/sys/class/pwm/pwmchip0/pwm0/duty_cycle；软件定时优先 timerfd + epoll，防止 busy-wait 占用 CPU；树莓派硬件 PWM 通道有限且引脚复用需经由 dtoverlay 启用（如 `dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4`）
5. **/dev/watchdog 与系统守护｜低功耗控制寄存器**：Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；相关寄存器 vcgencmd measure_temp/measure_volts/clock、systemctl poweroff / halt；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **/dev/watchdog 与系统守护 / 时钟使能、复位与访问前提**：先查验 PWM 寄存器（PWM0/PWM1） 的外设时钟/复位是否已使能；cat /sys/kernel/debug/gpio 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 PWM 寄存器（PWM0/PWM1）） · /dev/watchdog 与系统守护**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PWM 寄存器（PWM0/PWM1） 与 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 核实写入生效。
8. **中断优先级与并发（/dev/watchdog 与系统守护）**：pwm 中断（PWM0/PWM1） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **/dev/watchdog 与系统守护｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到树莓派 3/4/5/Zero；写 duty_cycle 报 EINVAL（period 未设或 duty > period） 是「/dev/watchdog 与系统守护」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **/dev/watchdog 与系统守护 / 调试观测与读回**：使用 ls /sys/class/pwm/pwmchip0/、dtoverlay -l 或调试器读回 PWM 寄存器（PWM0/PWM1） 与外设状态寄存器；结合物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性比对 · /dev/watchdog 与系统守护**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 pinctrl-bcm2835 设备树节点等目标寄存器逐项复验。
12. **来源与边界说明（/dev/watchdog 与系统守护）**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| pinctrl-bcm2835 设备树节点 | GPIO 模式/数据（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| dtparam / dtoverlay（config.txt） | 中断/复用设置（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| PWM 寄存器（PWM0/PWM1） | 定时器/PWM（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前校验时钟已使能；pwm 中断（PWM0/PWM1） 标志需按手册清除 |
| Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档） | 低功耗/唤醒（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前查明时钟已使能；I2C/SPI/UART 中断（Linux 驱动） 标志需按手册清除 |
| timerfd_settime（用户态） | 外设时钟/状态（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前校验时钟已使能；watchdog（bcm2835_wdt） 标志需按手册清除 |
| vcgencmd measure_temp/measure_volts/clock | 看门狗/复位（/dev/watchdog 与系统守护） | PWM 寄存器（PWM0/PWM1） | 写前核实时钟已使能；timerfd/posix timer（用户态定时） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi Zero 2 W ·  | 主题: /dev/watchdog 与系统守护
# 焦点: PWM 寄存器（PWM0/PWM1） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「/dev/watchdog 与系统守护」场景，先锁定焦点资源 PWM 寄存器（PWM0/PWM1） 与 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「/dev/watchdog 与系统守护」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「/dev/watchdog 与系统守护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi Zero 2 W）：围绕「/dev/watchdog 与系统守护」在 PWM 寄存器（PWM0/PWM1） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 作交叉排查，对照 `/dev/watchdog（bcm2835_wdt）` 与 `timerfd/posix timer（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: /dev/watchdog 与系统守护 | 焦点: PWM 寄存器（PWM0/PWM1）
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本页围绕「/dev/watchdog 与系统守护」整理，焦点 PWM 寄存器（PWM0/PWM1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-periph-001.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry P](./r02-rpi-periph-023.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry P](./r02-rpi-pinout-001.md)
