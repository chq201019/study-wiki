---
title: "BeagleBone Black 模块接线速查表：看门狗与调度健康监控（BeagleBone Black（AM335x） · R06-009）"
description: "BeagleBone Black 模块接线速查表：看门狗与调度健康监控；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# BeagleBone Black 模块接线速查表：看门狗与调度健康监控（BeagleBone Black（AM335x） · R06-009）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-other-sbc-wiring-scheduling

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R06-009-other-sbc-wiring-scheduling）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R06-009-other-sbc-wiring-scheduling）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-009-other-sbc-wiring-scheduling）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R06-009-other-sbc-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：看门狗与调度健康监控（本页 R06-009-other-sbc-wiring-scheduling）
- 能力口径：BeagleBone Black 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-009-other-sbc-wiring-scheduling）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R06-009-other-sbc-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-009-other-sbc-wiring-scheduling）
- 本页编号：R06-009-other-sbc-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与调度健康监控**：BeagleBone Black（适用 BeagleBone Black（AM335x））采用 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「看门狗与调度健康监控」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-009-other-sbc-wiring-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 BeagleBone Black System Reference Manual（2026-12 核验） 与页首为准（本篇 R06-009-other-sbc-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本篇焦点资源 `GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）` 与 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 用于「看门狗与调度健康监控」的最小复验；BeagleBone Black 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-other-sbc-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与调度健康监控**：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；调试串口/SSH（监控 CPU/温度/频率）；3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-009-other-sbc-wiring-scheduling）。
4. **控制器/寄存器/接口设置顺序｜看门狗与调度健康监控**：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 BeagleBone Black System Reference Manual（2026-12 核验） 与 SDK 头文件比对（本表 R06-009-other-sbc-wiring-scheduling）。
5. **API/命令与工具链调用｜看门狗与调度健康监控**：sched_setscheduler(pid, SCHED_FIFO, &param)；pthread_setschedparam()；代表性命令 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-009-other-sbc-wiring-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 板载 LED/按键 GPIO、pthread_setschedparam() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-other-sbc-wiring-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-other-sbc-wiring-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linux 内核负责（CFS/SCHED_FIFO/SCHED_RR…；中断优先级与响应（中断优先级）：中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事件或设备树 gpio-keys，BeagleBone 可用 …；时钟树与定时源（时钟）：时钟：1 GHz（Cortex-A8），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /sys/devices…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-other-sbc-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-009-other-sbc-wiring-scheduling）。
9. **错误码与现场定位｜看门狗与调度健康监控**：cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 和 `uname -a` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-other-sbc-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板载 LED/按键 GPIO 与 pthread_setschedparam()（本篇 R06-009-other-sbc-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 BeagleBone Black 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-009-other-sbc-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-009-other-sbc-wiring-scheduling；依据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），并对照 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-009-other-sbc-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 调试探针/共地接线：GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | BeagleBone Black（TI AM335x Cortex-A8） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；适配 BeagleBone Black（AM335x） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 中断按键/GPIO 测试点：调试串口/SSH（监控 CPU/温度/频率） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；适配 BeagleBone Black（AM335x） 电平与调试接口 |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 逻辑分析仪/示波器探头：电流表/USB 功率计（调频与功耗权衡） | PREEMPT_RT 内核可降低不可抢占区延迟；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 先断电量线再上电；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；适配 BeagleBone Black（AM335x） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 供电/去耦/电平转换：散热片/风扇（持续 RT 压测避免降频） | BeagleBone Black（TI AM335x Cortex-A8） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；BeagleBone Black（TI AM335x Cortex-A8） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 先断电量线再上电；config-pin 报错（未安装/overlay 未加载/pinmux 冲突）；适配 BeagleBone Black（AM335x） 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 看门狗/复位/心跳监测接线：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 先断电量线再上电；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；适配 BeagleBone Black（AM335x） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-009 · BeagleBone Black · 调度与实时性 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: 看门狗与调度健康监控 | 命令/接口名按实机替换，先读 --help/manual
set -u
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
cat /proc/sys/kernel/sched_rt_runtime_us
echo 'verify R06-009 scheduling other-sbc done'
```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「看门狗与调度健康监控」时，把 板载 LED/按键 GPIO 作为入口、pthread_setschedparam() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-009-other-sbc-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-other-sbc-wiring-scheduling）。

## 易错点与边界条件

- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本篇 R06-009-other-sbc-wiring-scheduling 观察项）。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本篇 R06-009-other-sbc-wiring-scheduling 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-009-other-sbc-wiring-scheduling 观察项）。
- 电气与实时边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与调度健康监控」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-009-other-sbc-wiring-scheduling）。
- 版本边界：R06-009-other-sbc-wiring-scheduling 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-other-sbc-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-other-sbc-wiring-scheduling 迁移前先核对「看门狗与调度健康监控」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO 与 pthread_setschedparam()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（BeagleBone Black（AM335x））：围绕「看门狗与调度健康监控」在 板载 LED/按键 GPIO 上搭建最小测试，记录 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 的输出，并查验 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-009-other-sbc-wiring-scheduling）。
- 任务 B：以 pthread_setschedparam() 作交叉核对，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-other-sbc-wiring-scheduling）。
- 任务 C：构造「CPU 隔离/中断亲和未设定导致抖动大」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R06-009-other-sbc-wiring-scheduling）。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-009｜本篇 R06-009-other-sbc-wiring-scheduling｜核验人/日期：______。

```bash
# R06-009 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 看门狗与调度健康监控 | 域: 调度与实时性 | 焦点: 板载 LED/按键 GPIO
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 散热片/风扇（持续 RT 压测避免降频）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） 的复用、电平、调试口与时钟约束 | R06-009-P455 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 9 ms；超时示例 2275 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x12，按 BeagleBone Black System Reference Manual（2026-12 核验） 读回 | R06-009-R107 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2838 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T418 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E337 |
| 复核命令与证据 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回与版本 | R06-009-C640 |

- 本页核对顺序：散热片/风扇（持续 RT 压测避免降频） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） → `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-other-sbc-wiring-scheduling）。
- 本页唯一编号：R06-009-other-sbc-wiring-scheduling-6902；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）（本页 R06-009-other-sbc-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /proc/interrupts` | R06-009-other-sbc-wiring-scheduling-S1-1087 |
| 快照 2（调度与实时性） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-other-sbc-wiring-scheduling-S2-5534 |
| 快照 3（调度与实时性） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/kernel/debug/sched/features（按内核版本） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-other-sbc-wiring-scheduling-S3-0578 |
| 快照 4（调度与实时性） | 板载 LED/按键 GPIO | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `lscpu` | R06-009-other-sbc-wiring-scheduling-S4-5041 |
| 快照 5（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `nproc` | R06-009-other-sbc-wiring-scheduling-S5-6999 |
| 快照 6（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /sys/power/state` | R06-009-other-sbc-wiring-scheduling-S6-3315 |
| 快照 7（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | pthread_setschedparam() | config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-009-other-sbc-wiring-scheduling-S7-9732 |
| 快照 8（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `uname -a` | R06-009-other-sbc-wiring-scheduling-S8-7561 |
| 快照 9（调度与实时性） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/kernel/debug/sched/features（按内核版本） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /proc/cmdline` | R06-009-other-sbc-wiring-scheduling-S9-7545 |
| 快照 10（调度与实时性） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /proc/interrupts` | R06-009-other-sbc-wiring-scheduling-S10-2515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=3ms JITTER=119us LOAD=76% SWITCH=25us DL=0x09` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V164 |
| V2 | `PERIOD=19ms JITTER=132us LOAD=89% SWITCH=25us DL=0x12` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V006 |
| V3 | `PERIOD=32ms JITTER=155us LOAD=89% SWITCH=5us DL=0xD3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V155 |
| V4 | `PERIOD=5ms JITTER=175us LOAD=39% SWITCH=25us DL=0x99` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V439 |
| V5 | `PERIOD=25ms JITTER=125us LOAD=89% SWITCH=28us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V774 |
| V6 | `PERIOD=25ms JITTER=75us LOAD=62% SWITCH=20us DL=0xCE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V827 |
| V7 | `PERIOD=25ms JITTER=108us LOAD=84% SWITCH=20us DL=0x42` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V281 |
| V8 | `PERIOD=8ms JITTER=70us LOAD=84% SWITCH=21us DL=0xBE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V128 |
| V9 | `PERIOD=20ms JITTER=100us LOAD=25% SWITCH=19us DL=0x65` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V427 |
| V10 | `PERIOD=50ms JITTER=141us LOAD=83% SWITCH=27us DL=0xDC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V527 |

## 来源与口径

- BeagleBone Black System Reference Manual
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- BeagleBoard Debian 镜像文档（2026-12 核验）

- 口径说明（R06-009-other-sbc-wiring-scheduling）：适用 BeagleBone Black（AM335x），主题「看门狗与调度健康监控」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-other-sbc-wiring-010.md)
- [上一轮同类速查表 R05](./r05-other-sbc-wiring-009.md)
