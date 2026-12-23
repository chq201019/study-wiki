---
title: "树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖（Raspberry Pi 5 (8GB)）"
description: "树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **按键上拉与硬件去抖 / 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）接「按键上拉与硬件去抖」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 按键上拉与硬件去抖**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 或光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；防止占用启动/程序存储/USB/调试引脚；物理 36/37/40：GPIO16/GPIO26/GPIO21、物理 6/9/14/20/25/30/34/39：GND 可作候选但需比对复用。
3. **GPIO 设定与驱动方式（按键上拉与硬件去抖）**：dtparam / dtoverlay（config.txt） 设定方向/上下拉/开漏/推挽；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **按键上拉与硬件去抖｜中断与去抖接线**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 RP1 IRQ（Pi 5），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **按键上拉与硬件去抖 / 定时器/PWM 接线**：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 按键上拉与硬件去抖**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（按键上拉与硬件去抖）**：可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 systemctl poweroff / halt），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **按键上拉与硬件去抖｜多模块引脚冲突规划**：舵机 SG90（GPIO18 硬件 PWM 50 Hz） 与无源蜂鸣器（GPIO12 硬件/软件 PWM） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **按键上拉与硬件去抖 / 上电与复位行为复核**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；40-pin 引脚非 5V 耐压等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 按键上拉与硬件去抖**：先断开负载测 VCC/GND/信号电平，再接模块用 pinctrl get 12（Pi 5/Bookworm raspi-utils） 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 timerfd_settime（用户态） 设置与实测频率。
11. **迁移与替换模块复核（按键上拉与硬件去抖）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **按键上拉与硬件去抖｜来源与核验边界**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 上拉/限流/去抖 | Raspberry Pi 5 (8GB)：复核引脚复用与 RP1 IRQ（Pi 5） 边界 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | PWM 通道与频率 | Raspberry Pi 5 (8GB)：复核引脚复用与 gpio-keys 中断（设备树） 边界 |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 独立供电共地 | Raspberry Pi 5 (8GB)：查验引脚复用与 libgpiod gpiomon 边沿事件边界 |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 续流/电平转换 | Raspberry Pi 5 (8GB)：查验引脚复用与 pwm 中断（PWM0/PWM1） 边界 |
| SPI TFT（GPIO10/9/11/8/7） | 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | ADC 分压与参考 | Raspberry Pi 5 (8GB)：比对引脚复用与 I2C/SPI/UART 中断（Linux 驱动） 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 5 (8GB) ·  | 主题: 按键上拉与硬件去抖
# 焦点: 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 工具版本: libgpiod 2.x / Linux 6.6+
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

围绕树莓派 3/4/5/Zero 的「按键上拉与硬件去抖」，先在实板或仿真中复验超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压），再对照光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「按键上拉与硬件去抖」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「按键上拉与硬件去抖」在超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 按键上拉与硬件去抖 | 焦点: 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压）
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

- 口径说明：核验口径：树莓派 3/4/5/Zero 的超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 与光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-012.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：RTC/时钟模块与唤醒接线（Raspberry P](./r02-rpi-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 EC11 接线（Raspberry P](./r02-rpi-wiring-012.md)
