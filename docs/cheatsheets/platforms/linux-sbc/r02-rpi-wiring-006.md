---
title: "树莓派 3/4/5/Zero 模块接线速查表：多模块共地与电源分配（Raspberry Pi 5 (8GB)）"
description: "树莓派 3/4/5/Zero 模块接线速查表：多模块共地与电源分配；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 模块接线速查表：多模块共地与电源分配（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）接「多模块共地与电源分配」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以按键（GPIO17 上拉 + gpiomon 边沿） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接按键（GPIO17 上拉 + gpiomon 边沿） 或 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；防止占用启动/程序存储/USB/调试引脚；物理 15：GPIO22、物理 16：GPIO23 可作候选但需查验复用。
3. **多模块共地与电源分配｜GPIO 设定与驱动方式**：Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 设定方向/上下拉/开漏/推挽；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 I2C/SPI/UART 中断（Linux 驱动），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：watchdog 设备 /dev/watchdog；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/class/thermal/thermal_zone0/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：SPI TFT（GPIO10/9/11/8/7） 与超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 与按键（GPIO17 上拉 + gpiomon 边沿） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 18：GPIO24 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 vcgencmd measure_temp 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19） 设定与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（GPIO10/9/11/8/7） | 按键（GPIO17 上拉 + gpiomon 边沿） | 上拉/限流/去抖 | Raspberry Pi 5 (8GB)：查验引脚复用与 I2C/SPI/UART 中断（Linux 驱动） 边界 |
| 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 按键（GPIO17 上拉 + gpiomon 边沿） | PWM 通道与频率 | Raspberry Pi 5 (8GB)：复核引脚复用与 watchdog（bcm2835_wdt） 边界 |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 按键（GPIO17 上拉 + gpiomon 边沿） | 独立供电共地 | Raspberry Pi 5 (8GB)：查验引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 按键（GPIO17 上拉 + gpiomon 边沿） | 续流/电平转换 | Raspberry Pi 5 (8GB)：查验引脚复用与 epoll 等待 GPIO fd 边界 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 按键（GPIO17 上拉 + gpiomon 边沿） | ADC 分压与参考 | Raspberry Pi 5 (8GB)：复核引脚复用与 RP1 IRQ（Pi 5） 边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 5 (8GB) ·  | 主题: 多模块共地与电源分配
# 焦点: 按键（GPIO17 上拉 + gpiomon 边沿） | 工具版本: libgpiod 2.x / Linux 6.6+
vcgencmd measure_temp
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「多模块共地与电源分配」查验清单排查按键（GPIO17 上拉 + gpiomon 边沿） 与 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- 设定边界：按键（GPIO17 上拉 + gpiomon 边沿） 与 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「多模块共地与电源分配」在按键（GPIO17 上拉 + gpiomon 边沿） 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `pinctrl-bcm2835 设备树节点` 的读回值。
- 任务 B：以 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 作交叉复核，对照 `timerfd_settime()（用户态）` 与 `gpio-keys 中断（设备树）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/pwmchip0/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 多模块共地与电源分配 | 焦点: 按键（GPIO17 上拉 + gpiomon 边沿）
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

- 口径说明：本篇围绕「多模块共地与电源分配」整理，焦点按键（GPIO17 上拉 + gpiomon 边沿）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-007.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（Raspberry Pi C](./r02-rpi-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：电平转换 3.3V/5V 模块（Raspberry](./r02-rpi-wiring-007.md)
