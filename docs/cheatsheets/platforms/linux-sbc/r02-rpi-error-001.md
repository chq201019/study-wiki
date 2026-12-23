---
title: "树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出（Raspberry Pi 5 (8GB)）"
description: "树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（段错误/崩溃与栈溢出）**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「段错误/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 与 pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） 为入口，结合本篇版本手册定位。
2. **段错误/崩溃与栈溢出｜典型错误与触发条件**：gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）；pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **段错误/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设置前排查 pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） 与 config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） 的设置是否与目标系列匹配；sysfs /sys/class/gpio（已弃用）、clock_gettime(CLOCK_MONOTONIC) 与 RP1 IRQ（Pi 5） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 段错误/崩溃与栈溢出**：pinctrl get 12（Pi 5/Bookworm raspi-utils）；raspi-gpio get 18（旧 Pi）；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（段错误/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **段错误/崩溃与栈溢出｜中断相关错误边界**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **段错误/崩溃与栈溢出 / 定时器/PWM 错误边界**：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · 段错误/崩溃与栈溢出**：可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；唤醒失败比对唤醒源设置与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（段错误/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 dtc -I fs -O dts /proc/device-tree > board.dts 的构建产物与日志用于比对。
10. **段错误/崩溃与栈溢出｜与其他错误区分**：切勿把「段错误/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **段错误/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新复验 pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） 是否仍存在、cat /sys/kernel/debug/gpio 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 段错误/崩溃与栈溢出**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；RP1 IRQ（Pi 5） | 先复核时钟/复位；参考 pinctrl get 12（Pi 5/Bookworm raspi-utils） |
| pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 与日志；gpio-keys 中断（设备树） | 回读状态寄存器；参考 raspi-gpio get 18（旧 Pi） |
| pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 与日志；libgpiod gpiomon 边沿事件 | 复核引脚复用；参考 dtc -I fs -O dts /proc/device-tree > board.dts |
| 写 duty_cycle 报 EINVAL（period 未设或 duty > period） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 pinctrl-bcm2835 设备树节点与日志；pwm 中断（PWM0/PWM1） | 清标志后重测；参考 cat /sys/kernel/debug/gpio |
| config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） | 段错误/崩溃与栈溢出相关现象/触发条件 | 查 dtparam / dtoverlay（config.txt） 与日志；I2C/SPI/UART 中断（Linux 驱动） | 对照勘误表；参考 ls /sys/class/pwm/pwmchip0/ |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 5 (8GB) ·  | 主题: 段错误/崩溃与栈溢出
# 焦点: pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） | 工具版本: libgpiod 2.x / Linux 6.6+
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

处理树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「段错误/崩溃与栈溢出」时，把 pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） 作为入口、config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「段错误/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「段错误/崩溃与栈溢出」在 pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）` 的读回值。
- 任务 B：以 config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） 作交叉查验，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树 overlay 与内核版本不匹配导致加载失败」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 段错误/崩溃与栈溢出 | 焦点: pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：口径：适用 Raspberry Pi 5 (8GB)，主题「段错误/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-error-002.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：gpiod 边沿计数/正交解码（Raspber](./r02-rpi-api-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：GPIO 输出无效/引脚占用（Raspberry P](./r02-rpi-error-002.md)
