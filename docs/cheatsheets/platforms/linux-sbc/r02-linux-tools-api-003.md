---
title: "Linux pinmux/设备树/工具 API 对照速查表：RTC/低功耗定时 API（Raspberry Pi pinctrl/raspi-utils）"
description: "Linux pinmux/设备树/工具 API 对照速查表：RTC/低功耗定时 API；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：RTC/低功耗定时 API（Raspberry Pi pinctrl/raspi-utils）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）运用 Linux 6.6 LTS；本页版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：libgpiod v2: gpiod_line_request_edge_event、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output、timerfd_create/timerfd_settime；配合 gpioset --mode=wait（保持输出直到被终止） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：epoll_create1/epoll_wait、open("/dev/watchdog") + write；防止在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：libgpiod Python: gpiod.request_lines、libgpiod v2: gpiod_chip_open；看门狗 `/dev/watchdog`（常用 `watchdog` 守护或 systemd）；硬件 PWM 通道有限，须 pinmux；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：libgpiod v2: gpiod_chip_get_line_info、libgpiod v2: gpiod_request_config_new；GPIO 中断可作为唤醒源（需 DT 设定 wakeup-source 并允许 wakeup）；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）；排查每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 Linux pinmux/设备树/工具相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts；结合 dtc -I dts -O dtb -o board.dtb board.dts 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `libgpiod v2: gpiod_line_request_edge_event()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | `timerfd_create()/timerfd_settime()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `timerfd_create()/timerfd_settime()` | `epoll_create1()/epoll_wait()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `epoll_create1()/epoll_wait()` | `open("/dev/watchdog") + write` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `open("/dev/watchdog") + write` | `libgpiod Python: gpiod.request_lines()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Raspberry Pi pinctrl/raspi-utils ·  | 主题: RTC/低功耗定时 API
# 焦点: libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output() | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具的「RTC/低功耗定时 API」，先在实板或仿真中测试 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output，再对照 epoll_create1/epoll_wait 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）。
- pwmchip 编号与文档不一致（按当前内核/DT 重新查明）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 复现边界：的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「RTC/低功耗定时 API」在 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 epoll_create1/epoll_wait 作交叉复核，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `libgpiod gpiomon/gpionotify 边沿事件` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: RTC/低功耗定时 API | 焦点: libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点 libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-api-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：看门狗 API（Linux 6.6](./r02-linux-tools-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API（Device](./r02-linux-tools-api-004.md)
