---
title: "RK3568/RK3566/RK3588 引脚映射速查表：pinctrl 引脚复用与调试串口（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：pinctrl 引脚复用与调试串口；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：pinctrl 引脚复用与调试串口（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **pinctrl 引脚复用与调试串口｜适用封装与引脚总览**：RK3568/RK3566/RK3588 适用 RK3588S（Orange Pi 5 / Radxa Rock 5A）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；Linux 全局 GPIO 编号 = bank×32 + port×8 + pin（例：GPIO1_B2 = 1×32 + 1×8 + 2 = 42；GPIO0_A0 = 0）；RK3588 各组/引脚按封装与板级排针引出，需查板级 DT 与原理图。本篇聚焦「pinctrl 引脚复用与调试串口」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **pinctrl 引脚复用与调试串口 / 复用与方向设置机制**：GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）、GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 决定引脚方向与复用；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。本篇焦点资源为 GPIO2_A0–GPIO2_D7（bank2），需与 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · pinctrl 引脚复用与调试串口**：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，防止悬浮抖动；定时器资源：PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；PWM 资源：Rockchip 也有 PWM 风扇/背光控制。常用向量/通道参考 pwm-rockchip 中断、I2C/SPI/UART DMA 中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（pinctrl 引脚复用与调试串口）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）、I2C 引脚（i2cX_SDA/SCL 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「pinctrl 引脚复用与调试串口」的首要排查项。
5. **pinctrl 引脚复用与调试串口｜GPIO 电气与驱动能力**：先查验 GPIO2_A0–GPIO2_D7（bank2） 的输入阈值/输出电流/上下拉设置；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **pinctrl 引脚复用与调试串口 / 调试、烧录与启动复用**：调试/烧录接口条件见 gpioset -c gpiochip0 42=1；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设定。
7. **焦点引脚/资源细查 · pinctrl 引脚复用与调试串口**：GPIO2_A0–GPIO2_D7（bank2） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（pinctrl 引脚复用与调试串口）**：舵机 SG90（50 Hz PWM，需外部 5V 供电共地）、无源蜂鸣器（PWM 通道）、继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **pinctrl 引脚复用与调试串口｜低功耗与定时引脚约束**：注意 eMMC/SD 数据落盘；低功耗唤醒引脚需来自 /sys/power/state（mem/disk 若支持） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **pinctrl 引脚复用与调试串口 / 封装/板卡/版本差异**：同系列不同封装或板卡（RK3568 EVB、RK3568（Rock 3A / 泰山派））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · pinctrl 引脚复用与调试串口**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（pinctrl 引脚复用与调试串口）**：核验日期 2026-12-16；参照 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（pinctrl 引脚复用与调试串口） | GPIO3_A0–GPIO3_D7（bank3） | 焦点 GPIO2_A0–GPIO2_D7（bank2） | 按本表 Pin Definitions 查验复用/电平；pwm-rockchip 中断（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| PWM/定时器输出（pinctrl 引脚复用与调试串口） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 焦点 GPIO2_A0–GPIO2_D7（bank2） | 按本篇 Pin Definitions 查验复用/电平；I2C 引脚（i2cX_SDA/SCL 复用）（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 复用通信（pinctrl 引脚复用与调试串口） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 焦点 GPIO2_A0–GPIO2_D7（bank2） | 按本表 Pin Definitions 比对复用/电平；watchdog（dw_wdt）（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 电源/复位（pinctrl 引脚复用与调试串口） | I2C 引脚（i2cX_SDA/SCL 复用） | 焦点 GPIO2_A0–GPIO2_D7（bank2） | 按本表 Pin Definitions 查验复用/电平；UART 引脚（uartX_TX/RX 复用）（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |
| 模拟/调试或扩展（pinctrl 引脚复用与调试串口） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 焦点 GPIO2_A0–GPIO2_D7（bank2） | 按本表 Pin Definitions 比对复用/电平；rk808/rk806 PMIC 中断（RK3588S（Orange Pi 5 / Radxa Rock 5A）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: pinctrl 引脚复用与调试串口
# 焦点: GPIO2_A0–GPIO2_D7（bank2） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「pinctrl 引脚复用与调试串口」场景，先锁定焦点资源 GPIO2_A0–GPIO2_D7（bank2） 与 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「pinctrl 引脚复用与调试串口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「pinctrl 引脚复用与调试串口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「pinctrl 引脚复用与调试串口」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）` 的读回值。
- 任务 B：以 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `gpio-keys 中断（设备树）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树编译失败（dtc: ERROR (phandle_references)）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: pinctrl 引脚复用与调试串口 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本页围绕「pinctrl 引脚复用与调试串口」整理，焦点 GPIO2_A0–GPIO2_D7（bank2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-001.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：定时器通道与 PWM 输出引脚（RK3](./r02-rockchip-pinout-023.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK356](./r02-rockchip-porting-001.md)
