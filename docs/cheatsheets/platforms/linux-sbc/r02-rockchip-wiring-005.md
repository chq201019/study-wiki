---
title: "RK3568/RK3566/RK3588 模块接线速查表：中断按键与低功耗唤醒（RK3568 EVB）"
description: "RK3568/RK3566/RK3588 模块接线速查表：中断按键与低功耗唤醒；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：中断按键与低功耗唤醒（RK3568 EVB）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：RK3568/RK3566/RK3588（RK3568 EVB）接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 或 SPI TFT（spidev + GPIO DC/RST）；以免占用启动/程序存储/USB/调试引脚；GPIO0_A0–GPIO0_D7（bank0）、GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：GPIO_SWPORT_DR_H/L（数据） 设定方向/上下拉/开漏/推挽；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：用户态 libgpiod gpiomon 监控边沿事件用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 I2C/SPI/UART DMA 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/devices/system/cpu/cpu*/cpufreq/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与旋转编码器 EC11（两路 GPIO 中断 + 去抖） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（spidev + GPIO DC/RST） 与继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO2_A0–GPIO2_D7（bank2） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpiodetect 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 上拉/限流/去抖 | RK3568 EVB：复核引脚复用与 I2C/SPI/UART DMA 中断边界 |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | PWM 通道与频率 | RK3568 EVB：复核引脚复用与 watchdog（dw_wdt） 边界 |
| PWM 调光 LED（PWM 节点 + pinmux） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 独立供电共地 | RK3568 EVB：查验引脚复用与 timerfd（用户态定时） 边界 |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 续流/电平转换 | RK3568 EVB：查验引脚复用与 rk808/rk806 PMIC 中断边界 |
| 无源蜂鸣器（PWM 通道） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | ADC 分压与参考 | RK3568 EVB：查验引脚复用与 gpio-keys 中断（设备树） 边界 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568 EVB ·  | 主题: 中断按键与低功耗唤醒
# 焦点: 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568 EVB）的「中断按键与低功耗唤醒」时，把继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 作为入口、SPI TFT（spidev + GPIO DC/RST） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568 EVB）：围绕「中断按键与低功耗唤醒」在继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 上搭建最小复验，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并查验 `GPIO_SWPORT_DR_H/L（数据）` 的读回值。
- 任务 B：以 SPI TFT（spidev + GPIO DC/RST） 作交叉比对，对照 `timerfd_settime()（用户态）` 与 `libgpiod gpiomon 边沿事件` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i pinctrl` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 中断按键与低功耗唤醒 | 焦点: 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 与 SPI TFT（spidev + GPIO DC/RST） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-wiring-006.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 + 定时器正交解码（RK3](./r02-rockchip-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（RK3568（R](./r02-rockchip-wiring-006.md)
