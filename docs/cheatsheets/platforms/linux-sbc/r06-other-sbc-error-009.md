---
title: "Orange Pi/NanoPi 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（Orange Pi Zero 3/Orange Pi 3B · R06-009）"
description: "Orange Pi/NanoPi 错误码速查表：RTC 时钟源 LSE 与 LSI 校准；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "Armbian 发行说明（2026-12 核验）"
---

# Orange Pi/NanoPi 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（Orange Pi Zero 3/Orange Pi 3B · R06-009）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-other-sbc-error-clock

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R06-009-other-sbc-error-clock）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-009-other-sbc-error-clock）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-009-other-sbc-error-clock）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-009-other-sbc-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准（本页 R06-009-other-sbc-error-clock）
- 能力口径：Orange Pi/NanoPi 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-009-other-sbc-error-clock）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R06-009-other-sbc-error-clock）
- 核验日期：2026-12-17（本页 R06-009-other-sbc-error-clock）
- 本页编号：R06-009-other-sbc-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC 时钟源 LSE 与 LSI 校准**：Orange Pi/NanoPi（适用 Orange Pi Zero 3/Orange Pi 3B）运用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「RTC 时钟源 LSE 与 LSI 校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-009-other-sbc-error-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本篇 R06-009-other-sbc-error-clock）。
2. **时钟树与定时源 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）` 与 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 用于「RTC 时钟源 LSE 与 LSI 校准」的最小测试；Orange Pi/NanoPi 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-other-sbc-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC 时钟源 LSE 与 LSI 校准**：GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-009-other-sbc-error-clock）。
4. **控制器/寄存器/接口设定顺序｜RTC 时钟源 LSE 与 LSI 校准**：/sys/class/thermal/thermal_zone*/temp；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件复核（本篇 R06-009-other-sbc-error-clock）。
5. **API/命令与工具链调用｜RTC 时钟源 LSE 与 LSI 校准**：cpupower frequency-info / cpufreq-set（按发行版安装）；rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）；代表性命令 `nproc`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-009-other-sbc-error-clock）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq、gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-other-sbc-error-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-009-other-sbc-error-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；中断优先级与响应（中断优先级）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC，用户态用 libgpio…；看门狗与复位安全（看门狗）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watch…；调度与实时性（调度）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-other-sbc-error-clock）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-009-other-sbc-error-clock）。
9. **错误码与现场定位｜RTC 时钟源 LSE 与 LSI 校准**：PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）；时钟源切换失败或运用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 和 `cat /sys/power/state` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-other-sbc-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本表 R06-009-other-sbc-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-009-other-sbc-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-other-sbc-error-clock；依据 Armbian 发行说明（2026-12 核验） 与 Orange Pi / NanoPi 官方用户手册与设备树，并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-other-sbc-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | 中断不进/优先级配置错误（RTC 时钟源 LSE 与 LSI 校准） | 查 /sys/class/thermal/thermal_zone*/temp 与日志/复位原因；`nproc` | 先查时钟/引脚与中断使能；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） |
| 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | 时钟/晶振/波特率或 tick 偏差（RTC 时钟源 LSE 与 LSI 校准） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志/复位原因；`cat /sys/power/state` | 回读状态/时钟寄存器并重算分频；RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） |
| cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | 栈溢出/HardFault/异常崩溃（RTC 时钟源 LSE 与 LSI 校准） | 查 /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state 与日志/复位原因；`cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | 查栈水位/HardFault 寄存器；3.3V 逻辑与共地 |
| PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | 看门狗复位/喂狗超时（RTC 时钟源 LSE 与 LSI 校准） | 查 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与日志/复位原因；`uname -a` | 查喂狗路径与复位标志；Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） |
| PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | 任务饥饿/死锁/优先级反转/构建错误（RTC 时钟源 LSE 与 LSI 校准） | 查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与日志/复位原因；`cat /proc/cmdline` | 查阻塞/锁顺序与任务优先级；板载 LED/按键 GPIO |

## 命令 / 代码片段

```bash
# R06-009 · Orange Pi/NanoPi · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Orange Pi Zero 3/Orange Pi 3B | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
echo 'verify R06-009 clock other-sbc done'
```

## 使用与核验建议

阅读本篇后可按 Orange Pi Zero 3/Orange Pi 3B 的「RTC 时钟源 LSE 与 LSI 校准」排查清单复核 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-009-other-sbc-error-clock）。 迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-other-sbc-error-clock）。

## 易错点与边界条件

- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）（本表 R06-009-other-sbc-error-clock 观察项）。
- 时钟源切换失败或运用低精度 jiffies 导致定时抖动（本篇 R06-009-other-sbc-error-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-009-other-sbc-error-clock 观察项）。
- 复现边界：R06-009 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-009-other-sbc-error-clock）。
- 版本边界：R06-009-other-sbc-error-clock 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-other-sbc-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-other-sbc-error-clock 迁移前先核对「RTC 时钟源 LSE 与 LSI 校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「RTC 时钟源 LSE 与 LSI 校准」在 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 上搭建最小复验，记录 `nproc` 的输出，并比对 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值（R06-009-other-sbc-error-clock）。
- 任务 B：以 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 作交叉排查，对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 与 `PWM 排针复用引脚` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-other-sbc-error-clock）。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-009-other-sbc-error-clock）。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-009｜本表 R06-009-other-sbc-error-clock｜核验人/日期：______。

```bash
# R06-009 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型）；PWM 排针复用引脚 | /sys/class/thermal/thermal_zone*/temp / GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） 的复用、电平、调试口与时钟约束 | R06-009-P265 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 13 ms；超时示例 1931 ms | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/devices/system/cpu/cpuidle/（idle 状态）；示例位域 0x22，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-009-R971 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2620 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T422 |
| 保护/恢复与错误项 | 错误示例：时钟源切换失败或使用低精度 jiffies 导致定时抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E717 |
| 复核命令与证据 | `nproc` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回与版本 | R06-009-C264 |

- 本页核对顺序：Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） → /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource → 时钟源切换失败或使用低精度 jiffies 导致定时抖动 → `nproc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-other-sbc-error-clock）。
- 本页唯一编号：R06-009-other-sbc-error-clock-8478；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）（本页 R06-009-other-sbc-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cpupower frequency-info / cpufreq-set（按发行版安装） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `uname -a` | R06-009-other-sbc-error-clock-S1-4458 |
| 快照 2（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-009-other-sbc-error-clock-S2-0414 |
| 快照 3（时钟树与定时源） | PWM 排针复用引脚 | /sys/devices/system/cpu/cpuidle/（idle 状态） | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts` | R06-009-other-sbc-error-clock-S3-0536 |
| 快照 4（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/thermal/thermal_zone*/temp | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-other-sbc-error-clock-S4-2824 |
| 快照 5（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-other-sbc-error-clock-S5-2135 |
| 快照 6（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_settime() + epoll_wait() | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `lscpu` | R06-009-other-sbc-error-clock-S6-3009 |
| 快照 7（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `nproc` | R06-009-other-sbc-error-clock-S7-7017 |
| 快照 8（时钟树与定时源） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/power/state` | R06-009-other-sbc-error-clock-S8-3826 |
| 快照 9（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/devices/system/cpu/cpuidle/（idle 状态） | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-009-other-sbc-error-clock-S9-9988 |
| 快照 10（时钟树与定时源） | PWM 排针复用引脚 | /sys/class/thermal/thermal_zone*/temp | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `uname -a` | R06-009-other-sbc-error-clock-S10-9269 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=340MHz APB=33MHz TICK=873Hz PPM=29 TRIM=0xDB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V101 |
| V2 | `SYSCLK=389MHz APB=65MHz TICK=369Hz PPM=-3 TRIM=0x1A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V161 |
| V3 | `SYSCLK=321MHz APB=101MHz TICK=917Hz PPM=-34 TRIM=0x3E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V753 |
| V4 | `SYSCLK=117MHz APB=19MHz TICK=686Hz PPM=12 TRIM=0x4F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V190 |
| V5 | `SYSCLK=165MHz APB=58MHz TICK=812Hz PPM=-14 TRIM=0x0F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V412 |
| V6 | `SYSCLK=134MHz APB=94MHz TICK=666Hz PPM=-25 TRIM=0x3E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V603 |
| V7 | `SYSCLK=260MHz APB=38MHz TICK=515Hz PPM=13 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V893 |
| V8 | `SYSCLK=314MHz APB=67MHz TICK=273Hz PPM=-16 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V985 |
| V9 | `SYSCLK=63MHz APB=95MHz TICK=984Hz PPM=38 TRIM=0x69` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V044 |
| V10 | `SYSCLK=421MHz APB=86MHz TICK=738Hz PPM=6 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V779 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-009-other-sbc-error-clock）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「RTC 时钟源 LSE 与 LSI 校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-other-sbc-error-010.md)
- [上一轮同类速查表 R05](./r05-other-sbc-error-009.md)
