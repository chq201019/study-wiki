---
title: "树莓派 3/4/5/Zero 错误码速查表：启动/BOOT/复位异常（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero 错误码速查表：启动/BOOT/复位异常；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# 树莓派 3/4/5/Zero 错误码速查表：启动/BOOT/复位异常（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **启动/BOOT/复位异常 / 错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi CM4）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「启动/BOOT/复位异常」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以设备树 overlay 与内核版本不匹配导致加载失败与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 启动/BOOT/复位异常**：设备树 overlay 与内核版本不匹配导致加载失败；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（启动/BOOT/复位异常）**：量产签核前复核 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 与 pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） 的设定是否与目标系列匹配；sysfs /sys/class/gpio（已弃用）、clock_gettime(CLOCK_MONOTONIC) 与 libgpiod gpiomon 边沿事件标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **启动/BOOT/复位异常｜定位命令与日志**：vcgencmd measure_temp；gpiodetect；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **启动/BOOT/复位异常 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 启动/BOOT/复位异常**：设备树中使用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（启动/BOOT/复位异常）**：watchdog 设备 /dev/watchdog；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **启动/BOOT/复位异常｜低功耗/看门狗/复位错误边界**：注意 SD 卡写入与突然断电保护；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **启动/BOOT/复位异常 / 防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpioinfo 的构建产物与日志用于比对。
10. **与其他错误区分 · 启动/BOOT/复位异常**：切勿把「启动/BOOT/复位异常」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（启动/BOOT/复位异常）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 是否仍存在、gpioget -c gpiochip0 17 工具参数是否变化，并对比修改前后寄存器读值。
12. **启动/BOOT/复位异常｜来源与核验边界**：核验日期 2026-12-16；基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| 设备树 overlay 与内核版本不匹配导致加载失败 | 启动/BOOT/复位异常相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；libgpiod gpiomon 边沿事件 | 先复核时钟/复位；参考 vcgencmd measure_temp |
| gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 启动/BOOT/复位异常相关现象/触发条件 | 查 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 与日志；pwm 中断（PWM0/PWM1） | 回读状态寄存器；参考 gpiodetect |
| gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 启动/BOOT/复位异常相关现象/触发条件 | 查 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 与日志；I2C/SPI/UART 中断（Linux 驱动） | 复核引脚复用；参考 gpioinfo |
| gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 启动/BOOT/复位异常相关现象/触发条件 | 查 pinctrl-bcm2835 设备树节点与日志；watchdog（bcm2835_wdt） | 清标志后重测；参考 gpioget -c gpiochip0 17 |
| pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） | 启动/BOOT/复位异常相关现象/触发条件 | 查 dtparam / dtoverlay（config.txt） 与日志；timerfd/posix timer（用户态定时） | 对照勘误表；参考 gpioset -c gpiochip0 17=1 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: 启动/BOOT/复位异常
# 焦点: gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 工具版本: libgpiod 2.x / Linux 6.6+
vcgencmd measure_temp
gpiodetect
gpioinfo
dmesg | tail -n 20
```

## 使用与核验建议

围绕树莓派 3/4/5/Zero 的「启动/BOOT/复位异常」，先在实板或仿真中测试 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用），再对照 pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备树 overlay 与内核版本不匹配导致加载失败。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「启动/BOOT/复位异常」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「启动/BOOT/复位异常」在 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并比对 `BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）` 的读回值。
- 任务 B：以 pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） 作交叉复核，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `epoll 等待 GPIO fd` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 duty_cycle 报 EINVAL（period 未设或 duty > period）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/pwmchip0/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: 启动/BOOT/复位异常 | 焦点: gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）
vcgencmd measure_temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本页围绕「启动/BOOT/复位异常」整理，焦点 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-error-016.md)

---

**上一篇**：[树莓派 3/4/5/Zero 错误码速查表：引脚复用/约束冲突（Raspberry Pi Zer](./r02-rpi-error-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：USB 枚举/下载失败（Raspberry Pi 5](./r02-rpi-error-016.md)
