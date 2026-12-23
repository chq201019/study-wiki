---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：pinctrl 设备树 pinmux 配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：pinctrl 设备树 pinmux 配置；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# Linux pinmux/设备树/工具外设/寄存器速查表：pinctrl 设备树 pinmux 配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · pinctrl 设备树 pinmux 设定**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））采用 Linux 6.6 LTS；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「pinctrl 设备树 pinmux 设定」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（pinctrl 设备树 pinmux 设置）**：gpioinfo 显示 line offset/name/direction/consumer、gpioset --mode=wait（保持输出直到被终止）、gpiomon 边沿事件（rising/falling/both） 覆盖方向/复用/上下拉/数据；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；`gpioget -c gpiochip0 17` 读电平。重点排查 gpiomon 边沿事件（rising/falling/both） 的复位值与访问宽度。
3. **pinctrl 设备树 pinmux 设置｜中断控制器与标志清除**：内核驱动/设备树运用 `interrupt-parent` 与 `interrupts` 属性（gpio-keys 可带 `wakeup-source`）；高发向量/中断源 libgpiod gpiomon/gpionotify 边沿事件、DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **pinctrl 设备树 pinmux 设定 / 定时器/PWM 寄存器**：POSIX timer / nanosleep（注意精度与信号）；PWM 资源：设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）；关键寄存器 timerfd_create/timerfd_settime、/sys/class/pwm/pwmchip0/unexport；定时控制与 GPIO 事件可用同一个 epoll 循环，以免多线程竞争；PWM sysfs 操作顺序：`echo N > export` → 写 `period`（ns）→ 写 `duty_cycle`（≤ period）→ `enable=1`
5. **低功耗控制寄存器 · pinctrl 设备树 pinmux 设定**：Linux 低功耗：用户态关闭不必要服务/外设，`/sys/power/state` 查看支持状态（freeze/mem/disk），`rtcwake` 定时唤醒（若 RTC 支持），CPU idle/cpufreq 调频；相关寄存器 /sys/power/mem_sleep、/sys/class/rtc/rtc0/wakealarm；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（pinctrl 设备树 pinmux 设定）**：记录与复现时保留 gpiomon 边沿事件（rising/falling/both） 的外设时钟/复位是否已使能；ls /dev/gpiochip* 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **pinctrl 设备树 pinmux 设置｜寄存器设置顺序（焦点 gpiomon 边沿事件（rising/falling/both））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 gpiomon 边沿事件（rising/falling/both） 与 pinctrl（Raspberry Pi 5/raspi-utils） 核实写入生效。
8. **pinctrl 设备树 pinmux 设置 / 中断优先级与并发**：epoll_wait 监听 GPIO fd 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · pinctrl 设备树 pinmux 设定**：禁止把其他系列寄存器/位域套用到 Linux pinmux/设备树/工具；gpioinfo: Permission denied（无 gpio 组/udev 权限） 是「pinctrl 设备树 pinmux 设定」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（pinctrl 设备树 pinmux 设置）**：运用 ls /sys/class/pwm/、echo 0 > /sys/class/pwm/pwmchip0/export 或调试器读回 gpiomon 边沿事件（rising/falling/both） 与外设状态寄存器；结合 /sys/kernel/debug/pinctrl 的实测波形/电平判断是设置故障还是电气故障。
11. **pinctrl 设备树 pinmux 设定｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 gpioinfo 显示 line offset/name/direction/consumer 等目标寄存器逐项复验。
12. **pinctrl 设备树 pinmux 设置 / 来源与边界说明**：核验日期 2026-12-16；基于 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| gpioinfo 显示 line offset/name/direction/consumer | GPIO 模式/数据（pinctrl 设备树 pinmux 设定） | gpiomon 边沿事件（rising/falling/both） | 写前核实时钟已使能；libgpiod gpiomon/gpionotify 边沿事件标志需按手册清除 |
| gpioset --mode=wait（保持输出直到被终止） | 中断/复用设定（pinctrl 设备树 pinmux 设定） | gpiomon 边沿事件（rising/falling/both） | 写前校验时钟已使能；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） 标志需按手册清除 |
| gpiomon 边沿事件（rising/falling/both） | 定时器/PWM（pinctrl 设备树 pinmux 设定） | gpiomon 边沿事件（rising/falling/both） | 写前核实时钟已使能；epoll_wait 监听 GPIO fd 标志需按手册清除 |
| timerfd_create/timerfd_settime | 低功耗/唤醒（pinctrl 设备树 pinmux 设定） | gpiomon 边沿事件（rising/falling/both） | 写前查明时钟已使能；PWM/定时器中断（驱动） 标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 外设时钟/状态（pinctrl 设备树 pinmux 设置） | gpiomon 边沿事件（rising/falling/both） | 写前校验时钟已使能；watchdog 中断/复位标志需按手册清除 |
| /sys/power/mem_sleep | 看门狗/复位（pinctrl 设备树 pinmux 设定） | gpiomon 边沿事件（rising/falling/both） | 写前校验时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: pinctrl 设备树 pinmux 配置
# 焦点: gpiomon 边沿事件（rising/falling/both） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「pinctrl 设备树 pinmux 设置」查验清单查验 gpiomon 边沿事件（rising/falling/both） 与 pinctrl（Raspberry Pi 5/raspi-utils），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- 设置边界：gpiomon 边沿事件（rising/falling/both） 与 pinctrl（Raspberry Pi 5/raspi-utils） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「pinctrl 设备树 pinmux 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「pinctrl 设备树 pinmux 设定」在 gpiomon 边沿事件（rising/falling/both） 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `gpioinfo 显示 line offset/name/direction/consumer` 的读回值。
- 任务 B：以 pinctrl（Raspberry Pi 5/raspi-utils） 作交叉排查，对照 `timerfd_create()/timerfd_settime()` 与 `I2C/SPI/UART 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: pinctrl 设备树 pinmux 配置 | 焦点: gpiomon 边沿事件（rising/falling/both）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本页围绕「pinctrl 设备树 pinmux 设定」整理，焦点 gpiomon 边沿事件（rising/falling/both）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-periph-007.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：外设时钟使能与复位（Linux pw](./r02-linux-tools-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：gpiod 边沿计数与正交解码（Li](./r02-linux-tools-periph-007.md)
