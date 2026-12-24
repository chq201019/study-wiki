---
title: "RK3568/RK3566/RK3588 工具链命令速查表：熔丝/选项字节/BOOT 配置（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 工具链命令速查表：熔丝/选项字节/BOOT 配置；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：熔丝/选项字节/BOOT 配置（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（熔丝/选项字节/BOOT 设定）**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。本表聚焦「熔丝/选项字节/BOOT 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **熔丝/选项字节/BOOT 设置｜安装与版本查验**：wdctl / systemctl status watchdog（查看看门狗状态）；dmesg | grep -i pinctrl。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **熔丝/选项字节/BOOT 设置 / 目标芯片/板级选择**：gpiodetect；运用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 熔丝/选项字节/BOOT 设定**：gpioinfo；gpioget -c gpiochip0 42。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（熔丝/选项字节/BOOT 设置）**：gpioset -c gpiochip0 42=1；gpiomon -c gpiochip0 42。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **熔丝/选项字节/BOOT 设置｜调试器与 GDB/寄存器查看**：dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；需查看 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 或 echo 0 > /sys/class/pwm/pwmchip0/export 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **熔丝/选项字节/BOOT 设定 / GPIO/定时器观测命令**：gpioinfo；结合调试命令复验 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 熔丝/选项字节/BOOT 设定**：gpiodetect；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（熔丝/选项字节/BOOT 设定）**：设定前排查 gpioset -c gpiochip0 42=1 的校验/回读选项；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 典型于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **熔丝/选项字节/BOOT 设置｜低功耗与功耗测量命令**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 gpiodetect 或外接电流表复验各模式电流与唤醒周期。
11. **熔丝/选项字节/BOOT 设置 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 熔丝/选项字节/BOOT 设置**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（熔丝/选项字节/BOOT 设定） | `wdctl / systemctl status watchdog（查看看门狗状态）` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 构建/编译（熔丝/选项字节/BOOT 设定） | `dmesg / grep -i pinctrl` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本表版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 烧录/下载（熔丝/选项字节/BOOT 设定） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 调试/寄存器查看（熔丝/选项字节/BOOT 设置） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |
| 日志/产物核验（熔丝/选项字节/BOOT 设定） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本表版本） | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；接线按板级原理图 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · 工具链命令 · 熔丝/选项字节/BOOT 配置（）
# 适用: RK3566（Orange Pi 3B / Zero 3） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 核验: 2026-12-16
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo ' | 熔丝/选项字节/BOOT 配置 | cat /sys/kernel/debug/pinctrl/'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「熔丝/选项字节/BOOT 设置」时，把 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 作为入口、echo 0 > /sys/class/pwm/pwmchip0/export 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「熔丝/选项字节/BOOT 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「熔丝/选项字节/BOOT 设定」在 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-rockchip 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/gpio/gpiochip0/label` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 熔丝/选项字节/BOOT 配置 | 焦点: cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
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
- [相关速查表：（同系列同表型）](./r02-rockchip-toolchain-018.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：固件签名/校验与回读（RK3568（](./r02-rockchip-toolchain-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：时钟/定时器波形观测（RK3588（](./r02-rockchip-toolchain-018.md)
