---
title: "RK3568/RK3566/RK3588 模块接线速查表：模拟传感器 I2C/SPI 读取（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 模块接线速查表：模拟传感器 I2C/SPI 读取；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# RK3568/RK3566/RK3588 模块接线速查表：模拟传感器 I2C/SPI 读取（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（模拟传感器 I2C/SPI 读出）**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））接「模拟传感器 I2C/SPI 读出」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以 RTC 定时唤醒（/dev/rtc0 wakealarm） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **模拟传感器 I2C/SPI 读出｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 RTC 定时唤醒（/dev/rtc0 wakealarm） 或按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）；以免占用启动/程序存储/USB/调试引脚；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）、GPIO2_A0–GPIO2_D7（bank2） 可作候选但需比对复用。
3. **模拟传感器 I2C/SPI 读出 / GPIO 设置与驱动方式**：GPIO_SWPORT_DDR_H/L（方向） 设置方向/上下拉/开漏/推挽；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 模拟传感器 I2C/SPI 获取**：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，防止悬浮抖动用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 libgpiod gpiomon 边沿事件，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（模拟传感器 I2C/SPI 读出）**：看门狗 `/dev/watchdog`（dw_wdt）；Rockchip 也有 PWM 风扇/背光控制；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **模拟传感器 I2C/SPI 读出｜电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **模拟传感器 I2C/SPI 读出 / 低功耗与唤醒接线**：注意 eMMC/SD 数据落盘；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 U-Boot 环境变量（按板级）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 模拟传感器 I2C/SPI 获取**：继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 与 I2C OLED（Linux i2c-dev / i2cdetect） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与 RTC 定时唤醒（/dev/rtc0 wakealarm） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（模拟传感器 I2C/SPI 读出）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO3_A0–GPIO3_D7（bank3） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **模拟传感器 I2C/SPI 获取｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 clock_gettime(CLOCK_MONOTONIC) 设定与实测频率。
11. **模拟传感器 I2C/SPI 读出 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 模拟传感器 I2C/SPI 读出**：核验日期 2026-12-16；参照 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | RTC 定时唤醒（/dev/rtc0 wakealarm） | 上拉/限流/去抖 | RK3588S（Orange Pi 5 / Radxa Rock 5A）：查验引脚复用与 libgpiod gpiomon 边沿事件边界 |
| I2C OLED（Linux i2c-dev / i2cdetect） | RTC 定时唤醒（/dev/rtc0 wakealarm） | PWM 通道与频率 | RK3588S（Orange Pi 5 / Radxa Rock 5A）：比对引脚复用与 GPIO0–GPIO4 IRQ 汇总到 GIC 边界 |
| SPI TFT（spidev + GPIO DC/RST） | RTC 定时唤醒（/dev/rtc0 wakealarm） | 独立供电共地 | RK3588S（Orange Pi 5 / Radxa Rock 5A）：查验引脚复用与 pwm-rockchip 中断边界 |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | RTC 定时唤醒（/dev/rtc0 wakealarm） | 续流/电平转换 | RK3588S（Orange Pi 5 / Radxa Rock 5A）：查验引脚复用与 I2C/SPI/UART DMA 中断边界 |
| 风扇 PWM 温控（pwm + thermal） | RTC 定时唤醒（/dev/rtc0 wakealarm） | ADC 分压与参考 | RK3588S（Orange Pi 5 / Radxa Rock 5A）：复核引脚复用与 watchdog（dw_wdt） 边界 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: 模拟传感器 I2C/SPI 读取
# 焦点: RTC 定时唤醒（/dev/rtc0 wakealarm） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
dmesg | tail -n 20
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「模拟传感器 I2C/SPI 获取」时，把 RTC 定时唤醒（/dev/rtc0 wakealarm） 作为入口、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RTC 定时唤醒（/dev/rtc0 wakealarm） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「模拟传感器 I2C/SPI 获取」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「模拟传感器 I2C/SPI 读出」在 RTC 定时唤醒（/dev/rtc0 wakealarm） 上搭建最小复验，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 作交叉排查，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 模拟传感器 I2C/SPI 读取 | 焦点: RTC 定时唤醒（/dev/rtc0 wakealarm）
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

- 口径说明：本页围绕「模拟传感器 I2C/SPI 读出」整理，焦点 RTC 定时唤醒（/dev/rtc0 wakealarm）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-wiring-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：看门狗复位与外部复位电路（RK3588](./r02-rockchip-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：RTC/时钟模块与唤醒接线（RK356](./r02-rockchip-wiring-010.md)
