---
title: "全志 H3/H6/A64/D1 模块接线速查表：光敏/LDR 与 ADC 分压（Allwinner H3（Orange Pi PC/Zero））"
description: "全志 H3/H6/A64/D1 模块接线速查表：光敏/LDR 与 ADC 分压；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：光敏/LDR 与 ADC 分压（Allwinner H3（Orange Pi PC/Zero））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））接「光敏/LDR 与 ADC 分压」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以低功耗唤醒按键（gpio-keys wakeup-source） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接低功耗唤醒按键（gpio-keys wakeup-source） 或旋转编码器 EC11（两路 GPIO 中断事件）；以免占用启动/程序存储/USB/调试引脚；板载 LED/按键（gpio-leds/gpio-keys）、调试串口 UART0（ttyS0，115200 8N1） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：pinctrl-sunxi 设备树（allwinner,pins / function / bias） 设置方向/上下拉/开漏/推挽；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 比对而非硬编码；sysfs GPIO 已弃用。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;` 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：用户态 timerfd/clock_gettime；H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：注意 SD/eMMC 落盘；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/devices/system/cpu/cpu*/cpufreq/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：I2C OLED（i2c-dev 与 DT i2c 节点） 与 SPI TFT（spidev + GPIO 控制） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；旋转编码器 EC11（两路 GPIO 中断事件） 与低功耗唤醒按键（gpio-keys wakeup-source） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA0–PA31（H3/H6/A64/D1 通用/外设复用） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED（i2c-dev 与 DT i2c 节点） | 低功耗唤醒按键（gpio-keys wakeup-source） | 上拉/限流/去抖 | Allwinner H3（Orange Pi PC/Zero）：查验引脚复用与 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 边界 |
| SPI TFT（spidev + GPIO 控制） | 低功耗唤醒按键（gpio-keys wakeup-source） | PWM 通道与频率 | Allwinner H3（Orange Pi PC/Zero）：复核引脚复用与 pwm-sunxi 中断边界 |
| 超声波 HC-SR04（GPIO + 分压） | 低功耗唤醒按键（gpio-keys wakeup-source） | 独立供电共地 | Allwinner H3（Orange Pi PC/Zero）：复核引脚复用与 TWI/SPI/UART 中断边界 |
| 1-Wire 温度（DT w1-gpio + GPIO4 等） | 低功耗唤醒按键（gpio-keys wakeup-source） | 续流/电平转换 | Allwinner H3（Orange Pi PC/Zero）：复核引脚复用与 watchdog（sunxi-wdt） 边界 |
| 红外接收/发射（PWM/GPIO + lirc/DT） | 低功耗唤醒按键（gpio-keys wakeup-source） | ADC 分压与参考 | Allwinner H3（Orange Pi PC/Zero）：查验引脚复用与 timerfd（用户态定时） 边界 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H3（Orange Pi PC/Zero） ·  | 主题: 光敏/LDR 与 ADC 分压
# 焦点: 低功耗唤醒按键（gpio-keys wakeup-source） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
uname -r
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「光敏/LDR 与 ADC 分压」时，把低功耗唤醒按键（gpio-keys wakeup-source） 作为入口、旋转编码器 EC11（两路 GPIO 中断事件） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点低功耗唤醒按键（gpio-keys wakeup-source） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「光敏/LDR 与 ADC 分压」在低功耗唤醒按键（gpio-keys wakeup-source） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并比对 `pinctrl-sunxi 设备树（allwinner,pins / function / bias）` 的读回值。
- 任务 B：以旋转编码器 EC11（两路 GPIO 中断事件） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `AXP PMIC 中断（H3/H6/A64 板）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 低功耗唤醒按键（gpio-keys wakeup-source）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H3（Orange Pi PC/Zero），主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-wiring-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：串口监视与日志过滤（Allwinner D1（](./r02-allwinner-toolchain-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：1-Wire DS18B20 温度传感器（All](./r02-allwinner-wiring-002.md)
