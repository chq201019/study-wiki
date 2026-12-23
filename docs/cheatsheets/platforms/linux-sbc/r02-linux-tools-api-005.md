---
title: "Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API（Linux pwm/pinctrl/watchdog 子系统）"
description: "Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API（Linux pwm/pinctrl/watchdog 子系统）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（GPIO 复用/引脚设定 API）**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）使用 Linux 6.6 LTS；本篇版本手册。本表聚焦「GPIO 复用/引脚设定 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 复用/引脚设定 API｜GPIO 设定与读写 API**：timerfd_create/timerfd_settime、epoll_create1/epoll_wait、open("/dev/watchdog") + write；配合 DT：gpio-line-names / gpio-keys / gpio-leds 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **GPIO 复用/引脚设置 API / 中断注册与回调 API**：libgpiod Python: gpiod.request_lines、libgpiod v2: gpiod_chip_open；Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设置）；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · GPIO 复用/引脚设定 API**：libgpiod v2: gpiod_chip_get_line_info、libgpiod v2: gpiod_request_config_new；Linux 用户态定时：timerfd_create(CLOCK_MONOTONIC)/timerfd_settime + epoll，适合与 GPIO 事件同一事件循环；设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（GPIO 复用/引脚设置 API）**：libgpiod v2: gpiod_line_settings_new、libgpiod v2: gpiod_line_request；Linux 低功耗：用户态关闭不必要服务/外设，`/sys/power/state` 查看支持状态（freeze/mem/disk），`rtcwake` 定时唤醒（若 RTC 支持），CPU idle/cpufreq 调频；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **GPIO 复用/引脚设置 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **GPIO 复用/引脚设置 API / 返回值与错误处理**：gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）；复核每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · GPIO 复用/引脚设定 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（GPIO 复用/引脚设置 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 Linux pinmux/设备树/工具相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **GPIO 复用/引脚设置 API｜调试与测试 API 用法**：gpiomon -c gpiochip0 17；结合 gpionotify -c gpiochip0 17 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **GPIO 复用/引脚设置 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · GPIO 复用/引脚设置 API**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| GPIO 复用/引脚设定 API 功能 1 | `timerfd_create()/timerfd_settime()` | `epoll_create1()/epoll_wait()` | 本篇 SDK：Linux 6.6 LTS；焦点 epoll_create1/epoll_wait；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 2 | `epoll_create1()/epoll_wait()` | `open("/dev/watchdog") + write` | 本表 SDK：Linux 6.6 LTS；焦点 epoll_create1/epoll_wait；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 3 | `open("/dev/watchdog") + write` | `libgpiod Python: gpiod.request_lines()` | 本表 SDK：Linux 6.6 LTS；焦点 epoll_create1/epoll_wait；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 4 | `libgpiod Python: gpiod.request_lines()` | `libgpiod v2: gpiod_chip_open()` | 本篇 SDK：Linux 6.6 LTS；焦点 epoll_create1/epoll_wait；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 5 | `libgpiod v2: gpiod_chip_open()` | `libgpiod v2: gpiod_chip_get_line_info()` | 本表 SDK：Linux 6.6 LTS；焦点 epoll_create1/epoll_wait；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Linux pwm/pinctrl/watchdog 子系统 ·  | 主题: GPIO 复用/引脚配置 API
# 焦点: epoll_create1()/epoll_wait() | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
uname -r
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「GPIO 复用/引脚设置 API」时，把 epoll_create1/epoll_wait 作为入口、libgpiod Python: gpiod.request_lines 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 epoll_create1/epoll_wait 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「GPIO 复用/引脚设置 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「GPIO 复用/引脚设定 API」在 epoll_create1/epoll_wait 上搭建最小测试，记录 `dmesg / grep -i gpio` 的输出，并查验 `DT：gpio-line-names / gpio-keys / gpio-leds` 的读回值。
- 任务 B：以 libgpiod Python: gpiod.request_lines 作交叉排查，对照 `DT：pwm 节点/pwms 属性` 与 `PWM/定时器中断（驱动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「watchdog 默认开启导致系统重启（需喂狗或禁用）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: GPIO 复用/引脚配置 API | 焦点: epoll_create1()/epoll_wait()
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 epoll_create1/epoll_wait 与 libgpiod Python: gpiod.request_lines 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-api-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API（Device](./r02-linux-tools-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：epoll 事件循环与调度优先级（l](./r02-linux-tools-api-006.md)
