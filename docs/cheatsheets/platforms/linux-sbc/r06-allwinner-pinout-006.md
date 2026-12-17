---
title: "全志 H3 引脚映射速查表：RTC 日历与闹钟唤醒（Allwinner H3（Orange Pi PC/Zero） · R06-006）"
description: "全志 H3 引脚映射速查表：RTC 日历与闹钟唤醒；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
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
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi PC/Zero 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H3 引脚映射速查表：RTC 日历与闹钟唤醒（Allwinner H3（Orange Pi PC/Zero） · R06-006）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-allwinner-pinout-clock

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-006-allwinner-pinout-clock）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-006-allwinner-pinout-clock）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-006-allwinner-pinout-clock）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-006-allwinner-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 日历与闹钟唤醒（本页 R06-006-allwinner-pinout-clock）
- 能力口径：全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-006-allwinner-pinout-clock）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R06-006-allwinner-pinout-clock）
- 核验日期：2026-12-17（本页 R06-006-allwinner-pinout-clock）
- 本页编号：R06-006-allwinner-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC 日历与闹钟唤醒**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「RTC 日历与闹钟唤醒」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-006-allwinner-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本篇 R06-006-allwinner-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本表焦点资源 `3.3V 逻辑与共地` 与 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 用于「RTC 日历与闹钟唤醒」的最小测试；全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-allwinner-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC 日历与闹钟唤醒**：3.3V 逻辑与共地；板级 40-pin 排针（按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-allwinner-pinout-clock）。
4. **控制器/寄存器/接口设置顺序｜RTC 日历与闹钟唤醒**：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件查验（本篇 R06-006-allwinner-pinout-clock）。
5. **API/命令与工具链调用｜RTC 日历与闹钟唤醒**：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；代表性命令 `gpioinfo`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-006-allwinner-pinout-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-allwinner-pinout-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-allwinner-pinout-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；中断优先级与响应（中断优先级）：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属…；看门狗与复位安全（看门狗）：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watch…；调度与实时性（调度）：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-allwinner-pinout-clock）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-allwinner-pinout-clock）。
9. **错误码与现场定位｜RTC 日历与闹钟唤醒**：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设定或电源域不支持）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 和 `gpioget -c gpiochip0 6` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-allwinner-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-006-allwinner-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-006-allwinner-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-allwinner-pinout-clock；依据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-allwinner-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTC 日历与闹钟唤醒） | 3.3V 逻辑与共地 | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） |
| 中断/GPIO 输入引脚（RTC 日历与闹钟唤醒） | 板级 40-pin 排针（按板卡引脚图） | 边沿触发、上下拉、去抖与中断向量/优先级；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） |
| 时钟/晶振/定时引脚（RTC 日历与闹钟唤醒） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） |
| 供电/去耦/电平引脚（RTC 日历与闹钟唤醒） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；查 /sys/devices/system/cpu/cpuidle/（idle 状态） / gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） |
| 测量/心跳/逻辑分析仪测试点（RTC 日历与闹钟唤醒） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | GPIO 翻转标记任务/中断时序，探头最短接地；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；查 /sys/class/thermal/thermal_zone*/temp / pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） |

## 命令 / 代码片段

```bash
# R06-006 · 全志 H3 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: RTC 日历与闹钟唤醒 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect
gpioinfo
echo 'verify R06-006 clock allwinner done'
```

## 使用与核验建议

处理 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「RTC 日历与闹钟唤醒」时，把 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 作为入口、gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-006-allwinner-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-allwinner-pinout-clock）。

## 易错点与边界条件

- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-006-allwinner-pinout-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本篇 R06-006-allwinner-pinout-clock 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-006-allwinner-pinout-clock 观察项）。
- 复现边界：R06-006 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-allwinner-pinout-clock）。
- 版本边界：R06-006-allwinner-pinout-clock 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-allwinner-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-allwinner-pinout-clock 迁移前先核对「RTC 日历与闹钟唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「RTC 日历与闹钟唤醒」在 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-006-allwinner-pinout-clock）。
- 任务 B：以 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 作交叉核对，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-allwinner-pinout-clock）。
- 任务 C：构造「cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-006-allwinner-pinout-clock）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：时钟树与定时源（交叉五类）｜R06-006｜本表 R06-006-allwinner-pinout-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: RTC 日历与闹钟唤醒 | 域: 时钟树与定时源 | 焦点: /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；板级 40-pin 排针（按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / 3.3V 逻辑与共地 的复用、电平、调试口与时钟约束 | R06-006-P331 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 15 ms；超时示例 965 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x5E，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-006-R265 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1543 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T111 |
| 保护/恢复与错误项 | 错误示例：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E449 |
| 复核命令与证据 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-006-C849 |

- 本页核对顺序：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） → /sys/devices/system/cpu/cpuidle/（idle 状态） → RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） → `cat /sys/devices/system/clocksource/clocksource0/current_clocksource`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-allwinner-pinout-clock）。
- 本页唯一编号：R06-006-allwinner-pinout-clock-3306；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 逻辑与共地（本页 R06-006-allwinner-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiodetect` | R06-006-allwinner-pinout-clock-S1-1004 |
| 快照 2（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpioinfo` | R06-006-allwinner-pinout-clock-S2-1643 |
| 快照 3（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpioget -c gpiochip0 6` | R06-006-allwinner-pinout-clock-S3-5170 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioset -c gpiochip0 6=1` | R06-006-allwinner-pinout-clock-S4-2849 |
| 快照 5（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiomon -c gpiochip0 6` | R06-006-allwinner-pinout-clock-S5-9466 |
| 快照 6（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-006-allwinner-pinout-clock-S6-0220 |
| 快照 7（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-006-allwinner-pinout-clock-S7-2894 |
| 快照 8（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `ls /sys/class/pwm/` | R06-006-allwinner-pinout-clock-S8-7772 |
| 快照 9（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-allwinner-pinout-clock-S9-2050 |
| 快照 10（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-006-allwinner-pinout-clock-S10-5769 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=58MHz APB=33MHz TICK=338Hz PPM=8 TRIM=0x1D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V986 |
| V2 | `SYSCLK=269MHz APB=70MHz TICK=448Hz PPM=-19 TRIM=0xD3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V504 |
| V3 | `SYSCLK=286MHz APB=90MHz TICK=261Hz PPM=32 TRIM=0x79` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V091 |
| V4 | `SYSCLK=96MHz APB=83MHz TICK=732Hz PPM=-22 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V869 |
| V5 | `SYSCLK=309MHz APB=14MHz TICK=778Hz PPM=22 TRIM=0x5D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V971 |
| V6 | `SYSCLK=280MHz APB=60MHz TICK=742Hz PPM=-25 TRIM=0x2E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V518 |
| V7 | `SYSCLK=226MHz APB=24MHz TICK=135Hz PPM=9 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V508 |
| V8 | `SYSCLK=190MHz APB=47MHz TICK=949Hz PPM=39 TRIM=0xA4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V721 |
| V9 | `SYSCLK=383MHz APB=51MHz TICK=519Hz PPM=24 TRIM=0xAC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V084 |
| V10 | `SYSCLK=97MHz APB=71MHz TICK=964Hz PPM=-18 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V126 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-006-allwinner-pinout-clock）：适用 Allwinner H3（Orange Pi PC/Zero），主题「RTC 日历与闹钟唤醒」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-allwinner-pinout-007.md)
- [上一轮同类速查表 R05](./r05-allwinner-pinout-006.md)
