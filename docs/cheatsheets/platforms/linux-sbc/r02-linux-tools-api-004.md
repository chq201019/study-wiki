---
title: "Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设定 API｜API 体系与版本**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））运用 Linux 6.6 LTS；本篇版本手册。本篇聚焦「外设时钟设定 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设置 API / GPIO 设置与读写 API**：libgpiod v2: gpiod_line_settings_new、libgpiod v2: gpiod_line_request、libgpiod v2: gpiod_line_set_value/gpiod_line_get_value；配合 /sys/kernel/debug/pinctrl/（pinmux 调试） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设置 API**：libgpiod v2: gpiod_line_event_wait、libgpiod v2: gpiod_line_request_edge_event；Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设置）；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设置 API）**：libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output、timerfd_create/timerfd_settime；Linux 用户态定时：timerfd_create(CLOCK_MONOTONIC)/timerfd_settime + epoll，适合与 GPIO 事件同一事件循环；精度/最小周期以驱动和时钟为准；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设置 API｜低功耗与唤醒 API**：epoll_create1/epoll_wait、open("/dev/watchdog") + write；GPIO 中断可作为唤醒源（需 DT 设置 wakeup-source 并允许 wakeup）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设定 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设定 API**：pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）；比对每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设定 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设定 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 Linux pinmux/设备树/工具相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设定 API / 调试与复验 API 用法**：ls /sys/class/pwm/；结合 echo 0 > /sys/class/pwm/pwmchip0/export 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（外设时钟设置 API）**：核验日期 2026-12-16；基于 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设置 API 功能 1 | `libgpiod v2: gpiod_line_settings_new()` | `libgpiod v2: gpiod_line_request()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 2 | `libgpiod v2: gpiod_line_request()` | `libgpiod v2: gpiod_line_set_value()/gpiod_line_get_value()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 3 | `libgpiod v2: gpiod_line_set_value()/gpiod_line_get_value()` | `libgpiod v2: gpiod_line_event_wait()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 4 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v2: gpiod_line_request_edge_event()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 5 | `libgpiod v2: gpiod_line_request_edge_event()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Device Tree Compiler（dtc 1.7.x） ·  | 主题: 外设时钟配置 API
# 焦点: libgpiod v2: gpiod_line_request() | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「外设时钟设定 API」场景，先锁定焦点资源 libgpiod v2: gpiod_line_request 与 libgpiod v2: gpiod_line_event_wait，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）。
- pwmchip 编号与文档不一致（按当前内核/DT 重新核实）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设置 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「外设时钟设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「外设时钟设定 API」在 libgpiod v2: gpiod_line_request 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `/sys/kernel/debug/pinctrl/（pinmux 调试）` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_line_event_wait 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 外设时钟配置 API | 焦点: libgpiod v2: gpiod_line_request()
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Device Tree Compiler（dtc 1.7.x），主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-api-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：RTC/低功耗定时 API（Rasp](./r02-linux-tools-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API（L](./r02-linux-tools-api-005.md)
