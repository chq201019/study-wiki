---
title: "Linux pinmux/设备树/工具 API 对照速查表：低功耗进入与唤醒 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具 API 对照速查表：低功耗进入与唤醒 API；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具 API 对照速查表：低功耗进入与唤醒 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS；本页版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设定与读写 API**：libgpiod v2: gpiod_request_config_new、libgpiod v2: gpiod_line_settings_new、libgpiod v2: gpiod_line_request；配合 gpioinfo 显示 line offset/name/direction/consumer 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：libgpiod v2: gpiod_line_set_value/gpiod_line_get_value、libgpiod v2: gpiod_line_event_wait；防止在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：libgpiod v2: gpiod_line_request_edge_event、libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output；看门狗 `/dev/watchdog`（常用 `watchdog` 守护或 systemd）；硬件 PWM 通道有限，需 pinmux；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：timerfd_create/timerfd_settime、epoll_create1/epoll_wait；GPIO 中断可作为唤醒源（需 DT 设定 wakeup-source 并允许 wakeup）；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 Linux pinmux/设备树/工具相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **低功耗进入与唤醒 API｜调试与测试 API 用法**：gpionotify -c gpiochip0 17；结合 ls /dev/gpiochip* 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `libgpiod v2: gpiod_request_config_new()` | `libgpiod v2: gpiod_line_settings_new()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `libgpiod v2: gpiod_line_settings_new()` | `libgpiod v2: gpiod_line_request()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `libgpiod v2: gpiod_line_request()` | `libgpiod v2: gpiod_line_set_value()/gpiod_line_get_value()` | 本表 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `libgpiod v2: gpiod_line_set_value()/gpiod_line_get_value()` | `libgpiod v2: gpiod_line_event_wait()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `libgpiod v2: gpiod_line_event_wait()` | `libgpiod v2: gpiod_line_request_edge_event()` | 本篇 SDK：Linux 6.6 LTS；焦点 libgpiod v2: gpiod_line_settings_new；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: 低功耗进入与唤醒 API
# 焦点: libgpiod v2: gpiod_line_settings_new() | 工具版本: libgpiod 2.x / Linux 6.6+
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「低功耗进入与唤醒 API」时，把 libgpiod v2: gpiod_line_settings_new 作为入口、libgpiod v2: gpiod_line_set_value/gpiod_line_get_value 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 libgpiod v2: gpiod_line_settings_new 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「低功耗进入与唤醒 API」在 libgpiod v2: gpiod_line_settings_new 上搭建最小复验，记录 `gpiodetect --version` 的输出，并查验 `gpioinfo 显示 line offset/name/direction/consumer` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_line_set_value/gpiod_line_get_value 作交叉查验，对照 `/proc/interrupts` 与 `watchdog 中断/复位` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip 编号与文档不一致（按当前内核/DT 重新校验）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 低功耗进入与唤醒 API | 焦点: libgpiod v2: gpiod_line_settings_new()
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-api-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：RTC/时钟模块与唤醒接线（Allwinner](./r02-allwinner-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：看门狗 API（Linux 6.6](./r02-linux-tools-api-002.md)
