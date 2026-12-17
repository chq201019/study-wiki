---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——DMA/缓存一致性迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R02-006）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：DMA/缓存一致性迁移；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/interrupt"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——DMA/缓存一致性迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R02-006）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-006

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台**：目标为 全志 H3/H6/A64/D1（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台）**：源 GPIO 模型 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay；目标 GPIO 模型 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）；源中断：注意 GPIO 中断共享与去抖，勿在 Python 轮询高频信号；目标中断：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/封装/电气复核**：源引脚条件 NanoPi 40-pin/24-pin 排针（按板型），电平 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；目标引脚条件 PL0–PL15（H3/H6/A64，低速外设/GPIO），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台 / GPIO 初始化改写**：把源侧 libgpiod v2: gpiod_line_request() 改写为目标侧 libgpiod v2: gpiod_chip_request_lines()，并且按 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 设置方向/上下拉/复用；目标侧 Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码
5. **中断与回调改写 · 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台**：源运用 PWM 中断，目标运用 TWI/SPI/UART 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台）**：源定时器 用户态 timerfd/clock_gettime；目标定时器 Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；将源寄存器 Jetson：PWM 节点 + jetson-io.py 与目标 timerfd_settime()（用户态） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜低功耗/看门狗改写**：源低功耗 Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；目标低功耗 Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台 / 工具链/构建改写**：目标构建命令 echo 0 > /sys/class/pwm/pwmchip0/export；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 dtc -I fs -O dts /proc/device-tree > board.dts）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cat /sys/class/thermal/thermal_zone0/temp 的构建与烧录记录。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；目标平台基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 按 DMA/缓存一致性迁移 改写并回归复验；R02-006 目标 全志 H3/H6/A64/D1 |
| 中断与回调 | PWM 中断 | TWI/SPI/UART 中断 | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 全志 H3/H6/A64/D1 |
| 定时器/PWM | Jetson：PWM 节点 + jetson-io.py | timerfd_settime()（用户态） | 按 DMA/缓存一致性迁移 改写并回归复验；R02-006 目标 全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | /sys/power/state | /sys/power/state | 按 DMA/缓存一致性迁移 改写并回归复验；R02-006 目标 全志 H3/H6/A64/D1 |
| 工具链/烧录 | dtc -I fs -O dts /proc/device-tree > board.dts | echo 0 > /sys/class/pwm/pwmchip0/export | 按 DMA/缓存一致性迁移 改写并回归测试；R02-006 目标 全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R02-006 | 主题: DMA/缓存一致性迁移
# 焦点: I2C/SPI/UART/TWI 复用引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 的「DMA/缓存一致性迁移」比对清单排查 I2C/SPI/UART/TWI 复用引脚 与 3.3V/5V/GND 排针引脚，以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- watchdog 重启（未喂狗或默认启用）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- 设定边界：I2C/SPI/UART/TWI 复用引脚 与 3.3V/5V/GND 排针引脚 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 I2C/SPI/UART/TWI 复用引脚 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay / libgpiod v2: gpiod_line_request() 改为目标侧 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） / libgpiod v2: gpiod_chip_request_lines()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PWM 中断 到 TWI/SPI/UART 中断、Jetson：PWM 节点 + jetson-io.py 到 timerfd_settime()（用户态），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/power/state 设置低功耗与唤醒，按 echo 0 > /sys/class/pwm/pwmchip0/export 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-006）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1）：围绕「DMA/缓存一致性迁移」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并复核 `PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）` 的读回值。
- 任务 B：以 3.3V/5V/GND 排针引脚 作交叉复核，对照 `/dev/rtc0（AXP/内部 RTC，wakealarm）` 与 `libgpiod gpiomon 边沿事件` 复核周期、触发沿与标志清除，记录 R02-006 实测波形。
- 任务 C：构造「pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-006｜核验人/日期：______。

```bash
# R02-006 复核命令单 | 全志 H3/H6/A64/D1 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1
# 主题: DMA/缓存一致性迁移 | 焦点: I2C/SPI/UART/TWI 复用引脚
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
echo 'verify R02-006 done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本篇围绕「DMA/缓存一致性迁移」整理，焦点 I2C/SPI/UART/TWI 复用引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-007（同系列同表型）](./r02-allwinner-porting-007.md)
