---
title: "Orange Pi/NanoPi 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（NanoPi NEO3/R6S · R06-002）"
description: "Orange Pi/NanoPi 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树"
  - "板载 SoC（Allwinner/Rockchip）数据手册与 TRM"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "Armbian 发行说明（2026-12 核验）"
---

# Orange Pi/NanoPi 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（NanoPi NEO3/R6S · R06-002）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-other-sbc-wiring-clock

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R06-002-other-sbc-wiring-clock）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-002-other-sbc-wiring-clock）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-002-other-sbc-wiring-clock）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-002-other-sbc-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准（本页 R06-002-other-sbc-wiring-clock）
- 能力口径：Orange Pi/NanoPi 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-002-other-sbc-wiring-clock）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R06-002-other-sbc-wiring-clock）
- 核验日期：2026-12-17（本页 R06-002-other-sbc-wiring-clock）
- 本页编号：R06-002-other-sbc-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC 时钟源 LSE 与 LSI 校准**：Orange Pi/NanoPi（适用 NanoPi NEO3/R6S）采用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「RTC 时钟源 LSE 与 LSI 校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-002-other-sbc-wiring-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本表 R06-002-other-sbc-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本表焦点资源 `PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）` 与 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 用于「RTC 时钟源 LSE 与 LSI 校准」的最小复验；Orange Pi/NanoPi 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-other-sbc-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC 时钟源 LSE 与 LSI 校准**：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-other-sbc-wiring-clock）。
4. **控制器/寄存器/接口设置顺序｜RTC 时钟源 LSE 与 LSI 校准**：/sys/class/thermal/thermal_zone*/temp；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件查验（本篇 R06-002-other-sbc-wiring-clock）。
5. **API/命令与工具链调用｜RTC 时钟源 LSE 与 LSI 校准**：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；代表性命令 `nproc`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-other-sbc-wiring-clock）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 板载 LED/按键 GPIO、PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-other-sbc-wiring-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-other-sbc-wiring-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；中断优先级与响应（中断优先级）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC，用户态用 libgpio…；看门狗与复位安全（看门狗）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watch…；调度与实时性（调度）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-other-sbc-wiring-clock）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-other-sbc-wiring-clock）。
9. **错误码与现场定位｜RTC 时钟源 LSE 与 LSI 校准**：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 和 `cat /sys/power/state` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-other-sbc-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板载 LED/按键 GPIO 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-002-other-sbc-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-other-sbc-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-other-sbc-wiring-clock；根据 板载 SoC（Allwinner/Rockchip）数据手册与 TRM 与 Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT），并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-other-sbc-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 调试探针/共地接线：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | 用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先断电量线再上电；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；适配 NanoPi NEO3/R6S 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 中断按键/GPIO 测试点：GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先断电量线再上电；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；适配 NanoPi NEO3/R6S 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 逻辑分析仪/示波器探头：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型）；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对 | 先断电量线再上电；PWM 无输出（DT overlay 未加载或 PWM 引脚未配置）；适配 NanoPi NEO3/R6S 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 供电/去耦/电平转换：3.3V 逻辑与共地 | 内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录 | 先断电量线再上电；时钟源切换失败或使用低精度 jiffies 导致定时抖动；适配 NanoPi NEO3/R6S 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 看门狗/复位/心跳监测接线：Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns | 先断电量线再上电；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；适配 NanoPi NEO3/R6S 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-002 · Orange Pi/NanoPi · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: NanoPi NEO3/R6S | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-002 clock other-sbc done'
```

## 使用与核验建议

联调 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「RTC 时钟源 LSE 与 LSI 校准」前，先读清 板载 LED/按键 GPIO 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-002-other-sbc-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-other-sbc-wiring-clock）。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本表 R06-002-other-sbc-wiring-clock 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本表 R06-002-other-sbc-wiring-clock 观察项）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）（本表 R06-002-other-sbc-wiring-clock 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板载 LED/按键 GPIO 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-002-other-sbc-wiring-clock）。
- 版本边界：R06-002-other-sbc-wiring-clock 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-other-sbc-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-other-sbc-wiring-clock 迁移前先核对「RTC 时钟源 LSE 与 LSI 校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（NanoPi NEO3/R6S）：围绕「RTC 时钟源 LSE 与 LSI 校准」在 板载 LED/按键 GPIO 上搭建最小复验，记录 `nproc` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值（R06-002-other-sbc-wiring-clock）。
- 任务 B：以 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 作交叉查验，对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 与 `板载 LED/按键 GPIO` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-other-sbc-wiring-clock）。
- 任务 C：构造「PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）」边界场景，按本表定位步骤排查并用 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-002-other-sbc-wiring-clock）。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-002｜本表 R06-002-other-sbc-wiring-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 域: 时钟树与定时源 | 焦点: 板载 LED/按键 GPIO
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3.3V 逻辑与共地；板载 LED/按键 GPIO | /sys/class/thermal/thermal_zone*/temp / PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-002-P977 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 18 ms；超时示例 2703 ms | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/devices/system/cpu/cpuidle/（idle 状态）；示例位域 0x58，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-002-R544 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2530 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T811 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E206 |
| 复核命令与证据 | `nproc` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回与版本 | R06-002-C411 |

- 本页核对顺序：3.3V 逻辑与共地 → /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource → gpioset EBUSY（被 gpio-keys/LED/驱动占用） → `nproc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-other-sbc-wiring-clock）。
- 本页唯一编号：R06-002-other-sbc-wiring-clock-7499；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）（本页 R06-002-other-sbc-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `uname -a` | R06-002-other-sbc-wiring-clock-S1-0721 |
| 快照 2（时钟树与定时源） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /proc/cmdline` | R06-002-other-sbc-wiring-clock-S2-9770 |
| 快照 3（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/devices/system/cpu/cpuidle/（idle 状态） | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /proc/interrupts` | R06-002-other-sbc-wiring-clock-S3-2464 |
| 快照 4（时钟树与定时源） | PWM 排针复用引脚 | /sys/class/thermal/thermal_zone*/temp | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-002-other-sbc-wiring-clock-S4-2392 |
| 快照 5（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | clock_gettime(CLOCK_MONOTONIC, &ts) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-002-other-sbc-wiring-clock-S5-2168 |
| 快照 6（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `lscpu` | R06-002-other-sbc-wiring-clock-S6-0512 |
| 快照 7（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_settime() + epoll_wait() | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `nproc` | R06-002-other-sbc-wiring-clock-S7-8811 |
| 快照 8（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/power/state` | R06-002-other-sbc-wiring-clock-S8-3259 |
| 快照 9（时钟树与定时源） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cpupower frequency-info / cpufreq-set（按发行版安装） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-002-other-sbc-wiring-clock-S9-9133 |
| 快照 10（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/class/thermal/thermal_zone*/temp | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `uname -a` | R06-002-other-sbc-wiring-clock-S10-2917 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=402MHz APB=44MHz TICK=642Hz PPM=-40 TRIM=0xD0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V128 |
| V2 | `SYSCLK=140MHz APB=14MHz TICK=900Hz PPM=-22 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V094 |
| V3 | `SYSCLK=390MHz APB=92MHz TICK=218Hz PPM=-39 TRIM=0x6F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V868 |
| V4 | `SYSCLK=48MHz APB=40MHz TICK=881Hz PPM=-40 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V820 |
| V5 | `SYSCLK=66MHz APB=73MHz TICK=500Hz PPM=-22 TRIM=0x38` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V583 |
| V6 | `SYSCLK=129MHz APB=52MHz TICK=458Hz PPM=-7 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V862 |
| V7 | `SYSCLK=48MHz APB=100MHz TICK=113Hz PPM=4 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V803 |
| V8 | `SYSCLK=306MHz APB=25MHz TICK=284Hz PPM=-4 TRIM=0x9B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V002 |
| V9 | `SYSCLK=161MHz APB=16MHz TICK=876Hz PPM=10 TRIM=0x5A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V468 |
| V10 | `SYSCLK=332MHz APB=68MHz TICK=230Hz PPM=-34 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V510 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-002-other-sbc-wiring-clock）：适用 NanoPi NEO3/R6S，主题「RTC 时钟源 LSE 与 LSI 校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-other-sbc-wiring-003.md)
- [上一轮同类速查表 R05](./r05-other-sbc-wiring-002.md)
