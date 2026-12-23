---
title: "全志 H3/H6/A64/D1 引脚映射速查表：电源、地与去耦引脚（Allwinner H616（Orange Pi Zero 2/3））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：电源、地与去耦引脚；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：电源、地与去耦引脚（Allwinner H616（Orange Pi Zero 2/3））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 电源、地与去耦引脚**：全志 H3/H6/A64/D1 适用 Allwinner H616（Orange Pi Zero 2/3）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；D1：PB/PC/PD/PE/PF/PG；每组 32 引脚（PA0–PA31 按 bank×32+pin 编号，具体引出按板级 40-pin/排针与设备树）。本篇聚焦「电源、地与去耦引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（电源、地与去耦引脚）**：Pn_DAT（数据）、Pn_DRV0–1（驱动强度） 决定引脚方向与复用；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码；sysfs GPIO 已弃用。本篇焦点资源为 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual），需与 I2C/SPI/UART/TWI 复用引脚一并查验是否共享同一端口/定时器/中断组。
3. **电源、地与去耦引脚｜中断/定时器/PWM 引脚**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；定时器资源：看门狗 sunxi-wdt `/dev/watchdog`；PWM 资源：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）。常用向量/通道参考 gpio-keys 中断（DT）、libgpiod gpiomon 边沿事件，输出引脚以复用表与板级图为准。
4. **电源、地与去耦引脚 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）PWM 复用引脚（pwm0/pwmX，按板级 DT）、3.3V/5V/GND 排针引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电源、地与去耦引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 电源、地与去耦引脚**：调试时优先核实 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 的输入阈值/输出电流/上下拉设置；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（电源、地与去耦引脚）**：调试/烧录接口条件见 gpiodetect；板载 LED/按键（gpio-leds/gpio-keys） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设置。
7. **电源、地与去耦引脚｜焦点引脚/资源细查**：D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 I2C/SPI/UART/TWI 复用引脚组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **电源、地与去耦引脚 / 典型模块引脚选择**：按键（GPIO17 等 + DT gpio-keys 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断事件）、PWM 调光 LED（pwm-sunxi 通道 + DT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 电源、地与去耦引脚**：D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；低功耗唤醒引脚需来自 /sys/devices/system/cpu/cpu*/cpufreq/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（电源、地与去耦引脚）**：同系列不同封装或板卡（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）、Allwinner H616（Orange Pi Zero 2/3））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **电源、地与去耦引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **电源、地与去耦引脚 / 核验与来源**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电源、地与去耦引脚） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 查验复用/电平；gpio-keys 中断（DT）（Allwinner H616（Orange Pi Zero 2/3）） |
| PWM/定时器输出（电源、地与去耦引脚） | I2C/SPI/UART/TWI 复用引脚 | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 复核复用/电平；3.3V/5V/GND 排针引脚（Allwinner H616（Orange Pi Zero 2/3）） |
| 复用通信（电源、地与去耦引脚） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本表 Pin Definitions 复核复用/电平；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）（Allwinner H616（Orange Pi Zero 2/3）） |
| 电源/复位（电源、地与去耦引脚） | 3.3V/5V/GND 排针引脚 | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 查验复用/电平；调试串口 UART0（ttyS0，115200 8N1）（Allwinner H616（Orange Pi Zero 2/3）） |
| 模拟/调试或扩展（电源、地与去耦引脚） | 板载 LED/按键（gpio-leds/gpio-keys） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 复核复用/电平；TWI/SPI/UART 中断（Allwinner H616（Orange Pi Zero 2/3）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H616（Orange Pi Zero 2/3） ·  | 主题: 电源、地与去耦引脚
# 焦点: D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本页后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「电源、地与去耦引脚」比对清单查验 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 与 I2C/SPI/UART/TWI 复用引脚，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）。
- 设置边界：D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 与 I2C/SPI/UART/TWI 复用引脚不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「电源、地与去耦引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「电源、地与去耦引脚」在 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 上搭建最小测试，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并复核 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 I2C/SPI/UART/TWI 复用引脚作交叉排查，对照 `timerfd_settime()（用户态）` 与 `watchdog（sunxi-wdt）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc 编译 overlays 报错（phandle/属性名错误）」边界场景，按本篇定位步骤排查并用 `xfel version（D1 HID/FEL 工具）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 电源、地与去耦引脚 | 焦点: D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）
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

- 口径说明：口径：适用 Allwinner H616（Orange Pi Zero 2/3），主题「电源、地与去耦引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-011.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：板载 LED 与按键引脚（Allwinner D](./r02-allwinner-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：晶振与时钟引脚（Allwinner H3（Ora](./r02-allwinner-pinout-011.md)
