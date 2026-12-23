---
title: "树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM 占用引脚（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM 占用引脚；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM 占用引脚（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（Flash/PSRAM 占用引脚）**：树莓派 3/4/5/Zero 适用 Raspberry Pi 3B+；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；GPIO2/3（I2C1 SDA/SCL，物理 3/5）、GPIO4（7）、GPIO17（11）、GPIO27（13）、GPIO22（15）、GPIO10/9/11/8/7（SPI0 MOSI/MISO/SCLK/CE0/CE1，19/21/23/24/26）、GPIO5/6/12/13/16/19/20/21/26（29/31/32/33/36/35/38/40/37）、GPIO14/15（UART TXD/RXD，8/10）；Pi 5 由 RP1 管理，逻辑 GPIO 编号与 40-pin 兼容但 gpiochip 编号/驱动不同。本篇聚焦「Flash/PSRAM 占用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **Flash/PSRAM 占用引脚｜复用与方向设置机制**：dtparam / dtoverlay（config.txt）、PWM 寄存器（PWM0/PWM1） 决定引脚方向与复用；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。本篇焦点资源为物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉），需与物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 一并比对是否共享同一端口/定时器/中断组。
3. **Flash/PSRAM 占用引脚 / 中断/定时器/PWM 引脚**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；定时器资源：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；PWM 资源：需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm。常用向量/通道参考 RP1 IRQ（Pi 5）、gpio-keys 中断（设备树），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · Flash/PSRAM 占用引脚**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）物理 11/13：GPIO17/GPIO27、物理 12：GPIO18（PWM0/时钟）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「Flash/PSRAM 占用引脚」的首要排查项。
5. **GPIO 电气与驱动能力（Flash/PSRAM 占用引脚）**：设置前排查物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的输入阈值/输出电流/上下拉设置；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；I2C 引脚 GPIO2/3 板载 1.8k 上拉；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **Flash/PSRAM 占用引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 cat /sys/kernel/debug/gpio；物理 15：GPIO22 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设定。
7. **Flash/PSRAM 占用引脚 / 焦点引脚/资源细查**：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · Flash/PSRAM 占用引脚**：舵机 SG90（GPIO18 硬件 PWM 50 Hz）、无源蜂鸣器（GPIO12 硬件/软件 PWM）、继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束（Flash/PSRAM 占用引脚）**：低功耗外设可用 GPIO 中断唤醒进程；低功耗唤醒引脚需来自 systemctl poweroff / halt 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **Flash/PSRAM 占用引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Raspberry Pi 4B、Raspberry Pi 3B+）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **Flash/PSRAM 占用引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · Flash/PSRAM 占用引脚**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（Flash/PSRAM 占用引脚） | 物理 7：GPIO4（1-Wire/普通 IO） | 焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按本表 Pin Definitions 查验复用/电平；RP1 IRQ（Pi 5）（Raspberry Pi 3B+） |
| PWM/定时器输出（Flash/PSRAM 占用引脚） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按本表 Pin Definitions 比对复用/电平；物理 12：GPIO18（PWM0/时钟）（Raspberry Pi 3B+） |
| 复用通信（Flash/PSRAM 占用引脚） | 物理 11/13：GPIO17/GPIO27 | 焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按本篇 Pin Definitions 比对复用/电平；libgpiod gpiomon 边沿事件（Raspberry Pi 3B+） |
| 电源/复位（Flash/PSRAM 占用引脚） | 物理 12：GPIO18（PWM0/时钟） | 焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按本篇 Pin Definitions 复核复用/电平；物理 16：GPIO23（Raspberry Pi 3B+） |
| 模拟/调试或扩展（Flash/PSRAM 占用引脚） | 物理 15：GPIO22 | 焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI/UART 中断（Linux 驱动）（Raspberry Pi 3B+） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 3B+ ·  | 主题: Flash/PSRAM 占用引脚
# 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
ls /sys/class/pwm/
```

## 使用与核验建议

处理树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「Flash/PSRAM 占用引脚」时，把物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 作为入口、物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Flash/PSRAM 占用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 3B+）：围绕「Flash/PSRAM 占用引脚」在物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并比对 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本篇定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: Flash/PSRAM 占用引脚 | 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）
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

- 口径说明：本页围绕「Flash/PSRAM 占用引脚」整理，焦点物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-001.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Ras](./r02-rpi-pinout-032.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到树莓派 3/4/5/](./r02-rpi-porting-001.md)
