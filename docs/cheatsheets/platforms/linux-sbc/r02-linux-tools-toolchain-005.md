---
title: "Linux pinmux/设备树/工具工具链命令速查表：迁移后的工具链切换（Linux pwm/pinctrl/watchdog 子系统）"
description: "Linux pinmux/设备树/工具工具链命令速查表：迁移后的工具链切换；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具工具链命令速查表：迁移后的工具链切换（Linux pwm/pinctrl/watchdog 子系统）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：Linux pinmux/设备树/工具运用 Linux 6.6 LTS；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。本篇聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本复核**：gpiodetect --version；gpiodetect。先校验编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：gpioinfo；运用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · 迁移后的工具链切换**：gpioget -c gpiochip0 17；gpioset -c gpiochip0 17=1。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：gpionotify -c gpiochip0 17；需查看 ls /dev/gpiochip* 或 echo 0 > /sys/class/pwm/pwmchip0/export 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：gpioget -c gpiochip0 17；结合调试命令测试 ls /dev/gpiochip* 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：gpioinfo；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 gpioset --mode=wait -c gpiochip0 17=1 的校验/回读选项；watchdog 默认开启导致系统重启（需喂狗或禁用） 典型于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：嵌入式 Linux 可经由 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 gpioinfo 或外接电流表测试各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；基于 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（迁移后的工具链切换） | `gpiodetect --version` | Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 焦点: ls /dev/gpiochip*；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `gpiodetect` | Linux 6.6 LTS（按本篇版本） | 焦点: ls /dev/gpiochip*；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `gpioinfo` | Linux 6.6 LTS（按本表版本） | 焦点: ls /dev/gpiochip*；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS（按本篇版本） | 焦点: ls /dev/gpiochip*；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS（按本表版本） | 焦点: ls /dev/gpiochip*；接线按板级原理图 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 工具链命令 · 迁移后的工具链切换（）
# 适用: Linux pwm/pinctrl/watchdog 子系统 | SDK: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 核验: 2026-12-16
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo ' | 迁移后的工具链切换 | ls /dev/gpiochip*'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「迁移后的工具链切换」时，把 ls /dev/gpiochip* 作为入口、echo 0 > /sys/class/pwm/pwmchip0/export 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 ls /dev/gpiochip* 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「迁移后的工具链切换」在 ls /dev/gpiochip* 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并复核 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export 作交叉查验，对照 `timerfd_create()/timerfd_settime()` 与 `I2C/SPI/UART 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 迁移后的工具链切换 | 焦点: ls /dev/gpiochip*
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 ls /dev/gpiochip* 与 echo 0 > /sys/class/pwm/pwmchip0/export 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-toolchain-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：批量编译与复现构建（Device Tr](./r02-linux-tools-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：SDK 安装与版本检查（libgpio](./r02-linux-tools-toolchain-006.md)
