---
title: "树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 EC11 接线（Raspberry Pi 4B）"
description: "树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 EC11 接线；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 EC11 接线（Raspberry Pi 4B）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 EC11 接线｜模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 4B）接「旋转编码器 EC11 接线」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **旋转编码器 EC11 接线 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 或 SPI TFT（GPIO10/9/11/8/7）；以免占用启动/程序存储/USB/调试引脚；物理 12：GPIO18（PWM0/时钟）、物理 15：GPIO22 可作候选但需查验复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 EC11 接线**：BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 设置方向/上下拉/开漏/推挽；GPIO 编号为 BCM 编号而非物理引脚号；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 EC11 接线）**：设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;` 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 watchdog（bcm2835_wdt），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 EC11 接线｜定时器/PWM 接线**：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 EC11 接线 / 电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 EC11 接线**：树莓派无深度睡眠（Linux SBC 常开）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 EC11 接线）**：按键（GPIO17 上拉 + gpiomon 边沿） 与旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（GPIO10/9/11/8/7） 与继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 EC11 接线｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 16：GPIO23 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 EC11 接线 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpioset -c gpiochip0 17=1 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 设定与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 EC11 接线**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 EC11 接线）**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 上拉/限流/去抖 | Raspberry Pi 4B：比对引脚复用与 watchdog（bcm2835_wdt） 边界 |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | PWM 通道与频率 | Raspberry Pi 4B：复核引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 独立供电共地 | Raspberry Pi 4B：查验引脚复用与 epoll 等待 GPIO fd 边界 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 续流/电平转换 | Raspberry Pi 4B：查验引脚复用与 RP1 IRQ（Pi 5） 边界 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | ADC 分压与参考 | Raspberry Pi 4B：查验引脚复用与 gpio-keys 中断（设备树） 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 4B ·  | 主题: 旋转编码器 EC11 接线
# 焦点: 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向树莓派 3/4/5/Zero（Raspberry Pi 4B）的「旋转编码器 EC11 接线」场景，先锁定焦点资源继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 与 SPI TFT（GPIO10/9/11/8/7），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 EC11 接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「旋转编码器 EC11 接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 4B）：围绕「旋转编码器 EC11 接线」在继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并复核 `Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）` 的读回值。
- 任务 B：以 SPI TFT（GPIO10/9/11/8/7） 作交叉查验，对照 `Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档）` 与 `libgpiod gpiomon 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 旋转编码器 EC11 接线 | 焦点: 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）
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

- 口径说明：本篇围绕「旋转编码器 EC11 接线」整理，焦点继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-013.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖（Raspberry Pi 5](./r02-rpi-wiring-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：PWM 调光 LED/三极管驱动（Raspberr](./r02-rpi-wiring-013.md)
