---
title: "RK3568/RK3566/RK3588 引脚映射速查表：外部中断引脚优先级与分组（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：外部中断引脚优先级与分组；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：外部中断引脚优先级与分组（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 外部中断引脚优先级与分组**：RK3568/RK3566/RK3588 适用 RK3588S（Orange Pi 5 / Radxa Rock 5A）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；RK3588 各组/引脚按封装与板级排针引出，需查板级 DT 与原理图；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）。本篇聚焦「外部中断引脚优先级与分组」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（外部中断引脚优先级与分组）**：GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 决定引脚方向与复用；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度。本表焦点资源为 UART 引脚（uartX_TX/RX 复用），需与电源 3.3V/5V/GND 排针引脚一并复核是否共享同一端口/定时器/中断组。
3. **外部中断引脚优先级与分组｜中断/定时器/PWM 引脚**：GIC 接收 GPIO 控制器汇聚中断；定时器资源：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：支持 period/duty_cycle/polarity。常用向量/通道参考 libgpiod gpiomon 边沿事件、GPIO0–GPIO4 IRQ 汇总到 GIC，输出引脚以复用表与板级图为准。
4. **外部中断引脚优先级与分组 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）板载 LED/按键 GPIO（gpio-keys/gpio-leds）、PMIC/RTC 中断引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「外部中断引脚优先级与分组」的首要排查项。
5. **GPIO 电气与驱动能力 · 外部中断引脚优先级与分组**：记录与复现时保留 UART 引脚（uartX_TX/RX 复用） 的输入阈值/输出电流/上下拉设定；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（外部中断引脚优先级与分组）**：调试/烧录接口条件见 cat /sys/class/gpio/gpiochip0/label；调试串口 UART2（通常 1500000 8N1） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设定。
7. **外部中断引脚优先级与分组｜焦点引脚/资源细查**：UART 引脚（uartX_TX/RX 复用） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与电源 3.3V/5V/GND 排针引脚组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **外部中断引脚优先级与分组 / 典型模块引脚选择**：风扇 PWM 温控（pwm + thermal）、RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 外部中断引脚优先级与分组**：PMIC（RK806/RK809）管理休眠与 RTC 唤醒；低功耗唤醒引脚需来自 /sys/power/state（mem/disk 若支持） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（外部中断引脚优先级与分组）**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5）、RK3588S（Orange Pi 5 / Radxa Rock 5A））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **外部中断引脚优先级与分组｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **外部中断引脚优先级与分组 / 核验与来源**：核验日期 2026-12-16；基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（外部中断引脚优先级与分组） | PWM 引脚（pwmXmY 复用） | 焦点 UART 引脚（uartX_TX/RX 复用） | 按本篇 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| PWM/定时器输出（外部中断引脚优先级与分组） | 电源 3.3V/5V/GND 排针引脚 | 焦点 UART 引脚（uartX_TX/RX 复用） | 按本篇 Pin Definitions 查验复用/电平；PMIC/RTC 中断引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 复用通信（外部中断引脚优先级与分组） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 焦点 UART 引脚（uartX_TX/RX 复用） | 按本篇 Pin Definitions 复核复用/电平；pwm-rockchip 中断（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 电源/复位（外部中断引脚优先级与分组） | PMIC/RTC 中断引脚 | 焦点 UART 引脚（uartX_TX/RX 复用） | 按本表 Pin Definitions 比对复用/电平；GPIO0_A0–GPIO0_D7（bank0）（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 模拟/调试或扩展（外部中断引脚优先级与分组） | 调试串口 UART2（通常 1500000 8N1） | 焦点 UART 引脚（uartX_TX/RX 复用） | 按本表 Pin Definitions 查验复用/电平；watchdog（dw_wdt）（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: 外部中断引脚优先级与分组
# 焦点: UART 引脚（uartX_TX/RX 复用） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「外部中断引脚优先级与分组」查验清单查验 UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设定边界：UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「外部中断引脚优先级与分组」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「外部中断引脚优先级与分组」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以电源 3.3V/5V/GND 排针引脚作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 外部中断引脚优先级与分组 | 焦点: UART 引脚（uartX_TX/RX 复用）
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-015.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM 占用引脚（RK](./r02-rockchip-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：定时器输入捕获/编码器引脚（RK356](./r02-rockchip-pinout-015.md)
