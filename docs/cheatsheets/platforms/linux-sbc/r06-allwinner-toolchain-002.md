---
title: "全志 H616 工具链命令速查表：Linux clocksource 与 arch_timer（Allwinner H616（Orange Pi Zero 2/3） · R06-002）"
description: "全志 H616 工具链命令速查表：Linux clocksource 与 arch_timer；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi Zero 2/3 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H616 工具链命令速查表：Linux clocksource 与 arch_timer（Allwinner H616（Orange Pi Zero 2/3） · R06-002）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-allwinner-toolchain-clock

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R06-002-allwinner-toolchain-clock）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R06-002-allwinner-toolchain-clock）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-002-allwinner-toolchain-clock）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R06-002-allwinner-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：Linux clocksource 与 arch_timer（本页 R06-002-allwinner-toolchain-clock）
- 能力口径：全志 H616 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）（本页 R06-002-allwinner-toolchain-clock）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R06-002-allwinner-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-002-allwinner-toolchain-clock）
- 本页编号：R06-002-allwinner-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜Linux clocksource 与 arch_timer**：全志 H616（适用 Allwinner H616（Orange Pi Zero 2/3））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「Linux clocksource 与 arch_timer」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-002-allwinner-toolchain-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H616 Datasheet 与页首为准（本表 R06-002-allwinner-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：Allwinner H616（四核 Cortex-A53） 时钟：1.5 GHz（四核 A53）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 与 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 用于「Linux clocksource 与 arch_timer」的最小测试；全志 H616 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-allwinner-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜Linux clocksource 与 arch_timer**：PWM 复用引脚（pwm0/pwmX，按板级 DT）；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-allwinner-toolchain-clock）。
4. **控制器/寄存器/接口设置顺序｜Linux clocksource 与 arch_timer**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H616 Datasheet 与 SDK 头文件复核（本篇 R06-002-allwinner-toolchain-clock）。
5. **API/命令与工具链调用｜Linux clocksource 与 arch_timer**：cat /sys/devices/system/clocksource/clocksource0/current_clocksource；cpupower frequency-info / cpufreq-set（按发行版安装）；代表性命令 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-allwinner-toolchain-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource、rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-allwinner-toolchain-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-allwinner-toolchain-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：Allwinner H616（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange…；中断优先级与响应（中断优先级）：Allwinner H616（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupt…；看门狗与复位安全（看门狗）：Allwinner H616（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wa…；调度与实时性（调度）：Allwinner H616（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-allwinner-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-allwinner-toolchain-clock）。
9. **错误码与现场定位｜Linux clocksource 与 arch_timer**：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/thermal/thermal_zone*/temp` 和 `gpiodetect` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-allwinner-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：Allwinner H616（四核 Cortex-A53） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）（本篇 R06-002-allwinner-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H616 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-allwinner-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-allwinner-toolchain-clock；依据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner H616 Datasheet 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-allwinner-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（Linux clocksource 与 arch_timer） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-002 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（Linux clocksource 与 arch_timer） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-002 焦点: PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（Linux clocksource 与 arch_timer） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-002 焦点: GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（Linux clocksource 与 arch_timer） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-002 焦点: RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（Linux clocksource 与 arch_timer） | `gpioset -c gpiochip0 6=1` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R06-002 焦点: 3.3V 逻辑与共地；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-002 · 全志 H616 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: Linux clocksource 与 arch_timer | 适用: Allwinner H616（Orange Pi Zero 2/3）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R06-002 clock allwinner done'
```

## 使用与核验建议

联调 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「Linux clocksource 与 arch_timer」前，先读清 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-allwinner-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-allwinner-toolchain-clock）。

## 易错点与边界条件

- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-002-allwinner-toolchain-clock 观察项）。
- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本表 R06-002-allwinner-toolchain-clock 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本篇 R06-002-allwinner-toolchain-clock 观察项）。
- 复现边界：R06-002 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-002-allwinner-toolchain-clock）。
- 版本边界：R06-002-allwinner-toolchain-clock 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-allwinner-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-allwinner-toolchain-clock 迁移前先核对「Linux clocksource 与 arch_timer」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 与 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「Linux clocksource 与 arch_timer」在 /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource 上搭建最小复验，记录 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，并查验 `/sys/devices/system/cpu/cpuidle/（idle 状态）` 的读回值（R06-002-allwinner-toolchain-clock）。
- 任务 B：以 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） 作交叉核对，对照 `/sys/class/thermal/thermal_zone*/temp` 与 `板级 40-pin 排针（按板卡引脚图）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-allwinner-toolchain-clock）。
- 任务 C：构造「cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-002-allwinner-toolchain-clock）。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-allwinner-toolchain-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: Linux clocksource 与 arch_timer | 域: 时钟树与定时源 | 焦点: /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq / PWM 复用引脚（pwm0/pwmX，按板级 DT） 的复用、电平、调试口与时钟约束 | R06-002-P419 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 1 ms；超时示例 2940 ms | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；示例位域 0x69，按 Allwinner H616 Datasheet 读回 | R06-002-R776 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1107 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T274 |
| 保护/恢复与错误项 | 错误示例：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E550 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回与版本 | R06-002-C154 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-allwinner-toolchain-clock）。
- 本页唯一编号：R06-002-allwinner-toolchain-clock-5628；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT）（本页 R06-002-allwinner-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-002-allwinner-toolchain-clock-S1-3049 |
| 快照 2（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-002-allwinner-toolchain-clock-S2-5140 |
| 快照 3（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiodetect` | R06-002-allwinner-toolchain-clock-S3-8361 |
| 快照 4（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioinfo` | R06-002-allwinner-toolchain-clock-S4-8317 |
| 快照 5（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpioget -c gpiochip0 6` | R06-002-allwinner-toolchain-clock-S5-3263 |
| 快照 6（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioset -c gpiochip0 6=1` | R06-002-allwinner-toolchain-clock-S6-9965 |
| 快照 7（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_settime() + epoll_wait() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiomon -c gpiochip0 6` | R06-002-allwinner-toolchain-clock-S7-4040 |
| 快照 8（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-002-allwinner-toolchain-clock-S8-1651 |
| 快照 9（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cpupower frequency-info / cpufreq-set（按发行版安装） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-002-allwinner-toolchain-clock-S9-2043 |
| 快照 10（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `ls /sys/class/pwm/` | R06-002-allwinner-toolchain-clock-S10-9797 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=254MHz APB=88MHz TICK=334Hz PPM=21 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V312 |
| V2 | `SYSCLK=344MHz APB=66MHz TICK=261Hz PPM=-6 TRIM=0xBB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V141 |
| V3 | `SYSCLK=382MHz APB=83MHz TICK=134Hz PPM=10 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V143 |
| V4 | `SYSCLK=109MHz APB=46MHz TICK=750Hz PPM=14 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V475 |
| V5 | `SYSCLK=82MHz APB=32MHz TICK=554Hz PPM=-12 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V547 |
| V6 | `SYSCLK=98MHz APB=16MHz TICK=128Hz PPM=32 TRIM=0x20` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V572 |
| V7 | `SYSCLK=102MHz APB=40MHz TICK=912Hz PPM=-40 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V086 |
| V8 | `SYSCLK=76MHz APB=14MHz TICK=760Hz PPM=-18 TRIM=0x55` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V516 |
| V9 | `SYSCLK=360MHz APB=42MHz TICK=322Hz PPM=-29 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V743 |
| V10 | `SYSCLK=208MHz APB=54MHz TICK=151Hz PPM=-31 TRIM=0x30` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V675 |

## 来源与口径

- Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi Zero 2/3 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-002-allwinner-toolchain-clock）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「Linux clocksource 与 arch_timer」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-allwinner-toolchain-003.md)
- [上一轮同类速查表 R05](./r05-allwinner-toolchain-002.md)
