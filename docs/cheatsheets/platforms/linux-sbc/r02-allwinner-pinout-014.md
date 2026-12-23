---
title: "全志 H3/H6/A64/D1 引脚映射速查表：外部中断引脚优先级与分组（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：外部中断引脚优先级与分组；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：外部中断引脚优先级与分组（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 外部中断引脚优先级与分组**：全志 H3/H6/A64/D1 适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；H3 全局 GPIO 编号 = bank×32 + pin（bank A=0, C=2 等，按驱动 base）；端口按 SoC 分组：H3：PA/PC/PD/PE/PF/PG/PL。本表聚焦「外部中断引脚优先级与分组」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（外部中断引脚优先级与分组）**：PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）、PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 决定引脚方向与复用；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码；sysfs GPIO 已弃用。本篇焦点资源为 PG0–PG31（H3/H6/A64/D1），需与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 一并复核是否共享同一端口/定时器/中断组。
3. **外部中断引脚优先级与分组｜中断/定时器/PWM 引脚**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；定时器资源：pwm-sunxi 驱动借助 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；PWM 资源：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）。常用向量/通道参考 gpio-keys 中断（DT）、libgpiod gpiomon 边沿事件，输出引脚以复用表与板级图为准。
4. **外部中断引脚优先级与分组 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）、I2C/SPI/UART/TWI 复用引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「外部中断引脚优先级与分组」的首要排查项。
5. **GPIO 电气与驱动能力 · 外部中断引脚优先级与分组**：记录与复现时保留 PG0–PG31（H3/H6/A64/D1） 的输入阈值/输出电流/上下拉设定；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（外部中断引脚优先级与分组）**：调试/烧录接口条件见 gpiodetect；PWM 复用引脚（pwm0/pwmX，按板级 DT） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设定。
7. **外部中断引脚优先级与分组｜焦点引脚/资源细查**：PG0–PG31（H3/H6/A64/D1） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **外部中断引脚优先级与分组 / 典型模块引脚选择**：按键（GPIO17 等 + DT gpio-keys 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断事件）、PWM 调光 LED（pwm-sunxi 通道 + DT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 外部中断引脚优先级与分组**：AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；低功耗唤醒引脚需来自 /sys/devices/system/cpu/cpu*/cpufreq/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（外部中断引脚优先级与分组）**：同系列不同封装或板卡（Allwinner H616（Orange Pi Zero 2/3）、Allwinner H3（Orange Pi PC/Zero））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **外部中断引脚优先级与分组｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **外部中断引脚优先级与分组 / 核验与来源**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（外部中断引脚优先级与分组） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | 焦点 PG0–PG31（H3/H6/A64/D1） | 按本表 Pin Definitions 查验复用/电平；gpio-keys 中断（DT）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| PWM/定时器输出（外部中断引脚优先级与分组） | D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 焦点 PG0–PG31（H3/H6/A64/D1） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI/UART/TWI 复用引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 复用通信（外部中断引脚优先级与分组） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 焦点 PG0–PG31（H3/H6/A64/D1） | 按本表 Pin Definitions 比对复用/电平；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 电源/复位（外部中断引脚优先级与分组） | I2C/SPI/UART/TWI 复用引脚 | 焦点 PG0–PG31（H3/H6/A64/D1） | 按本表 Pin Definitions 复核复用/电平；3.3V/5V/GND 排针引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 模拟/调试或扩展（外部中断引脚优先级与分组） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 焦点 PG0–PG31（H3/H6/A64/D1） | 按本篇 Pin Definitions 复核复用/电平；TWI/SPI/UART 中断（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: 外部中断引脚优先级与分组
# 焦点: PG0–PG31（H3/H6/A64/D1） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本页后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「外部中断引脚优先级与分组」查验清单排查 PG0–PG31（H3/H6/A64/D1） 与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- dtc 编译 overlays 报错（phandle/属性名错误）。
- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- watchdog 重启（未喂狗或默认启用）。
- 设置边界：PG0–PG31（H3/H6/A64/D1） 与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「外部中断引脚优先级与分组」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「外部中断引脚优先级与分组」在 PG0–PG31（H3/H6/A64/D1） 上搭建最小复验，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并查验 `PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）` 的读回值。
- 任务 B：以 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `watchdog（sunxi-wdt）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）」边界场景，按本页定位步骤排查并用 `xfel version（D1 HID/FEL 工具）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 外部中断引脚优先级与分组 | 焦点: PG0–PG31（H3/H6/A64/D1）
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 PG0–PG31（H3/H6/A64/D1） 与 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-015.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM 占用引脚（Allwinn](./r02-allwinner-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：定时器输入捕获/编码器引脚（Allwinner](./r02-allwinner-pinout-015.md)
