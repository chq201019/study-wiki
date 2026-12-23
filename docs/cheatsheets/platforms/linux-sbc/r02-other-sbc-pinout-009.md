---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：板载 LED 与按键引脚（NanoPi NEO3/R6S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：板载 LED 与按键引脚；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：板载 LED 与按键引脚（NanoPi NEO3/R6S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 NanoPi NEO3/R6S；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；具体引脚映射务必查各板原理图与官方 pinout，不能套用树莓派 BCM 编号；按板卡差异大：BeagleBone Black 有 P8/P9 两个 46-pin 排针（3.3V 逻辑，部分 ADC 1.8V，共约 65 GPIO）。本篇聚焦「板载 LED 与按键引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）、Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库决定引脚方向与复用；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；勿硬编码 sysfs 编号。本篇焦点资源为 PWM 排针复用引脚，需与 USB/以太网/HDMI 外设接口一并比对是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：BeagleBone 可借助 DT overlay 设定中断；定时器资源：Jetson：Tegra 定时器 + PWM 控制器；PWM 资源：Lichee RV Dock：D1 PWM（按 DT）。常用向量/通道参考 gpio-keys（DT）、libgpiod gpiomon 边沿事件，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）、BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前查验 PWM 排针复用引脚的输入阈值/输出电流/上下拉设置；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设置 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 gpiodetect；BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：PWM 排针复用引脚 —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 USB/以太网/HDMI 外设接口组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：按键（40-pin GPIO + 上拉 + 边沿事件）、旋转编码器 EC11（两路 GPIO 回调/中断）、PWM 调光 LED（板级 PWM 通道） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：深度 suspend 支持依板卡/固件；低功耗唤醒引脚需来自 Jetson：nvpmodel -q / jetson_clocks 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（NVIDIA Jetson Nano/Orin Nano、Orange Pi Zero 3/Orange Pi 3B）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | 电源 5V/3.3V/GND 排针 | 焦点 PWM 排针复用引脚 | 按本表 Pin Definitions 复核复用/电平；gpio-keys（DT）（NanoPi NEO3/R6S） |
| PWM/定时器输出（板载 LED 与按键引脚） | USB/以太网/HDMI 外设接口 | 焦点 PWM 排针复用引脚 | 按本表 Pin Definitions 复核复用/电平；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）（NanoPi NEO3/R6S） |
| 复用通信（板载 LED 与按键引脚） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 焦点 PWM 排针复用引脚 | 按本篇 Pin Definitions 复核复用/电平；Jetson.GPIO add_event_detect（NanoPi NEO3/R6S） |
| 电源/复位（板载 LED 与按键引脚） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 焦点 PWM 排针复用引脚 | 按本表 Pin Definitions 查验复用/电平；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）（NanoPi NEO3/R6S） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 焦点 PWM 排针复用引脚 | 按本表 Pin Definitions 查验复用/电平；PWM 中断（NanoPi NEO3/R6S） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NanoPi NEO3/R6S ·  | 主题: 板载 LED 与按键引脚
# 焦点: PWM 排针复用引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「板载 LED 与按键引脚」时，把 PWM 排针复用引脚作为入口、USB/以太网/HDMI 外设接口作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 PWM 排针复用引脚的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NanoPi NEO3/R6S）：围绕「板载 LED 与按键引脚」在 PWM 排针复用引脚上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并查验 `Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库` 的读回值。
- 任务 B：以 USB/以太网/HDMI 外设接口作交叉排查，对照 `Jetson：PWM 节点 + jetson-io.py` 与 `I2C/SPI/UART 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm duty_cycle 写 EINVAL（order/period 未设或超范围）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: 板载 LED 与按键引脚 | 焦点: PWM 排针复用引脚
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 PWM 排针复用引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-010.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-010.md)
