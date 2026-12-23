---
title: "树莓派 3/4/5/Zero 模块接线速查表：看门狗复位与外部复位电路（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 模块接线速查表：看门狗复位与外部复位电路；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：看门狗复位与外部复位电路（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位与外部复位电路｜模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 3B+）接「看门狗复位与外部复位电路」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以 SPI TFT（GPIO10/9/11/8/7） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **看门狗复位与外部复位电路 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（GPIO10/9/11/8/7） 或 1-Wire DS18B20（GPIO4 + 4.7k 上拉）；防止占用启动/程序存储/USB/调试引脚；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）、物理 36/37/40：GPIO16/GPIO26/GPIO21 可作候选但需复核复用。
3. **GPIO 设定与驱动方式 · 看门狗复位与外部复位电路**：pinctrl-bcm2835 设备树节点设定方向/上下拉/开漏/推挽；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（看门狗复位与外部复位电路）**：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 pwm 中断（PWM0/PWM1），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **看门狗复位与外部复位电路｜定时器/PWM 接线**：硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **看门狗复位与外部复位电路 / 电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 看门狗复位与外部复位电路**：树莓派无深度睡眠（Linux SBC 常开）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 vcgencmd measure_temp/measure_volts/clock），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（看门狗复位与外部复位电路）**：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 与舵机 SG90（GPIO18 硬件 PWM 50 Hz） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；1-Wire DS18B20（GPIO4 + 4.7k 上拉） 与 SPI TFT（GPIO10/9/11/8/7） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **看门狗复位与外部复位电路｜上电与复位行为复核**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 6/9/14/20/25/30/34/39：GND 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **看门狗复位与外部复位电路 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 cat /sys/kernel/debug/gpio 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档） 设置与实测频率。
11. **迁移与替换模块比对 · 看门狗复位与外部复位电路**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（看门狗复位与外部复位电路）**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | SPI TFT（GPIO10/9/11/8/7） | 上拉/限流/去抖 | Raspberry Pi 3B+：查验引脚复用与 pwm 中断（PWM0/PWM1） 边界 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | SPI TFT（GPIO10/9/11/8/7） | PWM 通道与频率 | Raspberry Pi 3B+：查验引脚复用与 I2C/SPI/UART 中断（Linux 驱动） 边界 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | SPI TFT（GPIO10/9/11/8/7） | 独立供电共地 | Raspberry Pi 3B+：比对引脚复用与 watchdog（bcm2835_wdt） 边界 |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | SPI TFT（GPIO10/9/11/8/7） | 续流/电平转换 | Raspberry Pi 3B+：复核引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | SPI TFT（GPIO10/9/11/8/7） | ADC 分压与参考 | Raspberry Pi 3B+：比对引脚复用与 epoll 等待 GPIO fd 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 3B+ ·  | 主题: 看门狗复位与外部复位电路
# 焦点: SPI TFT（GPIO10/9/11/8/7） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
uname -r
```

## 使用与核验建议

本页面向树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「看门狗复位与外部复位电路」场景，先锁定焦点资源 SPI TFT（GPIO10/9/11/8/7） 与 1-Wire DS18B20（GPIO4 + 4.7k 上拉），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗复位与外部复位电路」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「看门狗复位与外部复位电路」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 3B+）：围绕「看门狗复位与外部复位电路」在 SPI TFT（GPIO10/9/11/8/7） 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并比对 `dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以 1-Wire DS18B20（GPIO4 + 4.7k 上拉） 作交叉排查，对照 `/dev/watchdog（bcm2835_wdt）` 与 `RP1 IRQ（Pi 5）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: 看门狗复位与外部复位电路 | 焦点: SPI TFT（GPIO10/9/11/8/7）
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

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 SPI TFT（GPIO10/9/11/8/7） 与 1-Wire DS18B20（GPIO4 + 4.7k 上拉） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-009.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：电平转换 3.3V/5V 模块（Raspberry](./r02-rpi-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：模拟传感器 I2C/SPI 读取（Raspberr](./r02-rpi-wiring-009.md)
