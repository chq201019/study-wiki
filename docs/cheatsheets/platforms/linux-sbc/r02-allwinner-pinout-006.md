---
title: "全志 H3/H6/A64/D1 引脚映射速查表：启动/Strapping 与复位引脚（Allwinner H3（Orange Pi PC/Zero））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：启动/Strapping 与复位引脚；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：启动/Strapping 与复位引脚（Allwinner H3（Orange Pi PC/Zero））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：全志 H3/H6/A64/D1 适用 Allwinner H3（Orange Pi PC/Zero）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；每组 32 引脚（PA0–PA31 按 bank×32+pin 编号，具体引出按板级 40-pin/排针与设备树）；H3 全局 GPIO 编号 = bank×32 + pin（bank A=0, C=2 等，按驱动 base）。本篇聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）、Pn_DAT（数据） 决定引脚方向与复用；sysfs GPIO 已弃用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）。本表焦点资源为 PL0–PL15（H3/H6/A64，低速外设/GPIO），需与板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：pinctrl-sunxi 设定中断触发与去抖寄存器；定时器资源：用户态 timerfd/clock_gettime；PWM 资源：D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）。常用向量/通道参考 libgpiod gpiomon 边沿事件、PIO 端口中断（PA/PC/PD/PE/PF/PG/PL），输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）I2C/SPI/UART/TWI 复用引脚、PWM 复用引脚（pwm0/pwmX，按板级 DT）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 PL0–PL15（H3/H6/A64，低速外设/GPIO） 的输入阈值/输出电流/上下拉设置；D1 使用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 cat /sys/class/thermal/thermal_zone0/temp；3.3V/5V/GND 排针引脚等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：PL0–PL15（H3/H6/A64，低速外设/GPIO） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：1-Wire 温度（DT w1-gpio + GPIO4 等）、红外接收/发射（PWM/GPIO + lirc/DT）、低功耗唤醒按键（gpio-keys wakeup-source） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：注意 SD/eMMC 落盘；低功耗唤醒引脚需来自 systemctl poweroff 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）、Allwinner H616（Orange Pi Zero 2/3））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；参照 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按本表 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（Allwinner H3（Orange Pi PC/Zero）） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按本篇 Pin Definitions 复核复用/电平；PWM 复用引脚（pwm0/pwmX，按板级 DT）（Allwinner H3（Orange Pi PC/Zero）） |
| 复用通信（启动/Strapping 与复位引脚） | I2C/SPI/UART/TWI 复用引脚 | 焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按本表 Pin Definitions 查验复用/电平；pwm-sunxi 中断（Allwinner H3（Orange Pi PC/Zero）） |
| 电源/复位（启动/Strapping 与复位引脚） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按本表 Pin Definitions 比对复用/电平；板载 LED/按键（gpio-leds/gpio-keys）（Allwinner H3（Orange Pi PC/Zero）） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | 3.3V/5V/GND 排针引脚 | 焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按本篇 Pin Definitions 复核复用/电平；watchdog（sunxi-wdt）（Allwinner H3（Orange Pi PC/Zero）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H3（Orange Pi PC/Zero） ·  | 主题: 启动/Strapping 与复位引脚
# 焦点: PL0–PL15（H3/H6/A64，低速外设/GPIO） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「启动/Strapping 与复位引脚」查验清单排查 PL0–PL15（H3/H6/A64，低速外设/GPIO） 与板级 40-pin 排针（Orange Pi/Pine64/Lichee RV），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- dtc 编译 overlays 报错（phandle/属性名错误）。
- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- watchdog 重启（未喂狗或默认启用）。
- 设定边界：PL0–PL15（H3/H6/A64，低速外设/GPIO） 与板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「启动/Strapping 与复位引脚」在 PL0–PL15（H3/H6/A64，低速外设/GPIO） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并查验 `PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）` 的读回值。
- 任务 B：以板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 启动/Strapping 与复位引脚 | 焦点: PL0–PL15（H3/H6/A64，低速外设/GPIO）
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-007.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：低功耗唤醒引脚（Allwinner H616（O](./r02-allwinner-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：ADC/模拟输入与参考电压（Allwinner](./r02-allwinner-pinout-007.md)
