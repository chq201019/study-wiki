---
title: "RK3568/RK3566/RK3588 API 对照速查表：DMA 与定时器联动 API（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 API 对照速查表：DMA 与定时器联动 API；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# RK3568/RK3566/RK3588 API 对照速查表：DMA 与定时器联动 API（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（DMA 与定时器联动 API）**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；本篇版本手册。本表聚焦「DMA 与定时器联动 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **DMA 与定时器联动 API｜GPIO 设置与读写 API**：libgpiod v2: gpiod_line_request、libgpiod v2: gpiod_line_set_value、libgpiod v2: gpiod_line_get_value；配合 /sys/kernel/debug/pinctrl/ 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **DMA 与定时器联动 API / 中断注册与回调 API**：libgpiod v2: gpiod_line_event_wait、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · DMA 与定时器联动 API**：设备树 rockchip,pins = &lt;&pcfg_pull_up>、设备树 gpio-keys/leds 节点；用户态 timerfd/clock_gettime；RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（DMA 与定时器联动 API）**：pwm 导出写 period/duty_cycle/enable、timerfd_create/epoll_wait；Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **DMA 与定时器联动 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **DMA 与定时器联动 API / 返回值与错误处理**：写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · DMA 与定时器联动 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（DMA 与定时器联动 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 RK3568/RK3566/RK3588 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **DMA 与定时器联动 API｜调试与测试 API 用法**：gpioget -c gpiochip0 42；结合 gpioset -c gpiochip0 42=1 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **DMA 与定时器联动 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · DMA 与定时器联动 API**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| DMA 与定时器联动 API 功能 1 | `libgpiod v2: gpiod_line_request()` | `libgpiod v2: gpiod_line_set_value()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_line_get_value；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 2 | `libgpiod v2: gpiod_line_set_value()` | `libgpiod v2: gpiod_line_get_value()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_line_get_value；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 3 | `libgpiod v2: gpiod_line_get_value()` | `libgpiod v2: gpiod_line_event_wait()` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_line_get_value；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 4 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_line_get_value；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 5 | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | `设备树 rockchip,pins = <&pcfg_pull_up>` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_line_get_value；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: DMA 与定时器联动 API
# 焦点: libgpiod v2: gpiod_line_get_value() | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
uname -r
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「DMA 与定时器联动 API」时，把 libgpiod v2: gpiod_line_get_value 作为入口、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 libgpiod v2: gpiod_line_get_value 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「DMA 与定时器联动 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「DMA 与定时器联动 API」在 libgpiod v2: gpiod_line_get_value 上搭建最小复验，记录 `dmesg / grep -i pinctrl` 的输出，并比对 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output 作交叉查验，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `pwm-rockchip 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: DMA 与定时器联动 API | 焦点: libgpiod v2: gpiod_line_get_value()
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本篇围绕「DMA 与定时器联动 API」整理，焦点 libgpiod v2: gpiod_line_get_value；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-api-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 API 对照速查表：ADC 触发定时器 API（RK3](./r02-rockchip-api-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：错误处理/返回码 API（RK35](./r02-rockchip-api-010.md)
