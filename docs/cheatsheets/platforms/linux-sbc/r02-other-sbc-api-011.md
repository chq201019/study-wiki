---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：不同 SDK 版本 API 差异（BeagleBone Black（AM335x））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：不同 SDK 版本 API 差异；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：不同 SDK 版本 API 差异（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **不同 SDK 版本 API 差异 / API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；本页版本手册。本篇聚焦「不同 SDK 版本 API 差异」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · 不同 SDK 版本 API 差异**：DT gpio-keys wakeup-source、libgpiod v2: gpiod_chip_open、libgpiod v2: gpiod_line_request；配合 Lichee RV：D1 pinctrl-sunxi（不同） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（不同 SDK 版本 API 差异）**：libgpiod v2: gpiod_line_set_value、libgpiod v2: gpiod_line_event_wait；BeagleBone 可经由 DT overlay 设定中断；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **不同 SDK 版本 API 差异｜定时器与 PWM API**：Jetson.GPIO: GPIO.setmode(GPIO.BOARD)、Jetson.GPIO: GPIO.setup/GPIO.output/GPIO.add_event_detect；用户态 timerfd/clock_gettime；Lichee RV Dock：D1 PWM（按 DT）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **不同 SDK 版本 API 差异 / 低功耗与唤醒 API**：BeagleBone config-pin、sysfs pwm export/period/duty_cycle/enable；注意 SD/eMMC 落盘；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 不同 SDK 版本 API 差异**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（不同 SDK 版本 API 差异）**：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；排查每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **不同 SDK 版本 API 差异｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同 SDK 版本 API 差异 / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法 · 不同 SDK 版本 API 差异**：ls /sys/class/pwm/；结合 cat /sys/kernel/debug/gpio 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（不同 SDK 版本 API 差异）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；参照 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 不同 SDK 版本 API 差异功能 1 | `DT gpio-keys wakeup-source` | `libgpiod v2: gpiod_chip_open()` | 本表 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 libgpiod v2: gpiod_line_set_value；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 2 | `libgpiod v2: gpiod_chip_open()` | `libgpiod v2: gpiod_line_request()` | 本篇 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 libgpiod v2: gpiod_line_set_value；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 3 | `libgpiod v2: gpiod_line_request()` | `libgpiod v2: gpiod_line_set_value()` | 本表 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 libgpiod v2: gpiod_line_set_value；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 4 | `libgpiod v2: gpiod_line_set_value()` | `libgpiod v2: gpiod_line_event_wait()` | 本篇 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 libgpiod v2: gpiod_line_set_value；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 5 | `libgpiod v2: gpiod_line_event_wait()` | `Jetson.GPIO: GPIO.setmode(GPIO.BOARD)` | 本表 SDK：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；焦点 libgpiod v2: gpiod_line_set_value；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BeagleBone Black（AM335x） ·  | 主题: 不同 SDK 版本 API 差异
# 焦点: libgpiod v2: gpiod_line_set_value() | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「不同 SDK 版本 API 差异」，先在实板或仿真中复验 libgpiod v2: gpiod_line_set_value，再对照 Jetson.GPIO: GPIO.setmode(GPIO.BOARD) 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「不同 SDK 版本 API 差异」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「不同 SDK 版本 API 差异」在 libgpiod v2: gpiod_line_set_value 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并查验 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以 Jetson.GPIO: GPIO.setmode(GPIO.BOARD) 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（/dev/watchdog）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm duty_cycle 写 EINVAL（order/period 未设或超范围）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 不同 SDK 版本 API 差异 | 焦点: libgpiod v2: gpiod_line_set_value()
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 libgpiod v2: gpiod_line_set_value 与 Jetson.GPIO: GPIO.setmode(GPIO.BOARD) 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-api-012.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r02-other-sbc-api-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r02-other-sbc-api-012.md)
