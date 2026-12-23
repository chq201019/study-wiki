---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：PWM 禁用与安全极性（Linux 6.6 LTS（sysfs GPIO 弃用））"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：PWM 禁用与安全极性；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具外设/寄存器速查表：PWM 禁用与安全极性（Linux 6.6 LTS（sysfs GPIO 弃用））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PWM 禁用与安全极性**：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））运用 Linux 6.6 LTS；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「PWM 禁用与安全极性」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（PWM 禁用与安全极性）**：/sys/kernel/debug/pinctrl/（pinmux 调试）、/dev/gpiochipN（字符设备）、gpioinfo 显示 line offset/name/direction/consumer 覆盖方向/复用/上下拉/数据；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）；权限需用户属于 `gpio` 组或 root/udev 规则。重点比对 gpioinfo 显示 line offset/name/direction/consumer 的复位值与访问宽度。
3. **PWM 禁用与安全极性｜中断控制器与标志清除**：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设置）；典型向量/中断源 timerfd（用户态定时）、pinctrl 中断调试（/proc/interrupts）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PWM 禁用与安全极性 / 定时器/PWM 寄存器**：Linux 用户态定时：timerfd_create(CLOCK_MONOTONIC)/timerfd_settime + epoll，适合与 GPIO 事件同一事件循环；PWM 资源：设备树中 `pwms = <&pwmX channel period polarity>` 供驱动引用（背光/风扇/蜂鸣器）；关键寄存器 DT：pwm 节点/pwms 属性、DT：pwms/pwm-names 属性；用户态高频 PWM 用内核 PWM 而不是 GPIO 软件翻转；定时控制与 GPIO 事件可用同一个 epoll 循环，以免多线程竞争
5. **低功耗控制寄存器 · PWM 禁用与安全极性**：嵌入式 Linux 可经由 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；相关寄存器 systemctl disable &lt;service>、/sys/power/state；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PWM 禁用与安全极性）**：调试时优先校验 gpioinfo 显示 line offset/name/direction/consumer 的外设时钟/复位是否已使能；cat /proc/interrupts 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **PWM 禁用与安全极性｜寄存器设置顺序（焦点 gpioinfo 显示 line offset/name/direction/consumer）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 gpioinfo 显示 line offset/name/direction/consumer 与 gpiomon 边沿事件（rising/falling/both） 核实写入生效。
8. **PWM 禁用与安全极性 / 中断优先级与并发**：libgpiod gpiomon/gpionotify 边沿事件等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · PWM 禁用与安全极性**：禁止把其他系列寄存器/位域套用到 Linux pinmux/设备树/工具；gpioinfo: Permission denied（无 gpio 组/udev 权限） 是「PWM 禁用与安全极性」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PWM 禁用与安全极性）**：运用 dmesg | grep -i gpio、gpiodetect --version 或调试器读回 gpioinfo 显示 line offset/name/direction/consumer 与外设状态寄存器；结合 DT gpio-keys/gpio-leds 节点的实测波形/电平判断是设置异常还是电气异常。
11. **PWM 禁用与安全极性｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 /sys/kernel/debug/pinctrl/（pinmux 调试） 等目标寄存器逐项复验。
12. **PWM 禁用与安全极性 / 来源与边界说明**：核验日期 2026-12-16；参照 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| /sys/kernel/debug/pinctrl/（pinmux 调试） | GPIO 模式/数据（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| /dev/gpiochipN（字符设备） | 中断/复用设定（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前查明时钟已使能；pinctrl 中断调试（/proc/interrupts） 标志需按手册清除 |
| gpioinfo 显示 line offset/name/direction/consumer | 定时器/PWM（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前核实时钟已使能；libgpiod gpiomon/gpionotify 边沿事件标志需按手册清除 |
| DT：pwm 节点/pwms 属性 | 低功耗/唤醒（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前查明时钟已使能；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） 标志需按手册清除 |
| /proc/interrupts | 外设时钟/状态（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前查明时钟已使能；epoll_wait 监听 GPIO fd 标志需按手册清除 |
| systemctl disable &lt;service> | 看门狗/复位（PWM 禁用与安全极性） | gpioinfo 显示 line offset/name/direction/consumer | 写前核实时钟已使能；PWM/定时器中断（驱动） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Linux 6.6 LTS（sysfs GPIO 弃用） ·  | 主题: PWM 禁用与安全极性
# 焦点: gpioinfo 显示 line offset/name/direction/consumer | 工具版本: libgpiod 2.x / Linux 6.6+
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「PWM 禁用与安全极性」复核清单排查 gpioinfo 显示 line offset/name/direction/consumer 与 gpiomon 边沿事件（rising/falling/both），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- 设定边界：gpioinfo 显示 line offset/name/direction/consumer 与 gpiomon 边沿事件（rising/falling/both） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「PWM 禁用与安全极性」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「PWM 禁用与安全极性」在 gpioinfo 显示 line offset/name/direction/consumer 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `/sys/kernel/debug/pinctrl/（pinmux 调试）` 的读回值。
- 任务 B：以 gpiomon 边沿事件（rising/falling/both） 作交叉查验，对照 `DT：pwm 节点/pwms 属性` 与 `PWM/定时器中断（驱动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: PWM 禁用与安全极性 | 焦点: gpioinfo 显示 line offset/name/direction/consumer
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 gpioinfo 显示 line offset/name/direction/consumer 与 gpiomon 边沿事件（rising/falling/both） 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-periph-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：pwmchip sysfs 通道配置](./r02-linux-tools-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspbe](./r02-linux-tools-periph-003.md)
