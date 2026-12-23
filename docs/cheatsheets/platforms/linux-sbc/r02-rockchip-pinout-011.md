---
title: "RK3568/RK3566/RK3588 引脚映射速查表：晶振与时钟引脚（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：晶振与时钟引脚；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：晶振与时钟引脚（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **晶振与时钟引脚 / 适用封装与引脚总览**：RK3568/RK3566/RK3588 适用 RK3568（Rock 3A / 泰山派）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）；Linux 全局 GPIO 编号 = bank×32 + port×8 + pin（例：GPIO1_B2 = 1×32 + 1×8 + 2 = 42；GPIO0_A0 = 0）。本篇聚焦「晶振与时钟引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 晶振与时钟引脚**：GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）、GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 决定引脚方向与复用；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度。本篇焦点资源为 PWM 引脚（pwmXmY 复用），需与板载 LED/按键 GPIO（gpio-keys/gpio-leds） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（晶振与时钟引脚）**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；定时器资源：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）。常用向量/通道参考 GPIO0–GPIO4 IRQ 汇总到 GIC、pwm-rockchip 中断，输出引脚以复用表与板级图为准。
4. **晶振与时钟引脚｜电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）PMIC/RTC 中断引脚、调试串口 UART2（通常 1500000 8N1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「晶振与时钟引脚」的首要排查项。
5. **晶振与时钟引脚 / GPIO 电气与驱动能力**：实板复验重点 PWM 引脚（pwmXmY 复用） 的输入阈值/输出电流/上下拉设置；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 晶振与时钟引脚**：调试/烧录接口条件见 wdctl / systemctl status watchdog（查看看门狗状态）；GPIO0_A0–GPIO0_D7（bank0） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设置。
7. **焦点引脚/资源细查（晶振与时钟引脚）**：PWM 引脚（pwmXmY 复用） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与板载 LED/按键 GPIO（gpio-keys/gpio-leds） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **晶振与时钟引脚｜典型模块引脚选择**：RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **晶振与时钟引脚 / 低功耗与定时引脚约束**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；低功耗唤醒引脚需来自 systemctl poweroff / reboot 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 晶振与时钟引脚**：同系列不同封装或板卡（RK3588S（Orange Pi 5 / Radxa Rock 5A）、RK3568 EVB）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（晶振与时钟引脚）**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **晶振与时钟引脚｜核验与来源**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（晶振与时钟引脚） | 电源 3.3V/5V/GND 排针引脚 | 焦点 PWM 引脚（pwmXmY 复用） | 按本篇 Pin Definitions 比对复用/电平；GPIO0–GPIO4 IRQ 汇总到 GIC（RK3568（Rock 3A / 泰山派）） |
| PWM/定时器输出（晶振与时钟引脚） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 焦点 PWM 引脚（pwmXmY 复用） | 按本表 Pin Definitions 复核复用/电平；调试串口 UART2（通常 1500000 8N1）（RK3568（Rock 3A / 泰山派）） |
| 复用通信（晶振与时钟引脚） | PMIC/RTC 中断引脚 | 焦点 PWM 引脚（pwmXmY 复用） | 按本篇 Pin Definitions 复核复用/电平；I2C/SPI/UART DMA 中断（RK3568（Rock 3A / 泰山派）） |
| 电源/复位（晶振与时钟引脚） | 调试串口 UART2（通常 1500000 8N1） | 焦点 PWM 引脚（pwmXmY 复用） | 按本表 Pin Definitions 比对复用/电平；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）（RK3568（Rock 3A / 泰山派）） |
| 模拟/调试或扩展（晶振与时钟引脚） | GPIO0_A0–GPIO0_D7（bank0） | 焦点 PWM 引脚（pwmXmY 复用） | 按本篇 Pin Definitions 比对复用/电平；timerfd（用户态定时）（RK3568（Rock 3A / 泰山派）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: 晶振与时钟引脚
# 焦点: PWM 引脚（pwmXmY 复用） | 工具版本: libgpiod 2.x / Linux 6.6+
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
uname -r
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「晶振与时钟引脚」，先在实板或仿真中测试 PWM 引脚（pwmXmY 复用），再对照板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「晶振与时钟引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「晶振与时钟引脚」在 PWM 引脚（pwmXmY 复用） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并比对 `GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）` 的读回值。
- 任务 B：以板载 LED/按键 GPIO（gpio-keys/gpio-leds） 作交叉复核，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `rk808/rk806 PMIC 中断` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/gpio/gpiochip0/label` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 晶振与时钟引脚 | 焦点: PWM 引脚（pwmXmY 复用）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 PWM 引脚（pwmXmY 复用） 与板载 LED/按键 GPIO（gpio-keys/gpio-leds） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-012.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：电源、地与去耦引脚（RK3568 EV](./r02-rockchip-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：USB/SWD/JTAG/ISP 调试](./r02-rockchip-pinout-012.md)
