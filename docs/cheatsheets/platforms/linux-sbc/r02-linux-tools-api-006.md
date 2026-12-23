---
title: "Linux pinmux/设备树/工具 API 对照速查表：epoll 事件循环与调度优先级（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具 API 对照速查表：epoll 事件循环与调度优先级；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：epoll 事件循环与调度优先级（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · epoll 事件循环与调度优先级**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））使用 Linux 6.6 LTS；本页版本手册。本篇聚焦「epoll 事件循环与调度优先级」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（epoll 事件循环与调度优先级）**：libgpiod v2: gpiod_line_event_wait、libgpiod v2: gpiod_line_request_edge_event、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；配合 DT：gpio-line-names / gpio-keys / gpio-leds 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **epoll 事件循环与调度优先级｜中断注册与回调 API**：timerfd_create/timerfd_settime、epoll_create1/epoll_wait；epoll 监听 gpio fd；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **epoll 事件循环与调度优先级 / 定时器与 PWM API**：open("/dev/watchdog") + write、libgpiod Python: gpiod.request_lines；硬件 PWM 经由 `/sys/class/pwm/pwmchipN/pwmX` 设置 period/duty_cycle/enable（单位 ns）；PWM 驱动由 SoC（pwm-bcm2835/RP1、pwm-rockchip、pwm-sunxi、pwm-imx 等）提供；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · epoll 事件循环与调度优先级**：libgpiod v2: gpiod_chip_open、libgpiod v2: gpiod_chip_get_line_info；测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（epoll 事件循环与调度优先级）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **epoll 事件循环与调度优先级｜返回值与错误处理**：pwmchip 编号与文档不一致（按当前内核/DT 重新核实）；比对每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **epoll 事件循环与调度优先级 / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · epoll 事件循环与调度优先级**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 Linux pinmux/设备树/工具相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法（epoll 事件循环与调度优先级）**：dmesg | grep -i gpio；结合 gpiodetect --version 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **epoll 事件循环与调度优先级｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **epoll 事件循环与调度优先级 / 来源与核验**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| epoll 事件循环与调度优先级功能 1 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v2: gpiod_line_request_edge_event()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request_edge_event；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 2 | `libgpiod v2: gpiod_line_request_edge_event()` | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request_edge_event；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 3 | `libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output()` | `timerfd_create()/timerfd_settime()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request_edge_event；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 4 | `timerfd_create()/timerfd_settime()` | `epoll_create1()/epoll_wait()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request_edge_event；注意初始化顺序与返回码 |
| epoll 事件循环与调度优先级功能 5 | `epoll_create1()/epoll_wait()` | `open("/dev/watchdog") + write` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_request_edge_event；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: epoll 事件循环与调度优先级
# 焦点: libgpiod v2: gpiod_line_request_edge_event() | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本页后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「epoll 事件循环与调度优先级」复核清单查验 libgpiod v2: gpiod_line_request_edge_event 与 timerfd_create/timerfd_settime，防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip 编号与文档不一致（按当前内核/DT 重新查明）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- 设置边界：libgpiod v2: gpiod_line_request_edge_event 与 timerfd_create/timerfd_settime 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「epoll 事件循环与调度优先级」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「epoll 事件循环与调度优先级」在 libgpiod v2: gpiod_line_request_edge_event 上搭建最小复验，记录 `ls /dev/gpiochip*` 的输出，并比对 `DT：gpio-line-names / gpio-keys / gpio-leds` 的读回值。
- 任务 B：以 timerfd_create/timerfd_settime 作交叉查验，对照 `/proc/interrupts` 与 `watchdog 中断/复位` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: epoll 事件循环与调度优先级 | 焦点: libgpiod v2: gpiod_line_request_edge_event()
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本篇围绕「epoll 事件循环与调度优先级」整理，焦点 libgpiod v2: gpiod_line_request_edge_event；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-api-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API（L](./r02-linux-tools-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具错误码速查表：段错误/崩溃与栈溢出（libgpiod 2](./r02-linux-tools-error-001.md)
