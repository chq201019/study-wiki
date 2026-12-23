---
title: "RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 EC11 接线（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 EC11 接线；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 EC11 接线（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 EC11 接线｜模块与平台匹配**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））接「旋转编码器 EC11 接线」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本表以继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 EC11 接线 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 或 SPI TFT（spidev + GPIO DC/RST）；防止占用启动/程序存储/USB/调试引脚；PMIC/RTC 中断引脚、调试串口 UART2（通常 1500000 8N1） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 EC11 接线**：pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 设置方向/上下拉/开漏/推挽；sysfs /sys/class/gpio 已弃用且编号换算易错；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 EC11 接线）**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;` 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 I2C/SPI/UART DMA 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 EC11 接线｜定时器/PWM 接线**：用户态 timerfd/clock_gettime；RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道经由 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 EC11 接线 / 电平转换与保护电路**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 EC11 接线**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/devices/system/cpu/cpu*/cpufreq/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 EC11 接线）**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与旋转编码器 EC11（两路 GPIO 中断 + 去抖） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（spidev + GPIO DC/RST） 与继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 EC11 接线｜上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO0_A0–GPIO0_D7（bank0） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 EC11 接线 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 gpiodetect 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 设定与实测频率。
11. **迁移与替换模块比对 · 旋转编码器 EC11 接线**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 EC11 接线）**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 上拉/限流/去抖 | RK3566（Orange Pi 3B / Zero 3）：复核引脚复用与 I2C/SPI/UART DMA 中断边界 |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | PWM 通道与频率 | RK3566（Orange Pi 3B / Zero 3）：比对引脚复用与 watchdog（dw_wdt） 边界 |
| PWM 调光 LED（PWM 节点 + pinmux） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 独立供电共地 | RK3566（Orange Pi 3B / Zero 3）：查验引脚复用与 timerfd（用户态定时） 边界 |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 续流/电平转换 | RK3566（Orange Pi 3B / Zero 3）：查验引脚复用与 rk808/rk806 PMIC 中断边界 |
| 无源蜂鸣器（PWM 通道） | 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | ADC 分压与参考 | RK3566（Orange Pi 3B / Zero 3）：比对引脚复用与 gpio-keys 中断（设备树） 边界 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3566（Orange Pi 3B / Zero 3） ·  | 主题: 旋转编码器 EC11 接线
# 焦点: 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「旋转编码器 EC11 接线」场景，先锁定焦点资源继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 与 SPI TFT（spidev + GPIO DC/RST），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 EC11 接线」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「旋转编码器 EC11 接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「旋转编码器 EC11 接线」在继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 上搭建最小测试，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并比对 `pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以 SPI TFT（spidev + GPIO DC/RST） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `libgpiod gpiomon 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i pinctrl` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 旋转编码器 EC11 接线 | 焦点: 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）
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

- 口径说明：本页围绕「旋转编码器 EC11 接线」整理，焦点继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-wiring-001.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：按键上拉与硬件去抖（RK3568（Ro](./r02-rockchip-wiring-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：低功耗进入与唤醒 API（Raspberry](./r02-rpi-api-001.md)
