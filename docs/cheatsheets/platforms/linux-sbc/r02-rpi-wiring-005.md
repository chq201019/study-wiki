---
title: "树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 或 SPI TFT（GPIO10/9/11/8/7）；以免占用启动/程序存储/USB/调试引脚；物理 1/17：3.3V、物理 2/4：5V 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 设置方向/上下拉/开漏/推挽；GPIO 编号为 BCM 编号而非物理引脚号；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：设备树中使用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;` 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 watchdog（bcm2835_wdt），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：Zero 2 W 支持 dtoverlay=disable-bt 等减功耗；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：按键（GPIO17 上拉 + gpiomon 边沿） 与旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（GPIO10/9/11/8/7） 与继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpiomon -c gpiochip0 17 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 上拉/限流/去抖 | Raspberry Pi CM4：复核引脚复用与 watchdog（bcm2835_wdt） 边界 |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | PWM 通道与频率 | Raspberry Pi CM4：比对引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 独立供电共地 | Raspberry Pi CM4：比对引脚复用与 epoll 等待 GPIO fd 边界 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 续流/电平转换 | Raspberry Pi CM4：比对引脚复用与 RP1 IRQ（Pi 5） 边界 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | ADC 分压与参考 | Raspberry Pi CM4：比对引脚复用与 gpio-keys 中断（设备树） 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: 中断按键与低功耗唤醒
# 焦点: 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

处理树莓派 3/4/5/Zero（Raspberry Pi CM4）的「中断按键与低功耗唤醒」时，把继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 作为入口、SPI TFT（GPIO10/9/11/8/7） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「中断按键与低功耗唤醒」在继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）` 的读回值。
- 任务 B：以 SPI TFT（GPIO10/9/11/8/7） 作交叉复核，对照 `Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档）` 与 `libgpiod gpiomon 边沿事件` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: 中断按键与低功耗唤醒 | 焦点: 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 与 SPI TFT（GPIO10/9/11/8/7） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-006.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 + 定时器正交解码（Raspberry](./r02-rpi-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：多模块共地与电源分配（Raspberry Pi 5](./r02-rpi-wiring-006.md)
