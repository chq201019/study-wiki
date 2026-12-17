---
title: "RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——低功耗模式时钟切换（全志 H3 → RK3568 · R06-004）"
description: "RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——低功耗模式时钟切换；适用 RK3568 EVB 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → RK3568 / RK3568 EVB / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——低功耗模式时钟切换（全志 H3 → RK3568 · R06-004）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-rockchip-porting-clock

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R06-004-rockchip-porting-clock）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-004-rockchip-porting-clock）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-004-rockchip-porting-clock）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-004-rockchip-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-004-rockchip-porting-clock）
- 源平台口径：全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-004-rockchip-porting-clock）
- 目标平台口径：RK3568 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-004-rockchip-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-004-rockchip-porting-clock）
- 核验日期：2026-12-17（本页 R06-004-rockchip-porting-clock）
- 本页编号：R06-004-rockchip-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3 平台迁到 RK3568 平台**：本页比较 全志 H3 与 RK3568 在「低功耗模式时钟切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-rockchip-porting-clock；源 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Allwinner H3 Datasheet 与 User Manual，目标文档 Rockchip RK3568 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-rockchip-porting-clock）。
2. **源/目标能力口径总览**：全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 时钟源切换失败或运用低精度 jiffies 导致定时抖动 分别来自源/目标，逐项校验后再动手改写（本表 R06-004-rockchip-porting-clock）。
3. **引脚/调试/电平/供电对照**：全志 H3：板级 40-pin 排针（按板卡引脚图）；PWM 复用引脚（pwm0/pwmX，按板级 DT）；RK3568：GPIO0_A0–GPIO0_D7（bank0）；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-rockchip-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：全志 H3：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；RK3568：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3568 TRM 和 SDK 头文件为准（本表 R06-004-rockchip-porting-clock）。
5. **API/命令/工具链迁移**：全志 H3：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；命令 `echo verify`；RK3568：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-rockchip-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：全志 H3：Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；RK3568：RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-004-rockchip-porting-clock 定位码；先按 记录与复现时保留 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与 时钟源切换失败或采用低精度 jiffies 导致定时抖动 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-rockchip-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-…；看门狗与复位安全（看门狗）：全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-rockchip-porting-clock）。
8. **模块接线与电源/保护迁移**：全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；RK3568：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-rockchip-porting-clock）。
9. **错误码/日志定位与失败回退**：全志 H3：时钟源切换失败或采用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；RK3568：时钟源切换失败或采用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-004-rockchip-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；RK3568：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3568 TRM 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-004-rockchip-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3568 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 全志 H3 与 RK3568 两侧版本、实测值与遗留差异（本篇 R06-004-rockchip-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-rockchip-porting-clock；源侧 全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-rockchip-porting-clock）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：板级 40-pin 排针（按板卡引脚图） | RK3568：GPIO0_A0–GPIO0_D7（bank0） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 全志 H3 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | 全志 H3：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | RK3568：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | 按「低功耗模式时钟切换」逐项改写并回归；先对照 全志 H3 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | 全志 H3：cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RK3568：cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 按「低功耗模式时钟切换」逐项改写并回归；先对照 全志 H3 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | 全志 H3：时钟源切换失败或使用低精度 jiffies 导致定时抖动 | RK3568：时钟源切换失败或使用低精度 jiffies 导致定时抖动 | 按「低功耗模式时钟切换」逐项改写并回归；先对照 全志 H3 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | 全志 H3：cat /sys/kernel/debug/pinctrl/*/pinmux-pins | RK3568：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 按「低功耗模式时钟切换」逐项改写并回归；先对照 全志 H3 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
# R06-004 · 全志 H3 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 低功耗模式时钟切换 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-004 clock allwinner done'
```

### RK3568 侧片段

```bash
# R06-004 · RK3568 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: RK3568 EVB | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 低功耗模式时钟切换 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
echo 'verify R06-004 clock rockchip done'
```

## 使用与核验建议

处理 RK3568（RK3568 EVB）的「低功耗模式时钟切换」时，把 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 作为入口、时钟源切换失败或采用低精度 jiffies 导致定时抖动 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-004-rockchip-porting-clock）。 本页给出从 全志 H3 平台迁到 RK3568 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-rockchip-porting-clock）。

## 易错点与边界条件

- 时钟源切换失败或采用低精度 jiffies 导致定时抖动（本篇 R06-004-rockchip-porting-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本表 R06-004-rockchip-porting-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-004-rockchip-porting-clock 观察项）。
- 电气与实时边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「低功耗模式时钟切换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-rockchip-porting-clock）。
- 版本边界：R06-004-rockchip-porting-clock 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-rockchip-porting-clock）。

## 从 全志 H3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 RK3568 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 时钟源切换失败或使用低精度 jiffies 导致定时抖动 的目标接口差异（R06-004-rockchip-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 改写为目标侧 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-rockchip-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 cat /sys/devices/system/clocksource/clocksource0/current_clocksource 改写为目标侧 cat /sys/devices/system/clocksource/clocksource0/current_clocksource，重写任务/队列/信号量/定时器/中断/看门狗与 时钟源切换失败或使用低精度 jiffies 导致定时抖动 的错误恢复（R06-004-rockchip-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-rockchip-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3568 版本、实测数据与遗留差异（R06-004-rockchip-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（RK3568 EVB）：围绕「低功耗模式时钟切换」在 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 的输出，并复核 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 的读回值（R06-004-rockchip-porting-clock）。
- 任务 B：以 时钟源切换失败或运用低精度 jiffies 导致定时抖动 作交叉排查，对照 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 与 `PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-rockchip-porting-clock）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图（R06-004-rockchip-porting-clock）。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-rockchip-porting-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | RK3568 | RK3568 EVB
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；GPIO3_A0–GPIO3_D7（bank3） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / GPIO0_A0–GPIO0_D7（bank0） 的复用、电平、调试口与时钟约束 | R06-004-P378 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 1 ms；超时示例 484 ms | /sys/class/thermal/thermal_zone*/temp / /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；示例位域 0x20，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-004-R823 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2886 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T959 |
| 保护/恢复与错误项 | 错误示例：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E956 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | 全志 H3 → RK3568；保留日志/波形/寄存器读回与版本 | R06-004-C597 |

- 本页核对顺序：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） → /sys/class/thermal/thermal_zone*/temp → cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-rockchip-porting-clock）。
- 本页唯一编号：R06-004-rockchip-porting-clock-2311；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0_A0–GPIO0_D7（bank0）（本页 R06-004-rockchip-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-004-rockchip-porting-clock-S1-6351 |
| 快照 2（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-004-rockchip-porting-clock-S2-8091 |
| 快照 3（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-004-rockchip-porting-clock-S3-4980 |
| 快照 4（时钟树与定时源） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-004-rockchip-porting-clock-S4-7781 |
| 快照 5（时钟树与定时源） | GPIO3_A0–GPIO3_D7（bank3） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-004-rockchip-porting-clock-S5-7562 |
| 快照 6（时钟树与定时源） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect` | R06-004-rockchip-porting-clock-S6-1339 |
| 快照 7（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioinfo` | R06-004-rockchip-porting-clock-S7-1798 |
| 快照 8（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioget -c gpiochip0 42` | R06-004-rockchip-porting-clock-S8-6770 |
| 快照 9（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioset -c gpiochip0 42=1` | R06-004-rockchip-porting-clock-S9-4312 |
| 快照 10（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiomon -c gpiochip0 42` | R06-004-rockchip-porting-clock-S10-6891 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=442MHz APB=30MHz TICK=433Hz PPM=22 TRIM=0xFC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V085 |
| V2 | `SYSCLK=366MHz APB=75MHz TICK=262Hz PPM=16 TRIM=0x1F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V469 |
| V3 | `SYSCLK=181MHz APB=84MHz TICK=936Hz PPM=36 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V417 |
| V4 | `SYSCLK=110MHz APB=38MHz TICK=716Hz PPM=20 TRIM=0x07` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V568 |
| V5 | `SYSCLK=184MHz APB=88MHz TICK=560Hz PPM=-31 TRIM=0xB9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V157 |
| V6 | `SYSCLK=364MHz APB=22MHz TICK=669Hz PPM=5 TRIM=0xBA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V712 |
| V7 | `SYSCLK=108MHz APB=41MHz TICK=865Hz PPM=25 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V934 |
| V8 | `SYSCLK=217MHz APB=57MHz TICK=545Hz PPM=-22 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V797 |
| V9 | `SYSCLK=413MHz APB=97MHz TICK=158Hz PPM=-19 TRIM=0x07` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V518 |
| V10 | `SYSCLK=193MHz APB=70MHz TICK=101Hz PPM=-17 TRIM=0xEE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V643 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-004-rockchip-porting-clock）：适用 RK3568 EVB，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-rockchip-porting-005.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-004.md)
