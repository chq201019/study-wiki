---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：延时/系统时基 API（NVIDIA Jetson Nano/Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：延时/系统时基 API；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：延时/系统时基 API（NVIDIA Jetson Nano/Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **延时/系统时基 API / API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；本篇版本手册。本表聚焦「延时/系统时基 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · 延时/系统时基 API**：libgpiod v2: gpiod_line_set_value、libgpiod v2: gpiod_line_event_wait、Jetson.GPIO: GPIO.setmode(GPIO.BOARD)；配合 Lichee RV：D1 pinctrl-sunxi（不同） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（延时/系统时基 API）**：Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect、BeagleBone config-pin；Jetson 上可用 Jetson.GPIO add_event_detect 或 libgpiod；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **延时/系统时基 API｜定时器与 PWM API**：sysfs pwm export/period/duty_cycle/enable、timerfd_create/timerfd_settime；Jetson：Tegra 定时器 + PWM 控制器；Orange Pi/NanoPi：SoC PWM 通道（sunxi/rockchip）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **延时/系统时基 API / 低功耗与唤醒 API**：open("/dev/watchdog") + write、DT gpio-keys wakeup-source；Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 延时/系统时基 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（延时/系统时基 API）**：pwm duty_cycle 写 EINVAL（order/period 未设或超范围）；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **延时/系统时基 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **延时/系统时基 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法 · 延时/系统时基 API**：gpioset -c gpiochip0 17=1；结合 gpiomon -c gpiochip0 17 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（延时/系统时基 API）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **延时/系统时基 API｜来源与核验**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 延时/系统时基 API 功能 1 | `libgpiod v2: gpiod_line_set_value()` | `libgpiod v2: gpiod_line_event_wait()` | 本表 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 2 | `libgpiod v2: gpiod_line_event_wait()` | `Jetson.GPIO: GPIO.setmode(GPIO.BOARD)` | 本篇 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 3 | `Jetson.GPIO: GPIO.setmode(GPIO.BOARD)` | `Jetson.GPIO: GPIO.setup()/GPIO.output()/GPIO.add_event_detect()` | 本篇 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 4 | `Jetson.GPIO: GPIO.setup()/GPIO.output()/GPIO.add_event_detect()` | `BeagleBone config-pin` | 本表 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 5 | `BeagleBone config-pin` | `sysfs pwm export/period/duty_cycle/enable` | 本篇 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NVIDIA Jetson Nano/Orin Nano ·  | 主题: 延时/系统时基 API
# 焦点: Jetson.GPIO: GPIO.setup()/GPIO.output()/GPIO.add_event_detect() | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「延时/系统时基 API」，先在实板或仿真中测试 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect，再对照 sysfs pwm export/period/duty_cycle/enable 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。
- 3.3V GPIO 接入 5V 信号损坏 SoC。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「延时/系统时基 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「延时/系统时基 API」在 Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以 sysfs pwm export/period/duty_cycle/enable 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `gpio-keys（DT）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 延时/系统时基 API | 焦点: Jetson.GPIO: GPIO.setup()/GPIO.output()/GPIO.add_event_detect()
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 NVIDIA Jetson Nano/Orin Nano，主题「延时/系统时基 API」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-api-008.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r02-other-sbc-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r02-other-sbc-api-008.md)
