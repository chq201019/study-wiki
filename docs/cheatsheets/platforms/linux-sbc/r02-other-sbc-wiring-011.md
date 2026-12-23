---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：按键上拉与硬件去抖（BeagleBone Black（AM335x））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：按键上拉与硬件去抖；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：按键上拉与硬件去抖（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **按键上拉与硬件去抖 / 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））接「按键上拉与硬件去抖」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；本表以 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 按键上拉与硬件去抖**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 或超声波 HC-SR04（GPIO + 分压）；以免占用启动/程序存储/USB/调试引脚；USB/以太网/HDMI 外设接口、BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 可作候选但需比对复用。
3. **GPIO 设定与驱动方式（按键上拉与硬件去抖）**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库设定方向/上下拉/开漏/推挽；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；所有板 3.3V 逻辑，不耐 5V。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **按键上拉与硬件去抖｜中断与去抖接线**：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 I2C/SPI/UART 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **按键上拉与硬件去抖 / 定时器/PWM 接线**：Linux 时钟：ARM arch_timer；Jetson：40-pin 上 PWM 通道（需 jetson-io.py 设置，Jetson.GPIO 或 sysfs）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 按键上拉与硬件去抖**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（按键上拉与硬件去抖）**：注意 SD/eMMC 落盘；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **按键上拉与硬件去抖｜多模块引脚冲突规划**：旋转编码器 EC11（两路 GPIO 回调/中断） 与 PWM 调光 LED（板级 PWM 通道） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（GPIO + 分压） 与 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **按键上拉与硬件去抖 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 按键上拉与硬件去抖**：先断开负载测 VCC/GND/信号电平，再接模块用 gpioinfo 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 BeagleBone：EHRPWM + config-pin/DT overlay 设置与实测频率。
11. **迁移与替换模块查验（按键上拉与硬件去抖）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **按键上拉与硬件去抖｜来源与核验边界**：核验日期 2026-12-16；参照 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（两路 GPIO 回调/中断） | I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 上拉/限流/去抖 | BeagleBone Black（AM335x）：比对引脚复用与 I2C/SPI/UART 中断边界 |
| PWM 调光 LED（板级 PWM 通道） | I2C OLED（i2c-dev，先用 i2cdetect 找总线） | PWM 通道与频率 | BeagleBone Black（AM335x）：比对引脚复用与 watchdog（/dev/watchdog） 边界 |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 独立供电共地 | BeagleBone Black（AM335x）：复核引脚复用与 timerfd（用户态定时） 边界 |
| 无源蜂鸣器（PWM/GPIO 方波） | I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 续流/电平转换 | BeagleBone Black（AM335x）：复核引脚复用与 gpio-keys（DT） 边界 |
| 继电器模块（GPIO + 三极管/光耦） | I2C OLED（i2c-dev，先用 i2cdetect 找总线） | ADC 分压与参考 | BeagleBone Black（AM335x）：查验引脚复用与 libgpiod gpiomon 边沿事件边界 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BeagleBone Black（AM335x） ·  | 主题: 按键上拉与硬件去抖
# 焦点: I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
dmesg | tail -n 20
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「按键上拉与硬件去抖」，先在实板或仿真中测试 I2C OLED（i2c-dev，先用 i2cdetect 找总线），再对照超声波 HC-SR04（GPIO + 分压） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「按键上拉与硬件去抖」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「按键上拉与硬件去抖」在 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 上搭建最小复验，记录 `cat /sys/kernel/debug/gpio` 的输出，并查验 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以超声波 HC-SR04（GPIO + 分压） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `Jetson.GPIO add_event_detect()` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 按键上拉与硬件去抖 | 焦点: I2C OLED（i2c-dev，先用 i2cdetect 找总线）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 与超声波 HC-SR04（GPIO + 分压） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-wiring-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r02-other-sbc-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：低功耗进入与唤醒 API（RK35](./r02-rockchip-api-001.md)
