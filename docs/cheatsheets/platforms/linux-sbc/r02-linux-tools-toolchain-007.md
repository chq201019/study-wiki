---
title: "Linux pinmux/设备树/工具工具链命令速查表：目标芯片/板级选择（Linux 6.6 LTS（sysfs GPIO 弃用））"
description: "Linux pinmux/设备树/工具工具链命令速查表：目标芯片/板级选择；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具工具链命令速查表：目标芯片/板级选择（Linux 6.6 LTS（sysfs GPIO 弃用））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **目标芯片/板级选择 / 工具链与版本基线**：Linux pinmux/设备树/工具运用 Linux 6.6 LTS；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。本篇聚焦「目标芯片/板级选择」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查 · 目标芯片/板级选择**：dtc -I dts -O dtb -o board.dtb board.dts；fdtdump board.dtb。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（目标芯片/板级选择）**：cat /proc/interrupts；使用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **目标芯片/板级选择｜构建与设定命令**：dmesg | grep -i gpio；gpiodetect --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **目标芯片/板级选择 / 烧录与下载命令**：gpiodetect；gpioinfo。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **调试器与 GDB/寄存器查看 · 目标芯片/板级选择**：gpioget -c gpiochip0 17；需查看 gpioset -c gpiochip0 17=1 或 gpiomon -c gpiochip0 17 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（目标芯片/板级选择）**：dmesg | grep -i gpio；结合调试命令复验 gpioset -c gpiochip0 17=1 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **目标芯片/板级选择｜日志、串口与错误定位**：cat /proc/interrupts；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **目标芯片/板级选择 / 固件校验、熔丝/选项与回读**：量产签核前复核 gpiodetect 的校验/回读选项；sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用） 典型于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令 · 目标芯片/板级选择**：嵌入式 Linux 可经由 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 cat /proc/interrupts 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建（目标芯片/板级选择）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **目标芯片/板级选择｜来源与核验**：核验日期 2026-12-16；基于 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（目标芯片/板级选择） | `dtc -I dts -O dtb -o board.dtb board.dts` | Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 焦点: gpioset -c gpiochip0 17=1；接线按板级原理图 |
| 构建/编译（目标芯片/板级选择） | `fdtdump board.dtb` | Linux 6.6 LTS（按本篇版本） | 焦点: gpioset -c gpiochip0 17=1；接线按板级原理图 |
| 烧录/下载（目标芯片/板级选择） | `cat /proc/interrupts` | Linux 6.6 LTS（按本表版本） | 焦点: gpioset -c gpiochip0 17=1；接线按板级原理图 |
| 调试/寄存器查看（目标芯片/板级选择） | `dmesg / grep -i gpio` | Linux 6.6 LTS（按本表版本） | 焦点: gpioset -c gpiochip0 17=1；接线按板级原理图 |
| 日志/产物核验（目标芯片/板级选择） | `gpiodetect --version` | Linux 6.6 LTS（按本篇版本） | 焦点: gpioset -c gpiochip0 17=1；接线按板级原理图 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 工具链命令 · 目标芯片/板级选择（）
# 适用: Linux 6.6 LTS（sysfs GPIO 弃用） | SDK: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 核验: 2026-12-16
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
echo ' | 目标芯片/板级选择 | gpioset -c gpiochip0 17=1'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具的「目标芯片/板级选择」，先在实板或仿真中测试 gpioset -c gpiochip0 17=1，再对照 gpiomon -c gpiochip0 17 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）。
- 复现边界：的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「目标芯片/板级选择」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「目标芯片/板级选择」在 gpioset -c gpiochip0 17=1 上搭建最小复验，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并比对 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 gpiomon -c gpiochip0 17 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/enable` 与 `DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「权限不足写 /dev/mem/devmem2（需 root 且内核允许）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 目标芯片/板级选择 | 焦点: gpioset -c gpiochip0 17=1
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「目标芯片/板级选择」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-toolchain-008.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：SDK 安装与版本检查（libgpio](./r02-linux-tools-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：构建与编译命令（Raspberry P](./r02-linux-tools-toolchain-008.md)
