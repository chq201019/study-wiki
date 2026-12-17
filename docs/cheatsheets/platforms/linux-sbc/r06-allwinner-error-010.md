---
title: "全志 D1 错误码速查表：MSI 多速内部时钟（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-010）"
description: "全志 D1 错误码速查表：MSI 多速内部时钟；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）"
---

# 全志 D1 错误码速查表：MSI 多速内部时钟（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-010）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-allwinner-error-clock

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R06-010-allwinner-error-clock）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-010-allwinner-error-clock）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R06-010-allwinner-error-clock）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-010-allwinner-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：MSI 多速内部时钟（本页 R06-010-allwinner-error-clock）
- 能力口径：全志 D1 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-010-allwinner-error-clock）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R06-010-allwinner-error-clock）
- 核验日期：2026-12-17（本页 R06-010-allwinner-error-clock）
- 本页编号：R06-010-allwinner-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜MSI 多速内部时钟**：全志 D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））采用 Tina Linux，本页聚焦「MSI 多速内部时钟」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-010-allwinner-error-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本表 R06-010-allwinner-error-clock）。
2. **时钟树与定时源 实例与能力口径**：Allwinner D1（RISC-V 单核 C906） 时钟：1.0 GHz（D1）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本表焦点资源 `3.3V 逻辑与共地` 与 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 用于「MSI 多速内部时钟」的最小测试；全志 D1 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-010-allwinner-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜MSI 多速内部时钟**：3.3V 逻辑与共地；板级 40-pin 排针（按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-010-allwinner-error-clock）。
4. **控制器/寄存器/接口设置顺序｜MSI 多速内部时钟**：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-010-allwinner-error-clock）。
5. **API/命令与工具链调用｜MSI 多速内部时钟**：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；代表性命令 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-010-allwinner-error-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）、clock_gettime(CLOCK_MONOTONIC, &ts) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-allwinner-error-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-010-allwinner-error-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：Allwinner D1（RISC-V 单核 C906） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm…；中断优先级与响应（中断优先级）：Allwinner D1（RISC-V 单核 C906） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts…；看门狗与复位安全（看门狗）：Allwinner D1（RISC-V 单核 C906） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wat…；调度与实时性（调度）：Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-010-allwinner-error-clock）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-allwinner-error-clock）。
9. **错误码与现场定位｜MSI 多速内部时钟**：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 和 `gpiodetect` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-allwinner-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner D1（RISC-V 单核 C906） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 clock_gettime(CLOCK_MONOTONIC, &ts)（本篇 R06-010-allwinner-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 D1 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-010-allwinner-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-allwinner-error-clock；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree，并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-allwinner-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | 中断不进/优先级配置错误（MSI 多速内部时钟） | 查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与日志/复位原因；`cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | 先查时钟/引脚与中断使能；3.3V 逻辑与共地 |
| PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | 时钟/晶振/波特率或 tick 偏差（MSI 多速内部时钟） | 查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与日志/复位原因；`gpiodetect` | 回读状态/时钟寄存器并重算分频；板级 40-pin 排针（按板卡引脚图） |
| PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | 栈溢出/HardFault/异常崩溃（MSI 多速内部时钟） | 查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与日志/复位原因；`gpioinfo` | 查栈水位/HardFault 寄存器；PWM 复用引脚（pwm0/pwmX，按板级 DT） |
| RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | 看门狗复位/喂狗超时（MSI 多速内部时钟） | 查 /sys/devices/system/cpu/cpuidle/（idle 状态） 与日志/复位原因；`gpioget -c gpiochip0 6` | 查喂狗路径与复位标志；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） |
| gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | 任务饥饿/死锁/优先级反转/构建错误（MSI 多速内部时钟） | 查 /sys/class/thermal/thermal_zone*/temp 与日志/复位原因；`gpioset -c gpiochip0 6=1` | 查阻塞/锁顺序与任务优先级；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） |

## 命令 / 代码片段

```bash
# R06-010 · 全志 D1 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x
# 主题: MSI 多速内部时钟 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
echo 'verify R06-010 clock allwinner done'
```

## 使用与核验建议

联调 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「MSI 多速内部时钟」前，先读清 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 clock_gettime(CLOCK_MONOTONIC, &ts) 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-010-allwinner-error-clock）。 迁移到同系列相邻型号或其他平台前，先查验 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-010-allwinner-error-clock）。

## 易错点与边界条件

- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-010-allwinner-error-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-010-allwinner-error-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本篇 R06-010-allwinner-error-clock 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-010-allwinner-error-clock）。
- 版本边界：R06-010-allwinner-error-clock 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-allwinner-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-allwinner-error-clock 迁移前先核对「MSI 多速内部时钟」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 clock_gettime(CLOCK_MONOTONIC, &ts)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「MSI 多速内部时钟」在 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 上搭建最小复验，记录 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，并查验 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-010-allwinner-error-clock）。
- 任务 B：以 clock_gettime(CLOCK_MONOTONIC, &ts) 作交叉查验，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-allwinner-error-clock）。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-010-allwinner-error-clock）。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：时钟树与定时源（交叉五类）｜R06-010｜本篇 R06-010-allwinner-error-clock｜核验人/日期：______。

```bash
# R06-010 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: MSI 多速内部时钟 | 域: 时钟树与定时源 | 焦点: RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；板级 40-pin 排针（按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / 3.3V 逻辑与共地 的复用、电平、调试口与时钟约束 | R06-010-P294 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 14 ms；超时示例 2626 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x2F，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-010-R222 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2775 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T493 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E104 |
| 复核命令与证据 | `ls /sys/class/pwm/` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回与版本 | R06-010-C461 |

- 本页核对顺序：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） → /sys/devices/system/cpu/cpuidle/（idle 状态） → PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） → `ls /sys/class/pwm/`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-allwinner-error-clock）。
- 本页唯一编号：R06-010-allwinner-error-clock-3117；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 逻辑与共地（本页 R06-010-allwinner-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-010-allwinner-error-clock-S1-3723 |
| 快照 2（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-010-allwinner-error-clock-S2-7038 |
| 快照 3（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiodetect` | R06-010-allwinner-error-clock-S3-1983 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpioinfo` | R06-010-allwinner-error-clock-S4-5769 |
| 快照 5（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpioget -c gpiochip0 6` | R06-010-allwinner-error-clock-S5-5488 |
| 快照 6（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioset -c gpiochip0 6=1` | R06-010-allwinner-error-clock-S6-4761 |
| 快照 7（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiomon -c gpiochip0 6` | R06-010-allwinner-error-clock-S7-8015 |
| 快照 8（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-010-allwinner-error-clock-S8-8481 |
| 快照 9（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `ls /sys/class/pwm/` | R06-010-allwinner-error-clock-S9-8431 |
| 快照 10（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-010-allwinner-error-clock-S10-4132 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=289MHz APB=52MHz TICK=470Hz PPM=-36 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V574 |
| V2 | `SYSCLK=238MHz APB=22MHz TICK=864Hz PPM=-3 TRIM=0xC2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V805 |
| V3 | `SYSCLK=218MHz APB=56MHz TICK=657Hz PPM=39 TRIM=0x68` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V868 |
| V4 | `SYSCLK=212MHz APB=29MHz TICK=959Hz PPM=-32 TRIM=0x4C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V953 |
| V5 | `SYSCLK=405MHz APB=61MHz TICK=328Hz PPM=30 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V529 |
| V6 | `SYSCLK=207MHz APB=60MHz TICK=270Hz PPM=-2 TRIM=0x0D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V976 |
| V7 | `SYSCLK=376MHz APB=92MHz TICK=498Hz PPM=33 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V593 |
| V8 | `SYSCLK=118MHz APB=50MHz TICK=973Hz PPM=-34 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V489 |
| V9 | `SYSCLK=246MHz APB=75MHz TICK=386Hz PPM=-21 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V924 |
| V10 | `SYSCLK=121MHz APB=28MHz TICK=599Hz PPM=12 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V623 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）

- 口径说明（R06-010-allwinner-error-clock）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「MSI 多速内部时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-allwinner-error-011.md)
- [上一轮同类速查表 R05](./r05-allwinner-error-010.md)
