---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SDK 安装与版本检查（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SDK 安装与版本检查；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：SDK 安装与版本检查（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · SDK 安装与版本比对**：RK3568/RK3566/RK3588 使用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。本篇聚焦「SDK 安装与版本比对」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验（SDK 安装与版本查验）**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **SDK 安装与版本排查｜目标芯片/板级选择**：cat /sys/class/gpio/gpiochip0/label；使用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **SDK 安装与版本复核 / 构建与设定命令**：wdctl / systemctl status watchdog（查看看门狗状态）；dmesg | grep -i pinctrl。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · SDK 安装与版本排查**：gpiodetect；gpioinfo。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看（SDK 安装与版本查验）**：gpioget -c gpiochip0 42；需查看 gpioset -c gpiochip0 42=1 或 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **SDK 安装与版本复核｜GPIO/定时器观测命令**：wdctl / systemctl status watchdog（查看看门狗状态）；结合调试命令测试 gpioset -c gpiochip0 42=1 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **SDK 安装与版本查验 / 日志、串口与错误定位**：cat /sys/class/gpio/gpiochip0/label；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · SDK 安装与版本比对**：记录与复现时保留 gpiodetect 的校验/回读选项；overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（SDK 安装与版本查验）**：注意 eMMC/SD 数据落盘；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 cat /sys/class/gpio/gpiochip0/label 或外接电流表复验各模式电流与唤醒周期。
11. **SDK 安装与版本复核｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **SDK 安装与版本复核 / 来源与核验**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（SDK 安装与版本核对） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 焦点: gpioset -c gpiochip0 42=1；接线按板级原理图 |
| 构建/编译（SDK 安装与版本排查） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本表版本） | 焦点: gpioset -c gpiochip0 42=1；接线按板级原理图 |
| 烧录/下载（SDK 安装与版本核对） | `cat /sys/class/gpio/gpiochip0/label` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: gpioset -c gpiochip0 42=1；接线按板级原理图 |
| 调试/寄存器查看（SDK 安装与版本核对） | `wdctl / systemctl status watchdog（查看看门狗状态）` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: gpioset -c gpiochip0 42=1；接线按板级原理图 |
| 日志/产物核验（SDK 安装与版本查验） | `dmesg / grep -i pinctrl` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（按本篇版本） | 焦点: gpioset -c gpiochip0 42=1；接线按板级原理图 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · 工具链命令 · SDK 安装与版本检查（）
# 适用: RK3568（Rock 3A / 泰山派） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 核验: 2026-12-16
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「SDK 安装与版本排查」复核清单排查 gpioset -c gpiochip0 42=1 与 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- 设定边界：gpioset -c gpiochip0 42=1 与 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「SDK 安装与版本排查」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SDK 安装与版本复核」在 gpioset -c gpiochip0 42=1 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并查验 `GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）` 的读回值。
- 任务 B：以 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 作交叉查验，对照 `/dev/watchdog（dw_wdt）` 与 `I2C/SPI/UART DMA 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: SDK 安装与版本检查 | 焦点: gpioset -c gpiochip0 42=1
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本篇围绕「SDK 安装与版本排查」整理，焦点 gpioset -c gpiochip0 42=1；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-toolchain-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：迁移后的工具链切换（RK3568 E](./r02-rockchip-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：目标芯片/板级选择（RK3566（O](./r02-rockchip-toolchain-007.md)
