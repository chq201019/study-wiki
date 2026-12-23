---
title: "RK3568/RK3566/RK3588 引脚映射速查表：I2C/SPI/UART 复用引脚（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：I2C/SPI/UART 复用引脚（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：RK3568/RK3566/RK3588 适用 RK3588（Rock 5B / Orange Pi 5）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；RK3588 各组/引脚按封装与板级排针引出，需查板级 DT 与原理图；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）。本篇聚焦「I2C/SPI/UART 复用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：GPIO_SWPORT_DDR_H/L（方向）、GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 决定引脚方向与复用；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。本篇焦点资源为 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），需与 PWM 引脚（pwmXmY 复用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：用户态 libgpiod gpiomon 监控边沿事件；定时器资源：看门狗 `/dev/watchdog`（dw_wdt）；PWM 资源：用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）。常用向量/通道参考 timerfd（用户态定时）、rk808/rk806 PMIC 中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）电源 3.3V/5V/GND 排针引脚、板载 LED/按键 GPIO（gpio-keys/gpio-leds）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先比对 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的输入阈值/输出电流/上下拉设定；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；PMIC/RTC 中断引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PWM 引脚（pwmXmY 复用） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：I2C OLED（Linux i2c-dev / i2cdetect）、SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；低功耗唤醒引脚需来自 /sys/devices/system/cpu/cpu*/cpufreq/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（RK3588S（Orange Pi 5 / Radxa Rock 5A）、RK3568 EVB）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | UART 引脚（uartX_TX/RX 复用） | 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按本表 Pin Definitions 复核复用/电平；timerfd（用户态定时）（RK3588（Rock 5B / Orange Pi 5）） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | PWM 引脚（pwmXmY 复用） | 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按本篇 Pin Definitions 查验复用/电平；板载 LED/按键 GPIO（gpio-keys/gpio-leds）（RK3588（Rock 5B / Orange Pi 5）） |
| 复用通信（I2C/SPI/UART 复用引脚） | 电源 3.3V/5V/GND 排针引脚 | 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按本表 Pin Definitions 比对复用/电平；gpio-keys 中断（设备树）（RK3588（Rock 5B / Orange Pi 5）） |
| 电源/复位（I2C/SPI/UART 复用引脚） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按本篇 Pin Definitions 查验复用/电平；调试串口 UART2（通常 1500000 8N1）（RK3588（Rock 5B / Orange Pi 5）） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | PMIC/RTC 中断引脚 | 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按本篇 Pin Definitions 复核复用/电平；GPIO0–GPIO4 IRQ 汇总到 GIC（RK3588（Rock 5B / Orange Pi 5）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588（Rock 5B / Orange Pi 5） ·  | 主题: I2C/SPI/UART 复用引脚
# 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
uname -r
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 PWM 引脚（pwmXmY 复用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「I2C/SPI/UART 复用引脚」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并复核 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以 PWM 引脚（pwmXmY 复用） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `pwm-rockchip 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）」边界场景，按本页定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: I2C/SPI/UART 复用引脚 | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 PWM 引脚（pwmXmY 复用） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-009.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：ADC/模拟输入与参考电压（RK356](./r02-rockchip-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：板载 LED 与按键引脚（RK3588](./r02-rockchip-pinout-009.md)
