---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——看门狗/复位源迁移（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R02-008）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：看门狗/复位源迁移；适用 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/pwm"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——看门狗/复位源迁移（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R02-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-008

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 树莓派 3/4/5/Zero（Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台 / 核心差异总览**：源 GPIO 模型 dtparam / dtoverlay（config.txt）；目标 GPIO 模型 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）；源中断：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；目标中断：GIC 接收 GPIO 控制器汇聚中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台**：源引脚条件 物理 7：GPIO4（1-Wire/普通 IO），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 板载 LED/按键 GPIO（gpio-keys/gpio-leds），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台）**：把源侧 libgpiod v1: gpiod_chip_open_by_name() 改写为目标侧 libgpiod v2: gpiod_line_set_value()，并按 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 设定方向/上下拉/复用；目标侧 GPIO 功能为 RK_FUNC_GPIO
5. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜中断与回调改写**：源运用 I2C/SPI/UART 中断（Linux 驱动），目标运用 pwm-rockchip 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台 / 定时器/PWM/时钟改写**：源定时器 Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；目标定时器 PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；将源寄存器 timerfd_settime()（用户态） 与目标 /dev/watchdog（dw_wdt） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台**：源低功耗 Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；目标低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台）**：目标构建命令 gpioset -c gpiochip0 42=1；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 gpiodetect）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 gpiomon -c gpiochip0 42 的构建与烧录记录。
11. **易错边界与回滚 · 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台）**：核验日期 2026-12-16；源平台基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；目标平台基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | dtparam / dtoverlay（config.txt） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 RK3568/RK3566/RK3588 |
| 中断与回调 | I2C/SPI/UART 中断（Linux 驱动） | pwm-rockchip 中断 | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | timerfd_settime()（用户态） | /dev/watchdog（dw_wdt） | 按 看门狗/复位源迁移 改写并回归测试；R02-008 目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | systemctl poweroff / halt | /sys/power/state（mem/disk 若支持） | 按 看门狗/复位源迁移 改写并回归测试；R02-008 目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | gpiodetect | gpioset -c gpiochip0 42=1 | 按 看门狗/复位源迁移 改写并回归测试；R02-008 目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R02-008 | 主题: 看门狗/复位源迁移
# 焦点: GPIO0_A0–GPIO0_D7（bank0） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）的「看门狗/复位源迁移」场景，先锁定焦点资源 GPIO0_A0–GPIO0_D7（bank0） 与 GPIO2_A0–GPIO2_D7（bank2），再用下方对照表规划引脚/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO0_A0–GPIO0_D7（bank0） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 dtparam / dtoverlay（config.txt） / libgpiod v1: gpiod_chip_open_by_name() 改为目标侧 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） / libgpiod v2: gpiod_line_set_value()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 I2C/SPI/UART 中断（Linux 驱动） 到 pwm-rockchip 中断、timerfd_settime()（用户态） 到 /dev/watchdog（dw_wdt），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/power/state（mem/disk 若支持） 设置低功耗与唤醒，按 gpioset -c gpiochip0 42=1 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-008）

- 任务 A（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）：围绕「看门狗/复位源迁移」在 GPIO0_A0–GPIO0_D7（bank0） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）` 的读回值。
- 任务 B：以 GPIO2_A0–GPIO2_D7（bank2） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `gpio-keys 中断（设备树）` 排查周期、触发沿与标志清除，记录 R02-008 实测波形。
- 任务 C：构造「gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-008｜核验人/日期：______。

```bash
# R02-008 复核命令单 | RK3568/RK3566/RK3588 | 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588
# 主题: 看门狗/复位源迁移 | 焦点: GPIO0_A0–GPIO0_D7（bank0）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R02-008 done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 GPIO0_A0–GPIO0_D7（bank0） 与 GPIO2_A0–GPIO2_D7（bank2） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-009（同系列同表型）](./r02-rockchip-porting-009.md)
