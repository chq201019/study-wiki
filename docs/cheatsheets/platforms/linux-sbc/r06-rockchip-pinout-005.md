---
title: "RK3568 引脚映射速查表：定时器时钟与 PWM 频率（RK3568 EVB · R06-005）"
description: "RK3568 引脚映射速查表：定时器时钟与 PWM 频率；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568 引脚映射速查表：定时器时钟与 PWM 频率（RK3568 EVB · R06-005）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rockchip-pinout-clock

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R06-005-rockchip-pinout-clock）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-005-rockchip-pinout-clock）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-005-rockchip-pinout-clock）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-005-rockchip-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器时钟与 PWM 频率（本页 R06-005-rockchip-pinout-clock）
- 能力口径：RK3568 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-005-rockchip-pinout-clock）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R06-005-rockchip-pinout-clock）
- 核验日期：2026-12-17（本页 R06-005-rockchip-pinout-clock）
- 本页编号：R06-005-rockchip-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜定时器时钟与 PWM 频率**：RK3568（适用 RK3568 EVB）采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「定时器时钟与 PWM 频率」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-005-rockchip-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3568 TRM 与页首为准（本篇 R06-005-rockchip-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：2.0 GHz（四核 A55）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 与 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 用于「定时器时钟与 PWM 频率」的最小复验；RK3568 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-rockchip-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜定时器时钟与 PWM 频率**：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；GPIO0_A0–GPIO0_D7（bank0）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-005-rockchip-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜定时器时钟与 PWM 频率**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3568 TRM 与 SDK 头文件查验（本篇 R06-005-rockchip-pinout-clock）。
5. **API/命令与工具链调用｜定时器时钟与 PWM 频率**：cpupower frequency-info / cpufreq-set（按发行版安装）；rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）；代表性命令 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-005-rockchip-pinout-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/devices/system/cpu/cpuidle/（idle 状态）、RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-rockchip-pinout-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-rockchip-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 interrupt-parent = &lt;&gpioX>; interrupts …；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-rockchip-pinout-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-rockchip-pinout-clock）。
9. **错误码与现场定位｜定时器时钟与 PWM 频率**：pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）；时钟源切换失败或采用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/thermal/thermal_zone*/temp` 和 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-rockchip-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/devices/system/cpu/cpuidle/（idle 状态） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）（本篇 R06-005-rockchip-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3568 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-rockchip-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-rockchip-pinout-clock；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验），并对照 Rockchip RK3568 TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-rockchip-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（定时器时钟与 PWM 频率） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） |
| 中断/GPIO 输入引脚（定时器时钟与 PWM 频率） | GPIO0_A0–GPIO0_D7（bank0） | 边沿触发、上下拉、去抖与中断向量/优先级；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；查 /sys/devices/system/cpu/cpuidle/（idle 状态） / 时钟源切换失败或使用低精度 jiffies 导致定时抖动 |
| 时钟/晶振/定时引脚（定时器时钟与 PWM 频率） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；查 /sys/class/thermal/thermal_zone*/temp / cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） |
| 供电/去耦/电平引脚（定时器时钟与 PWM 频率） | GPIO2_A0–GPIO2_D7（bank2） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；RK3568（四核 Cortex-A55） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） |
| 测量/心跳/逻辑分析仪测试点（定时器时钟与 PWM 频率） | GPIO3_A0–GPIO3_D7（bank3） | GPIO 翻转标记任务/中断时序，探头最短接地；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） |

## 命令 / 代码片段

```bash
# R06-005 · RK3568 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: RK3568 EVB | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 定时器时钟与 PWM 频率 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-005 clock rockchip done'
```

## 使用与核验建议

本篇面向 RK3568（RK3568 EVB）的「定时器时钟与 PWM 频率」场景，先锁定焦点接口 /sys/devices/system/cpu/cpuidle/（idle 状态） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-005-rockchip-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先查验 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-rockchip-pinout-clock）。

## 易错点与边界条件

- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）（本表 R06-005-rockchip-pinout-clock 观察项）。
- 时钟源切换失败或运用低精度 jiffies 导致定时抖动（本表 R06-005-rockchip-pinout-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-005-rockchip-pinout-clock 观察项）。
- 复现边界：R06-005 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-rockchip-pinout-clock）。
- 版本边界：R06-005-rockchip-pinout-clock 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-rockchip-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-rockchip-pinout-clock 迁移前先核对「定时器时钟与 PWM 频率」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/devices/system/cpu/cpuidle/（idle 状态） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（RK3568 EVB）：围绕「定时器时钟与 PWM 频率」在 /sys/devices/system/cpu/cpuidle/（idle 状态） 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 的读回值（R06-005-rockchip-pinout-clock）。
- 任务 B：以 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持） 作交叉排查，对照 `/sys/class/thermal/thermal_zone*/temp` 与 `GPIO4_A0–GPIO4_D7（bank4，按封装可用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rockchip-pinout-clock）。
- 任务 C：构造「gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rockchip-pinout-clock）。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-rockchip-pinout-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RK3568 | RK3568 EVB
# 主题: 定时器时钟与 PWM 频率 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/cpu/cpuidle/（idle 状态）
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect
gpioinfo
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0_A0–GPIO0_D7（bank0）；GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 的复用、电平、调试口与时钟约束 | R06-005-P054 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 14 ms；超时示例 2345 ms | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；示例位域 0x61，按 Rockchip RK3568 TRM 读回 | R06-005-R481 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2194 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T329 |
| 保护/恢复与错误项 | 错误示例：时钟源切换失败或使用低精度 jiffies 导致定时抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E172 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568 EVB；保留日志/波形/寄存器读回与版本 | R06-005-C082 |

- 本页核对顺序：GPIO0_A0–GPIO0_D7（bank0） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → 时钟源切换失败或使用低精度 jiffies 导致定时抖动 → `gpioget -c gpiochip0 42`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rockchip-pinout-clock）。
- 本页唯一编号：R06-005-rockchip-pinout-clock-5604；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）（本页 R06-005-rockchip-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiomon -c gpiochip0 42` | R06-005-rockchip-pinout-clock-S1-8281 |
| 快照 2（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-005-rockchip-pinout-clock-S2-3699 |
| 快照 3（时钟树与定时源） | GPIO0_A0–GPIO0_D7（bank0） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-005-rockchip-pinout-clock-S3-6185 |
| 快照 4（时钟树与定时源） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `ls /sys/class/pwm/` | R06-005-rockchip-pinout-clock-S4-6994 |
| 快照 5（时钟树与定时源） | GPIO2_A0–GPIO2_D7（bank2） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-005-rockchip-pinout-clock-S5-0309 |
| 快照 6（时钟树与定时源） | GPIO3_A0–GPIO3_D7（bank3） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-005-rockchip-pinout-clock-S6-9107 |
| 快照 7（时钟树与定时源） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect` | R06-005-rockchip-pinout-clock-S7-6389 |
| 快照 8（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioinfo` | R06-005-rockchip-pinout-clock-S8-4199 |
| 快照 9（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioget -c gpiochip0 42` | R06-005-rockchip-pinout-clock-S9-4360 |
| 快照 10（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpioset -c gpiochip0 42=1` | R06-005-rockchip-pinout-clock-S10-2856 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=387MHz APB=87MHz TICK=111Hz PPM=29 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V479 |
| V2 | `SYSCLK=253MHz APB=23MHz TICK=589Hz PPM=35 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V760 |
| V3 | `SYSCLK=59MHz APB=51MHz TICK=295Hz PPM=-39 TRIM=0xDF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V998 |
| V4 | `SYSCLK=437MHz APB=27MHz TICK=361Hz PPM=-14 TRIM=0x40` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V565 |
| V5 | `SYSCLK=443MHz APB=93MHz TICK=206Hz PPM=25 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V242 |
| V6 | `SYSCLK=209MHz APB=28MHz TICK=245Hz PPM=-13 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V770 |
| V7 | `SYSCLK=154MHz APB=67MHz TICK=307Hz PPM=30 TRIM=0xAA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V763 |
| V8 | `SYSCLK=193MHz APB=39MHz TICK=450Hz PPM=-1 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V266 |
| V9 | `SYSCLK=155MHz APB=92MHz TICK=759Hz PPM=35 TRIM=0x95` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V414 |
| V10 | `SYSCLK=198MHz APB=41MHz TICK=455Hz PPM=26 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V239 |

## 来源与口径

- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-005-rockchip-pinout-clock）：适用 RK3568 EVB，主题「定时器时钟与 PWM 频率」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-rockchip-pinout-006.md)
- [上一轮同类速查表 R05](./r05-rockchip-pinout-005.md)
