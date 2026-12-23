---
title: "Linux pinmux/设备树/工具工具链命令速查表：构建与编译命令（Raspberry Pi pinctrl/raspi-utils）"
description: "Linux pinmux/设备树/工具工具链命令速查表：构建与编译命令；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具工具链命令速查表：构建与编译命令（Raspberry Pi pinctrl/raspi-utils）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：Linux pinmux/设备树/工具运用 Linux 6.6 LTS；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本比对**：gpioinfo；gpioget -c gpiochip0 17。先查明编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：gpioset -c gpiochip0 17=1；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（构建与编译命令）**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：ls /sys/class/pwm/；需查看 echo 0 > /sys/class/pwm/pwmchip0/export 或 dtc -I dts -O dtb -o board.dtb board.dts 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：gpioset --mode=wait -c gpiochip0 17=1；结合调试命令复验 echo 0 > /sys/class/pwm/pwmchip0/export 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：gpioset -c gpiochip0 17=1；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先复核 gpionotify -c gpiochip0 17 的校验/回读选项；权限不足写 /dev/mem/devmem2（需 root 且内核允许） 典型于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：嵌入式 Linux 可借助 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 gpioset -c gpiochip0 17=1 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；基于 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（构建与编译命令） | `gpioinfo` | Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS（按本篇版本） | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS（按本篇版本） | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS（按本篇版本） | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS（按本篇版本） | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export；接线按板级原理图 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 工具链命令 · 构建与编译命令（）
# 适用: Raspberry Pi pinctrl/raspi-utils | SDK: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 核验: 2026-12-16
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo ' | 构建与编译命令 | echo 0 > /sys/class/pwm/pwmchi'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「构建与编译命令」场景，先锁定焦点资源 echo 0 > /sys/class/pwm/pwmchip0/export 与 dtc -I dts -O dtb -o board.dtb board.dts，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- 边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「构建与编译命令」在 echo 0 > /sys/class/pwm/pwmchip0/export 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts` 的输出，并比对 `gpiomon 边沿事件（rising/falling/both）` 的读回值。
- 任务 B：以 dtc -I dts -O dtb -o board.dtb board.dts 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/period` 与 `pinctrl 中断调试（/proc/interrupts）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）」边界场景，按本页定位步骤排查并用 `fdtdump board.dtb` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 构建与编译命令 | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 echo 0 > /sys/class/pwm/pwmchip0/export 与 dtc -I dts -O dtb -o board.dtb board.dts 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-toolchain-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：目标芯片/板级选择（Linux 6.6](./r02-linux-tools-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：光敏/LDR 与 ADC 分压（libg](./r02-linux-tools-wiring-001.md)
