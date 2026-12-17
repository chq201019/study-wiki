---
title: "Orange Pi/NanoPi 引脚映射速查表：Linux SCHED_FIFO 与 SCHED_RR（NanoPi NEO3/R6S · R06-019）"
description: "Orange Pi/NanoPi 引脚映射速查表：Linux SCHED_FIFO 与 SCHED_RR；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# Orange Pi/NanoPi 引脚映射速查表：Linux SCHED_FIFO 与 SCHED_RR（NanoPi NEO3/R6S · R06-019）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-019 ｜ **本页**：R06-019-other-sbc-pinout-scheduling

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R06-019-other-sbc-pinout-scheduling）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R06-019-other-sbc-pinout-scheduling）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-019-other-sbc-pinout-scheduling）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R06-019-other-sbc-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Linux SCHED_FIFO 与 SCHED_RR（本页 R06-019-other-sbc-pinout-scheduling）
- 能力口径：Orange Pi/NanoPi 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）（本页 R06-019-other-sbc-pinout-scheduling）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R06-019-other-sbc-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-019-other-sbc-pinout-scheduling）
- 本页编号：R06-019-other-sbc-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜Linux SCHED_FIFO 与 SCHED_RR**：Orange Pi/NanoPi（适用 NanoPi NEO3/R6S）采用 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x），本页聚焦「Linux SCHED_FIFO 与 SCHED_RR」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-019-other-sbc-pinout-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 板卡官方用户手册与设备树（2026-12 核验） 与页首为准（本表 R06-019-other-sbc-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `电流表/USB 功率计（调频与功耗权衡）` 与 `/sys/kernel/tracing/（ftrace 事件开关，按内核设定）` 用于「Linux SCHED_FIFO 与 SCHED_RR」的最小复验；Orange Pi/NanoPi 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Armbian 内核（板载 SoC）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 SoC timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（SoC watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5–2.0 GHz（按板型）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-019-other-sbc-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜Linux SCHED_FIFO 与 SCHED_RR**：电流表/USB 功率计（调频与功耗权衡）；散热片/风扇（持续 RT 压测以免降频）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-019-other-sbc-pinout-scheduling）。
4. **控制器/寄存器/接口设定顺序｜Linux SCHED_FIFO 与 SCHED_RR**：/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；/sys/kernel/tracing/（ftrace 事件开关，按内核设定）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 板卡官方用户手册与设备树（2026-12 核验） 与 SDK 头文件比对（本表 R06-019-other-sbc-pinout-scheduling）。
5. **API/命令与工具链调用｜Linux SCHED_FIFO 与 SCHED_RR**：taskset -c 2 ./app（绑定 CPU2）；cyclictest -m -S -p 80 -i 200 -D 60s -h 400；代表性命令 `cat /sys/power/state`；以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-019-other-sbc-pinout-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）、CPU 降频/热节流导致延迟飙升（需记录温度/频率） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-019-other-sbc-pinout-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-019-other-sbc-pinout-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 运行 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）：应…；中断优先级与响应（中断优先级）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 中断体系：Linux GPIO 中断经板载 SoC GPIO 控制器汇聚到 GIC，用户态用 libgpio…；时钟树与定时源（时钟）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 时钟：1.5–2.0 GHz（按板型），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板载 SoC watch…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-019-other-sbc-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-019-other-sbc-pinout-scheduling）。
9. **错误码与现场定位｜Linux SCHED_FIFO 与 SCHED_RR**：CPU 隔离/中断亲和未设定导致抖动大；CPU 降频/热节流导致延迟飙升（需记录温度/频率）；cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 和 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-019-other-sbc-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux 调度调优顺序：查明内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本表 R06-019-other-sbc-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Orange Pi/NanoPi 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-019-other-sbc-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-019-other-sbc-pinout-scheduling；根据 Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT） 与 Armbian 发行说明（2026-12 核验），并对照 板卡官方用户手册与设备树（2026-12 核验） 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-019-other-sbc-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（Linux SCHED_FIFO 与 SCHED_RR） | 电流表/USB 功率计（调频与功耗权衡） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；查 /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / CPU 隔离/中断亲和未配置导致抖动大 |
| 中断/GPIO 输入引脚（Linux SCHED_FIFO 与 SCHED_RR） | 散热片/风扇（持续 RT 压测避免降频） | 边沿触发、上下拉、去抖与中断向量/优先级；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；查 /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / CPU 降频/热节流导致延迟飙升（需记录温度/频率） |
| 时钟/晶振/定时引脚（Linux SCHED_FIFO 与 SCHED_RR） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；PREEMPT_RT 自 Linux 6.12 合入主线，旧版内核需按板卡/发行版确认是否带 RT 补丁 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；查 /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat / cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 |
| 供电/去耦/电平引脚（Linux SCHED_FIFO 与 SCHED_RR） | 板载 LED/按键 GPIO | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Orange Pi / NanoPi 等 ARM64 开发板（按板型） 的 Linux 调度调优顺序：确认内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；查 /sys/kernel/debug/sched/features（按内核版本） / gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） |
| 测量/心跳/逻辑分析仪测试点（Linux SCHED_FIFO 与 SCHED_RR） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | GPIO 翻转标记任务/中断时序，探头最短接地；注意 RT 线程必须阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；查 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / gpioset EBUSY（被 gpio-keys/LED/驱动占用） |

## 命令 / 代码片段

```bash
# R06-019 · Orange Pi/NanoPi · 调度与实时性 | 核验日期 2026-12-17
# 适用: NanoPi NEO3/R6S | OS/内核: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）
# 主题: Linux SCHED_FIFO 与 SCHED_RR | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/sys/kernel/sched_rt_runtime_us
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null || echo '需安装 rt-tests'
taskset -pc $$
echo 'verify R06-019 scheduling other-sbc done'
```

## 使用与核验建议

联调 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「Linux SCHED_FIFO 与 SCHED_RR」前，先读清 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-019-other-sbc-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-019 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-019-other-sbc-pinout-scheduling）。

## 易错点与边界条件

- CPU 隔离/中断亲和未设定导致抖动大（本表 R06-019-other-sbc-pinout-scheduling 观察项）。
- CPU 降频/热节流导致延迟飙升（需记录温度/频率）（本表 R06-019-other-sbc-pinout-scheduling 观察项）。
- cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比（本篇 R06-019-other-sbc-pinout-scheduling 观察项）。
- 设置边界：/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 板卡官方用户手册与设备树（2026-12 核验） 对照复位值与保留位（本表 R06-019-other-sbc-pinout-scheduling）。
- 版本边界：R06-019-other-sbc-pinout-scheduling 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-019-other-sbc-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-019-other-sbc-pinout-scheduling 迁移前先核对「Linux SCHED_FIFO 与 SCHED_RR」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 与 CPU 降频/热节流导致延迟飙升（需记录温度/频率）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-019）

- 任务 A（NanoPi NEO3/R6S）：围绕「Linux SCHED_FIFO 与 SCHED_RR」在 /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） 上搭建最小复验，记录 `cat /sys/power/state` 的输出，并查验 `/sys/kernel/tracing/（ftrace 事件开关，按内核设置）` 的读回值（R06-019-other-sbc-pinout-scheduling）。
- 任务 B：以 CPU 降频/热节流导致延迟飙升（需记录温度/频率） 作交叉查验，对照 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 与 `调试串口/SSH（监控 CPU/温度/频率）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-019 实测数据与日志（R06-019-other-sbc-pinout-scheduling）。
- 任务 C：构造「实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）」边界场景，按本篇定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-019-other-sbc-pinout-scheduling）。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-019｜本表 R06-019-other-sbc-pinout-scheduling｜核验人/日期：______。

```bash
# R06-019 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: Linux SCHED_FIFO 与 SCHED_RR | 域: 调度与实时性 | 焦点: /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-019 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/SSH（监控 CPU/温度/频率）；散热片/风扇（持续 RT 压测避免降频） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） / 电流表/USB 功率计（调频与功耗权衡） 的复用、电平、调试口与时钟约束 | R06-019-P101 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 19 ms；超时示例 390 ms | /sys/kernel/debug/sched/features（按内核版本） / /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；示例位域 0x33，按 板卡官方用户手册与设备树（2026-12 核验） 读回 | R06-019-R993 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2529 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-019-T375 |
| 保护/恢复与错误项 | 错误示例：CPU 降频/热节流导致延迟飙升（需记录温度/频率）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-019-E252 |
| 复核命令与证据 | `cat /sys/power/state` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回与版本 | R06-019-C516 |

- 本页核对顺序：调试串口/SSH（监控 CPU/温度/频率） → /sys/kernel/debug/sched/features（按内核版本） → CPU 降频/热节流导致延迟飙升（需记录温度/频率） → `cat /sys/power/state`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-019-other-sbc-pinout-scheduling）。
- 本页唯一编号：R06-019-other-sbc-pinout-scheduling-3295；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 电流表/USB 功率计（调频与功耗权衡）（本页 R06-019-other-sbc-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /proc/cmdline` | R06-019-other-sbc-pinout-scheduling-S1-2118 |
| 快照 2（调度与实时性） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /proc/interrupts` | R06-019-other-sbc-pinout-scheduling-S2-8329 |
| 快照 3（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-019-other-sbc-pinout-scheduling-S3-5854 |
| 快照 4（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-019-other-sbc-pinout-scheduling-S4-7902 |
| 快照 5（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `lscpu` | R06-019-other-sbc-pinout-scheduling-S5-0380 |
| 快照 6（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `nproc` | R06-019-other-sbc-pinout-scheduling-S6-6738 |
| 快照 7（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /sys/power/state` | R06-019-other-sbc-pinout-scheduling-S7-0997 |
| 快照 8（调度与实时性） | Orange Pi/NanoPi 40-pin/24-pin 排针（3.3V，编号按板型） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-019-other-sbc-pinout-scheduling-S8-8473 |
| 快照 9（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `uname -a` | R06-019-other-sbc-pinout-scheduling-S9-2922 |
| 快照 10（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /proc/cmdline` | R06-019-other-sbc-pinout-scheduling-S10-9203 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=45ms JITTER=165us LOAD=56% SWITCH=25us DL=0x78` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V600 |
| V2 | `PERIOD=15ms JITTER=152us LOAD=89% SWITCH=9us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V745 |
| V3 | `PERIOD=2ms JITTER=135us LOAD=43% SWITCH=4us DL=0x63` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V988 |
| V4 | `PERIOD=35ms JITTER=9us LOAD=38% SWITCH=14us DL=0xA2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V788 |
| V5 | `PERIOD=9ms JITTER=144us LOAD=78% SWITCH=26us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V995 |
| V6 | `PERIOD=44ms JITTER=34us LOAD=60% SWITCH=22us DL=0xD2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V606 |
| V7 | `PERIOD=34ms JITTER=36us LOAD=56% SWITCH=7us DL=0x87` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V979 |
| V8 | `PERIOD=36ms JITTER=102us LOAD=41% SWITCH=28us DL=0x74` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V181 |
| V9 | `PERIOD=2ms JITTER=107us LOAD=92% SWITCH=11us DL=0xB1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V209 |
| V10 | `PERIOD=7ms JITTER=38us LOAD=75% SWITCH=14us DL=0x6E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-019-V286 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树
- 板载 SoC（Allwinner/Rockchip）数据手册与 TRM
- Linux 6.6 内核文档（gpio/pwm/watchdog/PREEMPT_RT）
- Armbian 发行说明（2026-12 核验）

- 口径说明（R06-019-other-sbc-pinout-scheduling）：适用 NanoPi NEO3/R6S，主题「Linux SCHED_FIFO 与 SCHED_RR」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-020（同系列同表型）](./r06-other-sbc-pinout-020.md)
- [上一轮同类速查表 R05](./r05-other-sbc-pinout-019.md)
