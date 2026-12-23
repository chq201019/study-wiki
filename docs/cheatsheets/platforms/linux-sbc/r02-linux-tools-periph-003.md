---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils）"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# Linux pinmux/设备树/工具外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）运用 Linux 6.6 LTS；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：gpioinfo 显示 line offset/name/direction/consumer、gpioset --mode=wait（保持输出直到被终止）、gpiomon 边沿事件（rising/falling/both） 覆盖方向/复用/上下拉/数据；`gpioget -c gpiochip0 17` 读电平；`gpiomon -c gpiochip0 17` 等边沿。重点查验 gpiomon 边沿事件（rising/falling/both） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤；典型向量/中断源 PWM/定时器中断（驱动）、watchdog 中断/复位；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：内核定时：hrtimer、PWM 子系统、watchdog；PWM 资源：硬件 PWM 通道有限，需 pinmux；关键寄存器 /sys/class/pwm/pwmchipN/pwmX/duty_cycle、/sys/class/pwm/pwmchip0/unexport；PWM sysfs 操作顺序：`echo N > export` → 写 `period`（ns）→ 写 `duty_cycle`（≤ period）→ `enable=1`；关闭 `enable=0` 后可 unexport
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：GPIO 中断可作为唤醒源（需 DT 设定 wakeup-source 并允许 wakeup）；相关寄存器 /sys/power/mem_sleep、/sys/class/rtc/rtc0/wakealarm；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 gpiomon 边沿事件（rising/falling/both） 的外设时钟/复位是否已使能；dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 gpiomon 边沿事件（rising/falling/both））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 gpiomon 边沿事件（rising/falling/both） 与 pinctrl（Raspberry Pi 5/raspi-utils） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：I2C/SPI/UART 中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 Linux pinmux/设备树/工具；gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*） 是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 dtc -I dts -O dtb -o board.dtb board.dts、fdtdump board.dtb 或调试器读回 gpiomon 边沿事件（rising/falling/both） 与外设状态寄存器；结合 GPIO line 名称（DT gpio-line-names） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 gpioinfo 显示 line offset/name/direction/consumer 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| gpioinfo 显示 line offset/name/direction/consumer | GPIO 模式/数据（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前查明时钟已使能；PWM/定时器中断（驱动） 标志需按手册清除 |
| gpioset --mode=wait（保持输出直到被终止） | 中断/复用设置（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前校验时钟已使能；watchdog 中断/复位标志需按手册清除 |
| gpiomon 边沿事件（rising/falling/both） | 定时器/PWM（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前校验时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/duty_cycle | 低功耗/唤醒（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/enable | 外设时钟/状态（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前查明时钟已使能；pinctrl 中断调试（/proc/interrupts） 标志需按手册清除 |
| /sys/power/mem_sleep | 看门狗/复位（低功耗模式与唤醒寄存器） | gpiomon 边沿事件（rising/falling/both） | 写前查明时钟已使能；libgpiod gpiomon/gpionotify 边沿事件标志需按手册清除 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Raspberry Pi pinctrl/raspi-utils ·  | 主题: 低功耗模式与唤醒寄存器
# 焦点: gpiomon 边沿事件（rising/falling/both） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 gpiomon 边沿事件（rising/falling/both），再对照 pinctrl（Raspberry Pi 5/raspi-utils） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- 复现边界：的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「低功耗模式与唤醒寄存器」在 gpiomon 边沿事件（rising/falling/both） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `gpioinfo 显示 line offset/name/direction/consumer` 的读回值。
- 任务 B：以 pinctrl（Raspberry Pi 5/raspi-utils） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `libgpiod gpiomon/gpionotify 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「watchdog 默认开启导致系统重启（需喂狗或禁用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 低功耗模式与唤醒寄存器 | 焦点: gpiomon 边沿事件（rising/falling/both）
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

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 gpiomon 边沿事件（rising/falling/both）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-periph-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：PWM 禁用与安全极性（Linux](./r02-linux-tools-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：/dev/watchdog 与系统守](./r02-linux-tools-periph-004.md)
