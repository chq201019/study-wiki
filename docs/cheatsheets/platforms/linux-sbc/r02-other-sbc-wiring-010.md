---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：RTC/时钟模块与唤醒接线（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：RTC/时钟模块与唤醒接线；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：RTC/时钟模块与唤醒接线（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · RTC/时钟模块与唤醒接线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））接「RTC/时钟模块与唤醒接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；本表以按键（40-pin GPIO + 上拉 + 边沿事件） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（RTC/时钟模块与唤醒接线）**：模块 VCC/GND 与开发板共地，信号线接按键（40-pin GPIO + 上拉 + 边沿事件） 或 PWM 调光 LED（板级 PWM 通道）；防止占用启动/程序存储/USB/调试引脚；PWM 排针复用引脚、电源 5V/3.3V/GND 排针可作候选但需复核复用。
3. **RTC/时钟模块与唤醒接线｜GPIO 设置与驱动方式**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库设置方向/上下拉/开漏/推挽；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；切勿硬编码 sysfs 编号。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **RTC/时钟模块与唤醒接线 / 中断与去抖接线**：BeagleBone 可经由 DT overlay 设定中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 BeagleBone config-pin + DT 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · RTC/时钟模块与唤醒接线**：Orange Pi/NanoPi：SoC PWM（sunxi/rockchip）；Lichee RV Dock：D1 PWM（按 DT）；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（RTC/时钟模块与唤醒接线）**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **RTC/时钟模块与唤醒接线｜低功耗与唤醒接线**：注意 SD/eMMC 落盘；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **RTC/时钟模块与唤醒接线 / 多模块引脚冲突规划**：SPI TFT（spidev + GPIO DC/RST） 与超声波 HC-SR04（GPIO + 分压） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（板级 PWM 通道） 与按键（40-pin GPIO + 上拉 + 边沿事件） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · RTC/时钟模块与唤醒接线**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；USB/以太网/HDMI 外设接口等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（RTC/时钟模块与唤醒接线）**：先断开负载测 VCC/GND/信号电平，再接模块用 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 BeagleBone：EHRPWM + config-pin/DT overlay 设定与实测频率。
11. **RTC/时钟模块与唤醒接线｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **RTC/时钟模块与唤醒接线 / 来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO DC/RST） | 按键（40-pin GPIO + 上拉 + 边沿事件） | 上拉/限流/去抖 | Lichee RV Dock / MangoPi MQ-Pro（D1）：比对引脚复用与 BeagleBone config-pin + DT 中断边界 |
| 超声波 HC-SR04（GPIO + 分压） | 按键（40-pin GPIO + 上拉 + 边沿事件） | PWM 通道与频率 | Lichee RV Dock / MangoPi MQ-Pro（D1）：复核引脚复用与 PWM 中断边界 |
| BeagleBone ADC 光敏（1.8V ADC 域，分压） | 按键（40-pin GPIO + 上拉 + 边沿事件） | 独立供电共地 | Lichee RV Dock / MangoPi MQ-Pro（D1）：复核引脚复用与 I2C/SPI/UART 中断边界 |
| Jetson 风扇 PWM 温控 | 按键（40-pin GPIO + 上拉 + 边沿事件） | 续流/电平转换 | Lichee RV Dock / MangoPi MQ-Pro（D1）：比对引脚复用与 watchdog（/dev/watchdog） 边界 |
| 1-Wire 温度（DT w1-gpio + 4.7k 上拉） | 按键（40-pin GPIO + 上拉 + 边沿事件） | ADC 分压与参考 | Lichee RV Dock / MangoPi MQ-Pro（D1）：复核引脚复用与 timerfd（用户态定时） 边界 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Lichee RV Dock / MangoPi MQ-Pro（D1） ·  | 主题: RTC/时钟模块与唤醒接线
# 焦点: 按键（40-pin GPIO + 上拉 + 边沿事件） | 工具版本: libgpiod 2.x / Linux 6.6+
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本页后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「RTC/时钟模块与唤醒接线」复核清单查验按键（40-pin GPIO + 上拉 + 边沿事件） 与 PWM 调光 LED（板级 PWM 通道），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）。
- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- 设定边界：按键（40-pin GPIO + 上拉 + 边沿事件） 与 PWM 调光 LED（板级 PWM 通道） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「RTC/时钟模块与唤醒接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「RTC/时钟模块与唤醒接线」在按键（40-pin GPIO + 上拉 + 边沿事件） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 PWM 调光 LED（板级 PWM 通道） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `gpio-keys（DT）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: RTC/时钟模块与唤醒接线 | 焦点: 按键（40-pin GPIO + 上拉 + 边沿事件）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「RTC/时钟模块与唤醒接线」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-wiring-011.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r02-other-sbc-wiring-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r02-other-sbc-wiring-011.md)
