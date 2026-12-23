---
title: "全志 H3/H6/A64/D1 引脚映射速查表：板载 LED 与按键引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：板载 LED 与按键引脚；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：板载 LED 与按键引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：全志 H3/H6/A64/D1 适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；端口按 SoC 分组：H3：PA/PC/PD/PE/PF/PG/PL；H6：PA/PC/PD/PE/PF/PG/PH/PL（按型号封装）。本篇聚焦「板载 LED 与按键引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：Pn_PULL0–1（上下拉）、Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 决定引脚方向与复用；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码。本篇焦点资源为 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用），需与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 一并复核是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）；定时器资源：AXP PMIC RTC/唤醒；PWM 资源：软件 PWM 精度低。常用向量/通道参考 libgpiod gpiomon 边沿事件、PIO 端口中断（PA/PC/PD/PE/PF/PG/PL），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）PG0–PG31（H3/H6/A64/D1）、PL0–PL15（H3/H6/A64，低速外设/GPIO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前查验 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 的输入阈值/输出电流/上下拉设置；sysfs GPIO 已弃用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev 与 DT i2c 节点）、SPI TFT（spidev + GPIO 控制） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 校验；低功耗唤醒引脚需来自 U-Boot 环境变量相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Allwinner H6（Orange Pi 3/One Plus）、Allwinner A64（Pine64/Orange Pi Win））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | PE0–PE31（H3/H6/A64） | 焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 按本篇 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| PWM/定时器输出（板载 LED 与按键引脚） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 按本篇 Pin Definitions 比对复用/电平；PL0–PL15（H3/H6/A64，低速外设/GPIO）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 复用通信（板载 LED 与按键引脚） | PG0–PG31（H3/H6/A64/D1） | 焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 按本篇 Pin Definitions 查验复用/电平；pwm-sunxi 中断（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 电源/复位（板载 LED 与按键引脚） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | 焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 按本表 Pin Definitions 复核复用/电平；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 按本表 Pin Definitions 复核复用/电平；watchdog（sunxi-wdt）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: 板载 LED 与按键引脚
# 焦点: PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
dmesg | tail -n 20
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「板载 LED 与按键引脚」时，把 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 作为入口、PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「板载 LED 与按键引脚」在 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并复核 `Pn_PULL0–1（上下拉）` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉排查，对照 `设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm）` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「watchdog 重启（未喂狗或默认启用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 板载 LED 与按键引脚 | 焦点: PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本页围绕「板载 LED 与按键引脚」整理，焦点 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：I2C/SPI/UART 复用引脚（Allwin](./r02-allwinner-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：电源、地与去耦引脚（Allwinner H616](./r02-allwinner-pinout-010.md)
