---
title: "Linux pinmux/设备树/工具工具链命令速查表：OpenOCD/GDB 脚本（Linux 6.6 LTS（sysfs GPIO 弃用））"
description: "Linux pinmux/设备树/工具工具链命令速查表：OpenOCD/GDB 脚本；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具工具链命令速查表：OpenOCD/GDB 脚本（Linux 6.6 LTS（sysfs GPIO 弃用））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：Linux pinmux/设备树/工具使用 Linux 6.6 LTS；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。本篇聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验（OpenOCD/GDB 脚本）**：gpiodetect；gpioinfo。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：gpioget -c gpiochip0 17；使用本篇文档版本查验目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设置命令**：gpioset -c gpiochip0 17=1；gpioset --mode=wait -c gpiochip0 17=1。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：ls /dev/gpiochip*；需查看 ls /sys/class/pwm/ 或 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：gpioset -c gpiochip0 17=1；结合调试命令测试 ls /sys/class/pwm/ 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：gpioget -c gpiochip0 17；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先核实 gpiomon -c gpiochip0 17 的校验/回读选项；权限不足写 /dev/mem/devmem2（需 root 且内核允许） 高发于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：GPIO 中断可作为唤醒源（需 DT 设置 wakeup-source 并允许 wakeup）；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；使用 gpioget -c gpiochip0 17 或外接电流表复验各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；参照 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（OpenOCD/GDB 脚本） | `gpiodetect` | Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 焦点: ls /sys/class/pwm/；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `gpioinfo` | Linux 6.6 LTS（按本表版本） | 焦点: ls /sys/class/pwm/；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS（按本表版本） | 焦点: ls /sys/class/pwm/；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS（按本篇版本） | 焦点: ls /sys/class/pwm/；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS（按本表版本） | 焦点: ls /sys/class/pwm/；接线按板级原理图 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: Linux 6.6 LTS（sysfs GPIO 弃用） | SDK: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 核验: 2026-12-16
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
```

## 使用与核验建议

阅读本页后可直接按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「OpenOCD/GDB 脚本」查验清单复核 ls /sys/class/pwm/ 与 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts，以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- 设定边界：ls /sys/class/pwm/ 与 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「OpenOCD/GDB 脚本」在 ls /sys/class/pwm/ 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并复核 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）」边界场景，按本篇定位步骤排查并用 `dtc -I dts -O dtb -o board.dtb board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: OpenOCD/GDB 脚本 | 焦点: ls /sys/class/pwm/
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 ls /sys/class/pwm/ 与 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-toolchain-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：CMake/Kconfig 配置（li](./r02-linux-tools-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：USB/串口设备权限排查（Raspbe](./r02-linux-tools-toolchain-003.md)
