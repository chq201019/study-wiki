---
title: "树莓派 3/4/5/Zero 错误码速查表：GPIO 输出无效/引脚占用（Raspberry Pi 4B）"
description: "树莓派 3/4/5/Zero 错误码速查表：GPIO 输出无效/引脚占用；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：GPIO 输出无效/引脚占用（Raspberry Pi 4B）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：树莓派 3/4/5/Zero（Raspberry Pi 4B）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压） 与 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）；设备树 overlay 与内核版本不匹配导致加载失败。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先校验 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 的设定是否与目标系列匹配；PWM 寄存器（PWM0/PWM1）、/dev/watchdog（bcm2835_wdt） 与 pwm 中断（PWM0/PWM1） 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；唤醒失败复核唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpionotify -c gpiochip0 17 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新复验设备树 overlay 与内核版本不匹配导致加载失败是否仍存在、pinctrl get 12（Pi 5/Bookworm raspi-utils） 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PWM 寄存器（PWM0/PWM1） 与日志；pwm 中断（PWM0/PWM1） | 先复核时钟/复位；参考 gpioset -c gpiochip0 17=1 |
| 设备树 overlay 与内核版本不匹配导致加载失败 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 sysfs /sys/class/gpio（已弃用） 与日志；I2C/SPI/UART 中断（Linux 驱动） | 回读状态寄存器；参考 gpiomon -c gpiochip0 17 |
| gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 与日志；watchdog（bcm2835_wdt） | 查验引脚复用；参考 gpionotify -c gpiochip0 17 |
| gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 与日志；timerfd/posix timer（用户态定时） | 清标志后重测；参考 pinctrl get 12（Pi 5/Bookworm raspi-utils） |
| gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 pinctrl-bcm2835 设备树节点与日志；epoll 等待 GPIO fd | 对照勘误表；参考 raspi-gpio get 18（旧 Pi） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 4B ·  | 主题: GPIO 输出无效/引脚占用
# 焦点: gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 4B 的「GPIO 输出无效/引脚占用」比对清单查验 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- 设置边界：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 4B）：围绕「GPIO 输出无效/引脚占用」在 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 上搭建最小复验，记录 `vcgencmd measure_temp` 的输出，并复核 `sysfs /sys/class/gpio（已弃用）` 的读回值。
- 任务 B：以 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 作交叉查验，对照 `/sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable）` 与 `RP1 IRQ（Pi 5）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: GPIO 输出无效/引脚占用 | 焦点: gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） 与 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-error-003.md)

---

**上一篇**：[树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出（Raspberry Pi 5](./r02-rpi-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：中断不进与中断风暴（Raspberry Pi 3B+](./r02-rpi-error-003.md)
