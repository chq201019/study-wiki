---
title: "RK3568/RK3566/RK3588 工具链命令速查表：构建与编译命令（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3568/RK3566/RK3588 工具链命令速查表：构建与编译命令；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：构建与编译命令（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本查验**：wdctl / systemctl status watchdog（查看看门狗状态）；dmesg | grep -i pinctrl。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：gpiodetect；运用本页文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（构建与编译命令）**：gpioinfo；gpioget -c gpiochip0 42。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：gpioset -c gpiochip0 42=1；gpiomon -c gpiochip0 42。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；须查看 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 或 echo 0 > /sys/class/pwm/pwmchip0/export 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：gpioinfo；结合调试命令测试 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：gpiodetect；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先比对 gpioset -c gpiochip0 42=1 的校验/回读选项；pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 高发于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 gpiodetect 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；参照 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（构建与编译命令） | `wdctl / systemctl status watchdog（查看看门狗状态）` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `dmesg / grep -i pinctrl` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本表版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · 工具链命令 · 构建与编译命令（）
# 适用: RK3588（Rock 5B / Orange Pi 5） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 核验: 2026-12-16
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo ' | 构建与编译命令 | cat /sys/kernel/debug/pinctrl/'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「构建与编译命令」场景，先锁定焦点资源 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 echo 0 > /sys/class/pwm/pwmchip0/export，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「构建与编译命令」在 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-rockchip 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/gpio/gpiochip0/label` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 构建与编译命令 | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 与 echo 0 > /sys/class/pwm/pwmchip0/export 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-toolchain-009.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：目标芯片/板级选择（RK3566（O](./r02-rockchip-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：烧录与下载命令（RK3588S（Or](./r02-rockchip-toolchain-009.md)
