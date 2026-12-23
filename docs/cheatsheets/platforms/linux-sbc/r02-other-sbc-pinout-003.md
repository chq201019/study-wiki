---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器通道与 PWM 输出引脚（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器通道与 PWM 输出引脚（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 Orange Pi Zero 3/Orange Pi 3B；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；按板卡差异大：BeagleBone Black 有 P8/P9 两个 46-pin 排针（3.3V 逻辑，部分 ADC 1.8V，共约 65 GPIO）；Jetson 40-pin 排针（3.3V 逻辑，GPIO 编号与 Jetson.GPIO BOARD/BCM/ CVM 模式映射，兼容树莓派引脚布局但非完全相同）。本篇聚焦「定时器通道与 PWM 输出引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：用户态统一 /dev/gpiochipN（libgpiod）、sysfs /sys/class/gpio（已弃用） 决定引脚方向与复用；勿硬编码 sysfs 编号；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）。本表焦点资源为 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI），需与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：注意 GPIO 中断共享与去抖，勿在 Python 轮询高频信号；定时器资源：BeagleBone：AM335x 定时器 + EHRPWM；PWM 资源：软件 PWM 可用 libgpiod 定时但受调度影响，不适合舵机高精度。常用向量/通道参考 watchdog（/dev/watchdog）、timerfd（用户态定时），输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）Jetson 12-pin/按键排针（按模组载板）、Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 的输入阈值/输出电流/上下拉设定；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；所有板 3.3V 逻辑，不耐 5V；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 cat /sys/kernel/debug/gpio；NanoPi 40-pin/24-pin 排针（按板型） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：Jetson 风扇 PWM 温控、1-Wire 温度（DT w1-gpio + 4.7k 上拉）、按键（40-pin GPIO + 上拉 + 边沿事件） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；低功耗唤醒引脚需来自 systemctl poweroff 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（Lichee RV Dock / MangoPi MQ-Pro（D1）、BeagleBone Black（AM335x））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；基于 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按本篇 Pin Definitions 比对复用/电平；watchdog（/dev/watchdog）（Orange Pi Zero 3/Orange Pi 3B） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按本表 Pin Definitions 查验复用/电平；Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）（Orange Pi Zero 3/Orange Pi 3B） |
| 复用通信（定时器通道与 PWM 输出引脚） | Jetson 12-pin/按键排针（按模组载板） | 焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按本表 Pin Definitions 查验复用/电平；gpio-keys（DT）（Orange Pi Zero 3/Orange Pi 3B） |
| 电源/复位（定时器通道与 PWM 输出引脚） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按本篇 Pin Definitions 复核复用/电平；Lichee RV Dock 40-pin（D1，3.3V）（Orange Pi Zero 3/Orange Pi 3B） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | NanoPi 40-pin/24-pin 排针（按板型） | 焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按本表 Pin Definitions 复核复用/电平；Jetson.GPIO add_event_detect（Orange Pi Zero 3/Orange Pi 3B） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: 定时器通道与 PWM 输出引脚
# 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
uname -r
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI），再对照 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「定时器通道与 PWM 输出引脚」在 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 上搭建最小测试，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并比对 `sysfs /sys/class/gpio（已弃用）` 的读回值。
- 任务 B：以 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `BeagleBone config-pin + DT 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）
dmesg | grep -i gpio
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「定时器通道与 PWM 输出引脚」整理，焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-004.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-004.md)
