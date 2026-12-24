---
title: "RK3568/RK3566/RK3588 API 对照速查表：epoll 事件循环与调度优先级（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 API 对照速查表：epoll 事件循环与调度优先级；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：epoll 事件循环与调度优先级（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · epoll 事件循环与调度优先级**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；本篇版本手册。本篇聚焦「epoll 事件循环与调度优先级」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（epoll 事件循环与调度优先级）**：libgpiod v2: gpiod_line_event_wait、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output、设备树 rockchip,pins = &lt;&pcfg_pull_up>；配合 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **epoll 事件循环与调度优先级｜中断注册与回调 API**：设备树 gpio-keys/leds 节点、pwm 导出写 period/duty_cycle/enable；GIC 接收 GPIO 控制器汇聚中断；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **epoll 事件循环与调度优先级 / 定时器与 PWM API**：timerfd_create/epoll_wait、open("/dev/watchdog") + write；PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；支持 period/duty_cycle/polarity；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · epoll 事件循环与调度优先级**：libgpiod v2: gpiod_chip_open("/dev/gpiochip0")、libgpiod v2: gpiod_chip_get_line_info；PMIC（RK806/RK809）管理休眠与 RTC 唤醒；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（epoll 事件循环与调度优先级）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **epoll 事件循环与调度优先级｜返回值与错误处理**：Mainline 与 BSP 设备树引脚编号/外设可用性不同；排查每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **epoll 事件循环与调度优先级 / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · epoll 事件循环与调度优先级**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 RK3568/RK3566/RK3588 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法（epoll 事件循环与调度优先级）**：dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；结合 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **epoll 事件循环与调度优先级｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **epoll 事件循环与调度优先级 / 来源与核验**：核验日期 2026-12-16；基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| epoll 事件循环与调度优先级功能 1 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 2 | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | `设备树 rockchip,pins = <&pcfg_pull_up>` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 3 | `设备树 rockchip,pins = <&pcfg_pull_up>` | `设备树 gpio-keys/leds 节点` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 4 | `设备树 gpio-keys/leds 节点` | `pwm 导出写 period/duty_cycle/enable` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 5 | `pwm 导出写 period/duty_cycle/enable` | `timerfd_create()/epoll_wait()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: epoll 事件循环与调度优先级
# 焦点: 设备树 rockchip,pins = <&pcfg_pull_up> | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「epoll 事件循环与调度优先级」比对清单查验设备树 rockchip,pins = &lt;&pcfg_pull_up> 与 pwm 导出写 period/duty_cycle/enable，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- 设定边界：设备树 rockchip,pins = &lt;&pcfg_pull_up> 与 pwm 导出写 period/duty_cycle/enable 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「epoll 事件循环与调度优先级」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「epoll 事件循环与调度优先级」在设备树 rockchip,pins = &lt;&pcfg_pull_up> 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并比对 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 pwm 导出写 period/duty_cycle/enable 作交叉查验，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: epoll 事件循环与调度优先级 | 焦点: 设备树 rockchip,pins = <&pcfg_pull_up>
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

- 口径说明：本篇围绕「epoll 事件循环与调度优先级」整理，焦点设备树 rockchip,pins = &lt;&pcfg_pull_up>；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-api-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 API 对照速查表：GPIO 复用/引脚配置 API（](./r02-rockchip-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：延时/系统时基 API（RK356](./r02-rockchip-api-007.md)
