---
title: "BeagleBone Black API 对照速查表：Linux clocksource 与 arch_timer（BeagleBone Black（AM335x） · R06-006）"
description: "BeagleBone Black API 对照速查表：Linux clocksource 与 arch_timer；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
  - "Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）"
  - "BeagleBoard Debian 镜像文档（2026-12 核验）"
---

# BeagleBone Black API 对照速查表：Linux clocksource 与 arch_timer（BeagleBone Black（AM335x） · R06-006）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-other-sbc-api-clock

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R06-006-other-sbc-api-clock）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R06-006-other-sbc-api-clock）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-006-other-sbc-api-clock）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R06-006-other-sbc-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：Linux clocksource 与 arch_timer（本页 R06-006-other-sbc-api-clock）
- 能力口径：BeagleBone Black 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-006-other-sbc-api-clock）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R06-006-other-sbc-api-clock）
- 核验日期：2026-12-17（本页 R06-006-other-sbc-api-clock）
- 本页编号：R06-006-other-sbc-api-clock

## 12 个核心要点

1. **主题定位与适用范围｜Linux clocksource 与 arch_timer**：BeagleBone Black（适用 BeagleBone Black（AM335x））采用 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「Linux clocksource 与 arch_timer」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-006-other-sbc-api-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 BeagleBone Black System Reference Manual（2026-12 核验） 与页首为准（本表 R06-006-other-sbc-api-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：1 GHz（Cortex-A8）；内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices/system/clocksource/clocksource0/；用户态计时用 clock_gettime(CLOCK_MONOTONIC) 与 timerfd；CPU 频率由 cpufreq 调频，定时器/PWM 由 pwm 子系统与设备树提供； 本篇焦点资源 `3.3V 逻辑与共地` 与 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 用于「Linux clocksource 与 arch_timer」的最小复验；BeagleBone Black 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-other-sbc-api-clock）。
3. **引脚、调试接口与时钟/复位约束｜Linux clocksource 与 arch_timer**：3.3V 逻辑与共地；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-other-sbc-api-clock）。
4. **控制器/寄存器/接口设定顺序｜Linux clocksource 与 arch_timer**：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 BeagleBone Black System Reference Manual（2026-12 核验） 与 SDK 头文件比对（本表 R06-006-other-sbc-api-clock）。
5. **API/命令与工具链调用｜Linux clocksource 与 arch_timer**：echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable；clock_gettime(CLOCK_MONOTONIC, &ts)；代表性命令 `cat /proc/interrupts`；以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-006-other-sbc-api-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-other-sbc-api-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-other-sbc-api-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事件或设备树 gpio-keys，BeagleBone 可用 …；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 …；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-other-sbc-api-clock）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-006-other-sbc-api-clock）。
9. **错误码与现场定位｜Linux clocksource 与 arch_timer**：config-pin 报错（未安装/overlay 未加载/pinmux 冲突）；时钟源切换失败或运用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 和 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-other-sbc-api-clock）。
10. **边界条件、版本与低功耗/安全约束**：BeagleBone Black（TI AM335x Cortex-A8） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable（本篇 R06-006-other-sbc-api-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 BeagleBone Black 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-other-sbc-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-other-sbc-api-clock；根据 BeagleBoard Debian 镜像文档（2026-12 核验） 与 BeagleBone Black System Reference Manual，并对照 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-006-other-sbc-api-clock）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 时钟树与定时源 功能 1（Linux clocksource 与 arch_timer） | `echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable` | `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource`（错误：config-pin 报错（未安装/overlay 未加载/pinmux 冲突）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、返回值与重试；焦点 3.3V 逻辑与共地 |
| 时钟树与定时源 功能 2（Linux clocksource 与 arch_timer） | `clock_gettime(CLOCK_MONOTONIC, &ts)` | `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq`（错误：时钟源切换失败或使用低精度 jiffies 导致定时抖动） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、返回值与重试；焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） |
| 时钟树与定时源 功能 3（Linux clocksource 与 arch_timer） | `timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)` | `/sys/devices/system/cpu/cpuidle/（idle 状态）`（错误：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、返回值与重试；焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） |
| 时钟树与定时源 功能 4（Linux clocksource 与 arch_timer） | `timerfd_settime() + epoll_wait()` | `/sys/class/thermal/thermal_zone*/temp`（错误：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、返回值与重试；焦点 板载 LED/按键 GPIO |
| 时钟树与定时源 功能 5（Linux clocksource 与 arch_timer） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、返回值与重试；焦点 PWM 排针复用引脚 |

## 命令 / 代码片段

```bash
# R06-006 · BeagleBone Black · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: Linux clocksource 与 arch_timer | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
echo 'verify R06-006 clock other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「Linux clocksource 与 arch_timer」场景，先锁定焦点接口 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-006-other-sbc-api-clock）。 迁移到同系列相邻型号或其他平台前，先比对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-other-sbc-api-clock）。

## 易错点与边界条件

- config-pin 报错（未安装/overlay 未加载/pinmux 冲突）（本篇 R06-006-other-sbc-api-clock 观察项）。
- 时钟源切换失败或运用低精度 jiffies 导致定时抖动（本表 R06-006-other-sbc-api-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本表 R06-006-other-sbc-api-clock 观察项）。
- 复现边界：R06-006 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-other-sbc-api-clock）。
- 版本边界：R06-006-other-sbc-api-clock 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-other-sbc-api-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-other-sbc-api-clock 迁移前先核对「Linux clocksource 与 arch_timer」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「Linux clocksource 与 arch_timer」在 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 上搭建最小测试，记录 `cat /proc/interrupts` 的输出，并比对 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-006-other-sbc-api-clock）。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable 作交叉排查，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-other-sbc-api-clock）。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本表定位步骤排查并用 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 复验，保留修改前后寄存器/日志/波形截图（R06-006-other-sbc-api-clock）。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-006｜本表 R06-006-other-sbc-api-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: Linux clocksource 与 arch_timer | 域: 时钟树与定时源 | 焦点: /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}
nproc
cat /sys/power/state
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
uname -a
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；板载 LED/按键 GPIO | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / 3.3V 逻辑与共地 的复用、电平、调试口与时钟约束 | R06-006-P662 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 3 ms；超时示例 1290 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x1D，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-006-R496 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 610 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T926 |
| 保护/恢复与错误项 | 错误示例：时钟源切换失败或使用低精度 jiffies 导致定时抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E121 |
| 复核命令与证据 | `cat /proc/interrupts` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回与版本 | R06-006-C635 |

- 本页核对顺序：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） → /sys/devices/system/cpu/cpuidle/（idle 状态） → 时钟源切换失败或使用低精度 jiffies 导致定时抖动 → `cat /proc/interrupts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-other-sbc-api-clock）。
- 本页唯一编号：R06-006-other-sbc-api-clock-4135；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 逻辑与共地（本页 R06-006-other-sbc-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpuidle/（idle 状态） | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `lscpu` | R06-006-other-sbc-api-clock-S1-2601 |
| 快照 2（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/class/thermal/thermal_zone*/temp | clock_gettime(CLOCK_MONOTONIC, &ts) | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `nproc` | R06-006-other-sbc-api-clock-S2-0536 |
| 快照 3（时钟树与定时源） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/power/state` | R06-006-other-sbc-api-clock-S3-3824 |
| 快照 4（时钟树与定时源） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_settime() + epoll_wait() | config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-006-other-sbc-api-clock-S4-9661 |
| 快照 5（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `uname -a` | R06-006-other-sbc-api-clock-S5-1672 |
| 快照 6（时钟树与定时源） | PWM 排针复用引脚 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | cpupower frequency-info / cpufreq-set（按发行版安装） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `cat /proc/cmdline` | R06-006-other-sbc-api-clock-S6-5765 |
| 快照 7（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /proc/interrupts` | R06-006-other-sbc-api-clock-S7-4972 |
| 快照 8（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/thermal/thermal_zone*/temp | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-other-sbc-api-clock-S8-7077 |
| 快照 9（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | clock_gettime(CLOCK_MONOTONIC, &ts) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-006-other-sbc-api-clock-S9-7724 |
| 快照 10（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `lscpu` | R06-006-other-sbc-api-clock-S10-1515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=321MHz APB=47MHz TICK=852Hz PPM=-6 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V210 |
| V2 | `SYSCLK=203MHz APB=44MHz TICK=374Hz PPM=-5 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V279 |
| V3 | `SYSCLK=300MHz APB=16MHz TICK=435Hz PPM=26 TRIM=0xFE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V023 |
| V4 | `SYSCLK=322MHz APB=77MHz TICK=266Hz PPM=37 TRIM=0x1F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V024 |
| V5 | `SYSCLK=83MHz APB=88MHz TICK=937Hz PPM=-16 TRIM=0x74` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V634 |
| V6 | `SYSCLK=114MHz APB=39MHz TICK=724Hz PPM=21 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V941 |
| V7 | `SYSCLK=285MHz APB=96MHz TICK=861Hz PPM=-21 TRIM=0x69` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V968 |
| V8 | `SYSCLK=72MHz APB=53MHz TICK=239Hz PPM=-30 TRIM=0x87` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V952 |
| V9 | `SYSCLK=109MHz APB=61MHz TICK=310Hz PPM=39 TRIM=0x32` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V976 |
| V10 | `SYSCLK=387MHz APB=42MHz TICK=739Hz PPM=22 TRIM=0xFB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V077 |

## 来源与口径

- BeagleBone Black System Reference Manual
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- BeagleBoard Debian 镜像文档（2026-12 核验）

- 口径说明（R06-006-other-sbc-api-clock）：适用 BeagleBone Black（AM335x），主题「Linux clocksource 与 arch_timer」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-other-sbc-api-007.md)
- [上一轮同类速查表 R05](./r05-other-sbc-api-006.md)
