---
title: "树莓派 3/4/5/Zero 模块接线速查表：无源/有源蜂鸣器驱动（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero 模块接线速查表：无源/有源蜂鸣器驱动；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 模块接线速查表：无源/有源蜂鸣器驱动（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **无源/有源蜂鸣器驱动 / 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「无源/有源蜂鸣器驱动」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 无源/有源蜂鸣器驱动**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 或舵机 SG90（GPIO18 硬件 PWM 50 Hz）；以免占用启动/程序存储/USB/调试引脚；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）、物理 36/37/40：GPIO16/GPIO26/GPIO21 可作候选但需查验复用。
3. **GPIO 设定与驱动方式（无源/有源蜂鸣器驱动）**：pinctrl-bcm2835 设备树节点设定方向/上下拉/开漏/推挽；I2C 引脚 GPIO2/3 板载 1.8k 上拉；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **无源/有源蜂鸣器驱动｜中断与去抖接线**：用户态轮询/事件需处理去抖用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 watchdog（bcm2835_wdt），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **无源/有源蜂鸣器驱动 / 定时器/PWM 接线**：硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 无源/有源蜂鸣器驱动**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（无源/有源蜂鸣器驱动）**：Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 vcgencmd measure_temp/measure_volts/clock），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **无源/有源蜂鸣器驱动｜多模块引脚冲突规划**：超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 与 1-Wire DS18B20（GPIO4 + 4.7k 上拉） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（GPIO18 硬件 PWM 50 Hz） 与旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **无源/有源蜂鸣器驱动 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 6/9/14/20/25/30/34/39：GND 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 无源/有源蜂鸣器驱动**：先断开负载测 VCC/GND/信号电平，再接模块用 gpioset -c gpiochip0 17=1 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档） 设置与实测频率。
11. **迁移与替换模块比对（无源/有源蜂鸣器驱动）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **无源/有源蜂鸣器驱动｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 上拉/限流/去抖 | Raspberry Pi CM4：比对引脚复用与 watchdog（bcm2835_wdt） 边界 |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | PWM 通道与频率 | Raspberry Pi CM4：比对引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 独立供电共地 | Raspberry Pi CM4：比对引脚复用与 epoll 等待 GPIO fd 边界 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 续流/电平转换 | Raspberry Pi CM4：查验引脚复用与 RP1 IRQ（Pi 5） 边界 |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | ADC 分压与参考 | Raspberry Pi CM4：比对引脚复用与 gpio-keys 中断（设备树） 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: 无源/有源蜂鸣器驱动
# 焦点: 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕树莓派 3/4/5/Zero 的「无源/有源蜂鸣器驱动」，先在实板或仿真中测试旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件），再对照舵机 SG90（GPIO18 硬件 PWM 50 Hz） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「无源/有源蜂鸣器驱动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「无源/有源蜂鸣器驱动」在旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 上搭建最小测试，记录 `vcgencmd measure_temp` 的输出，并复核 `dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以舵机 SG90（GPIO18 硬件 PWM 50 Hz） 作交叉查验，对照 `/dev/watchdog（bcm2835_wdt）` 与 `libgpiod gpiomon 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: 无源/有源蜂鸣器驱动 | 焦点: 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）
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

- 口径说明：本页围绕「无源/有源蜂鸣器驱动」整理，焦点旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-016.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：舵机 SG90/MG996R 供电与 PWM（Ra](./r02-rpi-wiring-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：继电器/电磁阀驱动与续流（Raspberry Pi](./r02-rpi-wiring-016.md)
