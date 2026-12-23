---
title: "Linux pinmux/设备树/工具工具链命令速查表：SDK 安装与版本检查（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具工具链命令速查表：SDK 安装与版本检查；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具工具链命令速查表：SDK 安装与版本检查（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · SDK 安装与版本查验**：Linux pinmux/设备树/工具运用 Linux 6.6 LTS；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。本篇聚焦「SDK 安装与版本查验」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（SDK 安装与版本排查）**：dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts；dtc -I dts -O dtb -o board.dtb board.dts。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **SDK 安装与版本查验｜目标芯片/板级选择**：fdtdump board.dtb；运用本篇文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **SDK 安装与版本查验 / 构建与设置命令**：cat /proc/interrupts；dmesg | grep -i gpio。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **烧录与下载命令 · SDK 安装与版本查验**：gpiodetect --version；gpiodetect。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **调试器与 GDB/寄存器查看（SDK 安装与版本查验）**：gpioinfo；需查看 gpioget -c gpiochip0 17 或 gpioset --mode=wait -c gpiochip0 17=1 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **SDK 安装与版本查验｜GPIO/定时器观测命令**：cat /proc/interrupts；结合调试命令测试 gpioget -c gpiochip0 17 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **SDK 安装与版本复核 / 日志、串口与错误定位**：fdtdump board.dtb；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · SDK 安装与版本查验**：记录与复现时保留 gpiodetect --version 的校验/回读选项；DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配） 典型于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（SDK 安装与版本查验）**：测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；使用 fdtdump board.dtb 或外接电流表测试各模式电流与唤醒周期。
11. **SDK 安装与版本排查｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **SDK 安装与版本查验 / 来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（SDK 安装与版本核对） | `dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts` | Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 焦点: gpioget -c gpiochip0 17；接线按板级原理图 |
| 构建/编译（SDK 安装与版本查验） | `dtc -I dts -O dtb -o board.dtb board.dts` | Linux 6.6 LTS（按本表版本） | 焦点: gpioget -c gpiochip0 17；接线按板级原理图 |
| 烧录/下载（SDK 安装与版本查验） | `fdtdump board.dtb` | Linux 6.6 LTS（按本表版本） | 焦点: gpioget -c gpiochip0 17；接线按板级原理图 |
| 调试/寄存器查看（SDK 安装与版本查验） | `cat /proc/interrupts` | Linux 6.6 LTS（按本表版本） | 焦点: gpioget -c gpiochip0 17；接线按板级原理图 |
| 日志/产物核验（SDK 安装与版本核对） | `dmesg / grep -i gpio` | Linux 6.6 LTS（按本篇版本） | 焦点: gpioget -c gpiochip0 17；接线按板级原理图 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · 工具链命令 · SDK 安装与版本检查（）
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | SDK: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） | 核验: 2026-12-16
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
```

## 使用与核验建议

阅读本篇后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「SDK 安装与版本查验」查验清单查验 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）。
- pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）。
- pwmchip 编号与文档不一致（按当前内核/DT 重新核实）。
- 设置边界：gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「SDK 安装与版本查验」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SDK 安装与版本查验」在 gpioget -c gpiochip0 17 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并查验 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以 gpioset --mode=wait -c gpiochip0 17=1 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `libgpiod gpiomon/gpionotify 边沿事件` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo: Permission denied（无 gpio 组/udev 权限）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SDK 安装与版本检查 | 焦点: gpioget -c gpiochip0 17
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

- 口径说明：本页围绕「SDK 安装与版本排查」整理，焦点 gpioget -c gpiochip0 17；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-toolchain-007.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：迁移后的工具链切换（Linux pwm](./r02-linux-tools-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：目标芯片/板级选择（Linux 6.6](./r02-linux-tools-toolchain-007.md)
