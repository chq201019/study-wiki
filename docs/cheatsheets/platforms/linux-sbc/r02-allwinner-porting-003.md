---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——调试引脚与烧录接口迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-003）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：调试引脚与烧录接口迁移；适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/pwm"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——调试引脚与烧录接口迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-003）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-003

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：源 GPIO 模型 GPIO_SWPORT_DDR_H/L（方向）；目标 GPIO 模型 Pn_DAT（数据）；源中断：GIC 接收 GPIO 控制器汇聚中断；目标中断：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：源引脚条件 UART 引脚（uartX_TX/RX 复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜GPIO 初始化改写**：把源侧 libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output() 改写为目标侧 libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_input()，并按 Pn_DAT（数据） 设置方向/上下拉/复用；目标侧 Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码
5. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 中断与回调改写**：源运用 GPIO0–GPIO4 IRQ 汇总到 GIC，目标运用 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：源定时器 看门狗 `/dev/watchdog`（dw_wdt）；目标定时器 用户态 timerfd/clock_gettime；将源寄存器 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与目标 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：源低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；目标低功耗 注意 SD/eMMC 落盘；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建改写**：目标构建命令 cat /sys/kernel/debug/pinctrl/*/pinmux-pins；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 ls /sys/class/pwm/ 的构建与烧录记录。
11. **易错边界与回滚（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_SWPORT_DDR_H/L（方向） | Pn_DAT（数据） | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 全志 H3/H6/A64/D1 |
| 中断与回调 | GPIO0–GPIO4 IRQ 汇总到 GIC | PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 全志 H3/H6/A64/D1 |
| 定时器/PWM | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按 调试引脚与烧录接口迁移 改写并回归复验；R02-003 目标 全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | /sys/devices/system/cpu/cpu*/cpufreq/ | /sys/devices/system/cpu/cpu*/cpufreq/ | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 全志 H3/H6/A64/D1 |
| 工具链/烧录 | cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-003 | 主题: 调试引脚与烧录接口迁移
# 焦点: 3.3V/5V/GND 排针引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
uname -r
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 3.3V/5V/GND 排针引脚，再对照 调试串口 UART0（ttyS0，115200 8N1） 与下方表格完成设置复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 复现边界：R02-003 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：复核 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 3.3V/5V/GND 排针引脚 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_SWPORT_DDR_H/L（方向） / libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_output() 改为目标侧 Pn_DAT（数据） / libgpiod v1: gpiod_chip_get_line()/gpiod_line_request_input()，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO0–GPIO4 IRQ 汇总到 GIC 到 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 到 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/devices/system/cpu/cpu*/cpufreq/ 设定低功耗与唤醒，按 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-003）

- 任务 A（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）：围绕「调试引脚与烧录接口迁移」在 3.3V/5V/GND 排针引脚 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并比对 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 调试串口 UART0（ttyS0，115200 8N1） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `AXP PMIC 中断（H3/H6/A64 板）` 排查周期、触发沿与标志清除，记录 R02-003 实测波形。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-003｜核验人/日期：______。

```bash
# R02-003 复核命令单 | 全志 H3/H6/A64/D1 | RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
# 主题: 调试引脚与烧录接口迁移 | 焦点: 3.3V/5V/GND 排针引脚
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify R02-003 done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 3.3V/5V/GND 排针引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-004（同系列同表型）](./r02-allwinner-porting-004.md)
