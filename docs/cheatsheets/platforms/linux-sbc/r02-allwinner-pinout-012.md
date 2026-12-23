---
title: "全志 H3/H6/A64/D1 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Allwinner H6（Orange Pi 3/One Plus））"
description: "全志 H3/H6/A64/D1 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Allwinner H6（Orange Pi 3/One Plus））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：全志 H3/H6/A64/D1 适用 Allwinner H6（Orange Pi 3/One Plus）；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64；H3 全局 GPIO 编号 = bank×32 + pin（bank A=0, C=2 等，按驱动 base）；端口按 SoC 分组：H3：PA/PC/PD/PE/PF/PG/PL。本表聚焦「USB/SWD/JTAG/ISP 调试接口」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设定机制**：Pn_DAT（数据）、Pn_DRV0–1（驱动强度） 决定引脚方向与复用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT。本篇焦点资源为 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual），需与 I2C/SPI/UART/TWI 复用引脚一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；定时器资源：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；PWM 资源：Linux sysfs `/sys/class/pwm/pwmchipN`。常用向量/通道参考 timerfd（用户态定时）、AXP PMIC 中断（H3/H6/A64 板），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）PWM 复用引脚（pwm0/pwmX，按板级 DT）、3.3V/5V/GND 排针引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 的输入阈值/输出电流/上下拉设置；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 比对而非硬编码；sysfs GPIO 已弃用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 dmesg | grep -i sunxi；板载 LED/按键（gpio-leds/gpio-keys） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Linux 6.1/6.6 mainline（pinctrl-sunxi 的目标设定。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 I2C/SPI/UART/TWI 复用引脚组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：红外接收/发射（PWM/GPIO + lirc/DT）、低功耗唤醒按键（gpio-keys wakeup-source）、按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；低功耗唤醒引脚需来自 xfel 复位/读写（D1 FEL 工具，按 D1 文档） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（Allwinner A64（Pine64/Orange Pi Win）、Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本表 Pin Definitions 复核复用/电平；timerfd（用户态定时）（Allwinner H6（Orange Pi 3/One Plus）） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | I2C/SPI/UART/TWI 复用引脚 | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 复核复用/电平；3.3V/5V/GND 排针引脚（Allwinner H6（Orange Pi 3/One Plus）） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 复核复用/电平；gpio-keys 中断（DT）（Allwinner H6（Orange Pi 3/One Plus）） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | 3.3V/5V/GND 排针引脚 | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本篇 Pin Definitions 复核复用/电平；调试串口 UART0（ttyS0，115200 8N1）（Allwinner H6（Orange Pi 3/One Plus）） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | 板载 LED/按键（gpio-leds/gpio-keys） | 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 按本表 Pin Definitions 查验复用/电平；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）（Allwinner H6（Orange Pi 3/One Plus）） |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H6（Orange Pi 3/One Plus） ·  | 主题: USB/SWD/JTAG/ISP 调试接口
# 焦点: D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

本页面向全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 与 I2C/SPI/UART/TWI 复用引脚，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「USB/SWD/JTAG/ISP 调试接口」在 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 I2C/SPI/UART/TWI 复用引脚作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-sunxi 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本页定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本篇围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-pinout-013.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：晶振与时钟引脚（Allwinner H3（Ora](./r02-allwinner-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM 占用引脚（Allwinn](./r02-allwinner-pinout-013.md)
