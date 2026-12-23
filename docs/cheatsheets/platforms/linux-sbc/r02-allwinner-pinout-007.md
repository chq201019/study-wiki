---
title: "全志 H3/H6/A64/D1 引脚映射速查表：ADC/模拟输入与参考电压（Allwinner H6（Orange Pi 3/One Plus））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：ADC/模拟输入与参考电压；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：ADC/模拟输入与参考电压（Allwinner H6（Orange Pi 3/One Plus））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：全志 H3/H6/A64/D1 适用 Allwinner H6（Orange Pi 3/One Plus）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；H3 全局 GPIO 编号 = bank×32 + pin（bank A=0, C=2 等，按驱动 base）；端口按 SoC 分组：H3：PA/PC/PD/PE/PF/PG/PL。本篇聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · ADC/模拟输入与参考电压**：Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）、pinctrl-sunxi 设备树（allwinner,pins / function / bias） 决定引脚方向与复用；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码；sysfs GPIO 已弃用。本篇焦点资源为 PE0–PE31（H3/H6/A64），需与 PG0–PG31（H3/H6/A64/D1） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；定时器资源：用户态 timerfd/clock_gettime；PWM 资源：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）。常用向量/通道参考 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）、pwm-sunxi 中断，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）PL0–PL15（H3/H6/A64，低速外设/GPIO）、D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 PE0–PE31（H3/H6/A64） 的输入阈值/输出电流/上下拉设定；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 使用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 gpioget -c gpiochip0 6；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：PE0–PE31（H3/H6/A64） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PG0–PG31（H3/H6/A64/D1） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：PWM 调光 LED（pwm-sunxi 通道 + DT）、舵机 SG90（50 Hz PWM，外部 5V 供电共地）、无源蜂鸣器（PWM 通道） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：注意 SD/eMMC 落盘；低功耗唤醒引脚需来自 /sys/power/state 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（Allwinner H6（Orange Pi 3/One Plus）、Allwinner A64（Pine64/Orange Pi Win））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；参照 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 焦点 PE0–PE31（H3/H6/A64） | 按本表 Pin Definitions 比对复用/电平；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）（Allwinner H6（Orange Pi 3/One Plus）） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | PG0–PG31（H3/H6/A64/D1） | 焦点 PE0–PE31（H3/H6/A64） | 按本表 Pin Definitions 复核复用/电平；D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）（Allwinner H6（Orange Pi 3/One Plus）） |
| 复用通信（ADC/模拟输入与参考电压） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | 焦点 PE0–PE31（H3/H6/A64） | 按本篇 Pin Definitions 比对复用/电平；TWI/SPI/UART 中断（Allwinner H6（Orange Pi 3/One Plus）） |
| 电源/复位（ADC/模拟输入与参考电压） | D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 焦点 PE0–PE31（H3/H6/A64） | 按本篇 Pin Definitions 比对复用/电平；I2C/SPI/UART/TWI 复用引脚（Allwinner H6（Orange Pi 3/One Plus）） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 焦点 PE0–PE31（H3/H6/A64） | 按本表 Pin Definitions 复核复用/电平；timerfd（用户态定时）（Allwinner H6（Orange Pi 3/One Plus）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H6（Orange Pi 3/One Plus） ·  | 主题: ADC/模拟输入与参考电压
# 焦点: PE0–PE31（H3/H6/A64） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
uname -r
```

## 使用与核验建议

围绕全志 H3/H6/A64/D1 的「ADC/模拟输入与参考电压」，先在实板或仿真中测试 PE0–PE31（H3/H6/A64），再对照 PG0–PG31（H3/H6/A64/D1） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- 复现边界：的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「ADC/模拟输入与参考电压」在 PE0–PE31（H3/H6/A64） 上搭建最小复验，记录 `xfel version（D1 HID/FEL 工具）` 的输出，并比对 `Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）` 的读回值。
- 任务 B：以 PG0–PG31（H3/H6/A64/D1） 作交叉查验，对照 `/dev/rtc0（AXP/内部 RTC，wakealarm）` 与 `AXP PMIC 中断（H3/H6/A64 板）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「watchdog 重启（未喂狗或默认启用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: ADC/模拟输入与参考电压 | 焦点: PE0–PE31（H3/H6/A64）
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H6（Orange Pi 3/One Plus），主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-008.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：启动/Strapping 与复位引脚（Allwi](./r02-allwinner-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：I2C/SPI/UART 复用引脚（Allwin](./r02-allwinner-pinout-008.md)
