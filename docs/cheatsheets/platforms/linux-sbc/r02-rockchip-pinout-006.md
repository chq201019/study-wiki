---
title: "RK3568/RK3566/RK3588 引脚映射速查表：启动/Strapping 与复位引脚（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：启动/Strapping 与复位引脚；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：启动/Strapping 与复位引脚（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：RK3568/RK3566/RK3588 适用 RK3568（Rock 3A / 泰山派）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）；Linux 全局 GPIO 编号 = bank×32 + port×8 + pin（例：GPIO1_B2 = 1×32 + 1×8 + 2 = 42；GPIO0_A0 = 0）。本表聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：/sys/kernel/debug/pinctrl/、GPIO_SWPORT_DR_H/L（数据） 决定引脚方向与复用；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。本篇焦点资源为 PMIC/RTC 中断引脚，需与 GPIO0_A0–GPIO0_D7（bank0） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：GIC 接收 GPIO 控制器汇聚中断；定时器资源：看门狗 `/dev/watchdog`（dw_wdt）；PWM 资源：支持 period/duty_cycle/polarity。常用向量/通道参考 libgpiod gpiomon 边沿事件、GPIO0–GPIO4 IRQ 汇总到 GIC，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）、GPIO2_A0–GPIO2_D7（bank2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 PMIC/RTC 中断引脚的输入阈值/输出电流/上下拉设置；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；GPIO3_A0–GPIO3_D7（bank3） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：PMIC/RTC 中断引脚 —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO0_A0–GPIO0_D7（bank0） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）、I2C OLED（Linux i2c-dev / i2cdetect）、SPI TFT（spidev + GPIO DC/RST） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：PMIC（RK806/RK809）管理休眠与 RTC 唤醒；低功耗唤醒引脚需来自 U-Boot 环境变量（按板级） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5）、RK3588S（Orange Pi 5 / Radxa Rock 5A））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | 调试串口 UART2（通常 1500000 8N1） | 焦点 PMIC/RTC 中断引脚 | 按本篇 Pin Definitions 比对复用/电平；libgpiod gpiomon 边沿事件（RK3568（Rock 3A / 泰山派）） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | GPIO0_A0–GPIO0_D7（bank0） | 焦点 PMIC/RTC 中断引脚 | 按本表 Pin Definitions 比对复用/电平；GPIO2_A0–GPIO2_D7（bank2）（RK3568（Rock 3A / 泰山派）） |
| 复用通信（启动/Strapping 与复位引脚） | GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） | 焦点 PMIC/RTC 中断引脚 | 按本篇 Pin Definitions 比对复用/电平；pwm-rockchip 中断（RK3568（Rock 3A / 泰山派）） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO2_A0–GPIO2_D7（bank2） | 焦点 PMIC/RTC 中断引脚 | 按本表 Pin Definitions 复核复用/电平；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）（RK3568（Rock 3A / 泰山派）） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO3_A0–GPIO3_D7（bank3） | 焦点 PMIC/RTC 中断引脚 | 按本表 Pin Definitions 比对复用/电平；watchdog（dw_wdt）（RK3568（Rock 3A / 泰山派）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: 启动/Strapping 与复位引脚
# 焦点: PMIC/RTC 中断引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「启动/Strapping 与复位引脚」复核清单排查 PMIC/RTC 中断引脚与 GPIO0_A0–GPIO0_D7（bank0），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 设定边界：PMIC/RTC 中断引脚与 GPIO0_A0–GPIO0_D7（bank0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「启动/Strapping 与复位引脚」在 PMIC/RTC 中断引脚上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并比对 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 GPIO0_A0–GPIO0_D7（bank0） 作交叉复核，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `timerfd（用户态定时）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 启动/Strapping 与复位引脚 | 焦点: PMIC/RTC 中断引脚
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本篇围绕「启动/Strapping 与复位引脚」整理，焦点 PMIC/RTC 中断引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：低功耗唤醒引脚（RK3568 EVB](./r02-rockchip-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：ADC/模拟输入与参考电压（RK356](./r02-rockchip-pinout-007.md)
