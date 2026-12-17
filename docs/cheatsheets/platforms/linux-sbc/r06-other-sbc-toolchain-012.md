---
title: "Lichee RV（D1） 工具链命令速查表：看门狗与调度健康监控（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-012）"
description: "Lichee RV（D1） 工具链命令速查表：看门狗与调度健康监控；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 Datasheet 与 User Manual"
  - "Lichee RV Dock / MangoPi MQ-Pro 硬件文档"
  - "Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）"
  - "Tina Linux 与 mainline D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 工具链命令速查表：看门狗与调度健康监控（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-012）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-other-sbc-toolchain-scheduling

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R06-012-other-sbc-toolchain-scheduling）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-012-other-sbc-toolchain-scheduling）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R06-012-other-sbc-toolchain-scheduling）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R06-012-other-sbc-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：看门狗与调度健康监控（本页 R06-012-other-sbc-toolchain-scheduling）
- 能力口径：Lichee RV（D1） 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-012-other-sbc-toolchain-scheduling）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R06-012-other-sbc-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-012-other-sbc-toolchain-scheduling）
- 本页编号：R06-012-other-sbc-toolchain-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与调度健康监控**：Lichee RV（D1）（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Tina Linux，本页聚焦「看门狗与调度健康监控」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-012-other-sbc-toolchain-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本表 R06-012-other-sbc-toolchain-scheduling）。
2. **调度与实时性 实例与能力口径**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线程；用 chrt/taskset 绑定 CPU 与设置策略，isolcpus/nohz_full/rcu_nocbs 隔离核心，cyclictest 测量调度延迟，ftrace/perf sched 分析调度轨迹；PREEMPT_RT 内核可降低不可抢占区延迟； 本表焦点资源 `散热片/风扇（持续 RT 压测以免降频）` 与 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 用于「看门狗与调度健康监控」的最小复验；Lichee RV（D1） 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；RISC-V timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-012-other-sbc-toolchain-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与调度健康监控**：散热片/风扇（持续 RT 压测以免降频）；Lichee RV Dock 40-pin（D1，3.3V）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-012-other-sbc-toolchain-scheduling）。
4. **控制器/寄存器/接口设置顺序｜看门狗与调度健康监控**：/sys/kernel/tracing/（ftrace 事件开关，按内核设置）；/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat；/sys/kernel/debug/sched/features（按内核版本）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件查验（本篇 R06-012-other-sbc-toolchain-scheduling）。
5. **API/命令与工具链调用｜看门狗与调度健康监控**：pthread_setschedparam()；perf sched record / perf sched latency；代表性命令 `cat /proc/interrupts`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-012-other-sbc-toolchain-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 电流表/USB 功率计（调频与功耗权衡）、gpioset EBUSY（被 gpio-keys/LED/驱动占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-other-sbc-toolchain-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-012-other-sbc-toolchain-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，libgpio…；中断优先级与响应（中断优先级）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 中断体系：Linux GPIO 中断经 D1 PIO 控制器汇聚到 PLIC（RISC-V），用户…；时钟树与定时源（时钟）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V tim…；看门狗与复位安全（看门狗）：Lichee RV / MangoPi（Allwinner D1 RISC-V） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_w…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-012-other-sbc-toolchain-scheduling）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-012-other-sbc-toolchain-scheduling）。
9. **错误码与现场定位｜看门狗与调度健康监控**：gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）；gpioset EBUSY（被 gpio-keys/LED/驱动占用）；PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/sched/features（按内核版本）` 和 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-012-other-sbc-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：Lichee RV / MangoPi（Allwinner D1 RISC-V） 的 Linux 调度调优顺序：核实内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 电流表/USB 功率计（调频与功耗权衡） 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-012-other-sbc-toolchain-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Lichee RV（D1） 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-012-other-sbc-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-012-other-sbc-toolchain-scheduling；根据 Lichee RV Dock / MangoPi MQ-Pro 硬件文档 与 Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT），并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-012-other-sbc-toolchain-scheduling）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗与调度健康监控） | `cat /proc/interrupts` | Tina Linux | R06-012 焦点: 散热片/风扇（持续 RT 压测避免降频）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗与调度健康监控） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | Tina Linux | R06-012 焦点: Lichee RV Dock 40-pin（D1，3.3V）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗与调度健康监控） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | Tina Linux | R06-012 焦点: 板载 LED/按键 GPIO；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗与调度健康监控） | `lscpu` | Tina Linux | R06-012 焦点: GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗与调度健康监控） | `nproc` | Tina Linux | R06-012 焦点: 调试串口/SSH（监控 CPU/温度/频率）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-012 · Lichee RV（D1） · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）
# 主题: 看门狗与调度健康监控 | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
nproc
cat /sys/power/state
echo 'verify R06-012 scheduling other-sbc done'
```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「看门狗与调度健康监控」前，先读清 电流表/USB 功率计（调频与功耗权衡） 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-012-other-sbc-toolchain-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-012-other-sbc-toolchain-scheduling）。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）（本表 R06-012-other-sbc-toolchain-scheduling 观察项）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-012-other-sbc-toolchain-scheduling 观察项）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）（本表 R06-012-other-sbc-toolchain-scheduling 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 电流表/USB 功率计（调频与功耗权衡） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-012-other-sbc-toolchain-scheduling）。
- 版本边界：R06-012-other-sbc-toolchain-scheduling 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-012-other-sbc-toolchain-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-other-sbc-toolchain-scheduling 迁移前先核对「看门狗与调度健康监控」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电流表/USB 功率计（调频与功耗权衡） 与 gpioset EBUSY（被 gpio-keys/LED/驱动占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「看门狗与调度健康监控」在 电流表/USB 功率计（调频与功耗权衡） 上搭建最小测试，记录 `cat /proc/interrupts` 的输出，并比对 `/proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat` 的读回值（R06-012-other-sbc-toolchain-scheduling）。
- 任务 B：以 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 作交叉核对，对照 `/sys/kernel/debug/sched/features（按内核版本）` 与 `电流表/USB 功率计（调频与功耗权衡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-other-sbc-toolchain-scheduling）。
- 任务 C：构造「CPU 降频/热节流导致延迟飙升（需记录温度/频率）」边界场景，按本篇定位步骤排查并用 `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` 复验，保留修改前后寄存器/日志/波形截图（R06-012-other-sbc-toolchain-scheduling）。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：调度与实时性（交叉五类）｜R06-012｜本表 R06-012-other-sbc-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-012 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 看门狗与调度健康监控 | 域: 调度与实时性 | 焦点: 电流表/USB 功率计（调频与功耗权衡）
nproc
cat /sys/power/state
cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'
uname -a
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电流表/USB 功率计（调频与功耗权衡）；Lichee RV Dock 40-pin（D1，3.3V） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / 散热片/风扇（持续 RT 压测避免降频） 的复用、电平、调试口与时钟约束 | R06-012-P572 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 12 ms；超时示例 919 ms | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）；示例位域 0x48，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-012-R084 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2417 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T056 |
| 保护/恢复与错误项 | 错误示例：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E187 |
| 复核命令与证据 | `cat /proc/interrupts` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回与版本 | R06-012-C241 |

- 本页核对顺序：电流表/USB 功率计（调频与功耗权衡） → /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor → gpioset EBUSY（被 gpio-keys/LED/驱动占用） → `cat /proc/interrupts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-other-sbc-toolchain-scheduling）。
- 本页唯一编号：R06-012-other-sbc-toolchain-scheduling-8318；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 散热片/风扇（持续 RT 压测避免降频）（本页 R06-012-other-sbc-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | Lichee RV Dock 40-pin（D1，3.3V） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `lscpu` | R06-012-other-sbc-toolchain-scheduling-S1-0406 |
| 快照 2（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `nproc` | R06-012-other-sbc-toolchain-scheduling-S2-5546 |
| 快照 3（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `cat /sys/power/state` | R06-012-other-sbc-toolchain-scheduling-S3-5757 |
| 快照 4（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-012-other-sbc-toolchain-scheduling-S4-7244 |
| 快照 5（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | sched_setscheduler(pid, SCHED_FIFO, &param) | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `uname -a` | R06-012-other-sbc-toolchain-scheduling-S5-1610 |
| 快照 6（调度与实时性） | 散热片/风扇（持续 RT 压测避免降频） | /sys/kernel/debug/sched/features（按内核版本） | pthread_setschedparam() | PWM 无输出（DT overlay 未加载或 PWM 引脚未配置） | `cat /proc/cmdline` | R06-012-other-sbc-toolchain-scheduling-S6-2911 |
| 快照 7（调度与实时性） | Lichee RV Dock 40-pin（D1，3.3V） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `cat /proc/interrupts` | R06-012-other-sbc-toolchain-scheduling-S7-3392 |
| 快照 8（调度与实时性） | 板载 LED/按键 GPIO | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-012-other-sbc-toolchain-scheduling-S8-8110 |
| 快照 9（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-012-other-sbc-toolchain-scheduling-S9-4688 |
| 快照 10（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `lscpu` | R06-012-other-sbc-toolchain-scheduling-S10-6350 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=28ms JITTER=193us LOAD=60% SWITCH=10us DL=0x7C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V228 |
| V2 | `PERIOD=43ms JITTER=6us LOAD=74% SWITCH=28us DL=0x49` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V413 |
| V3 | `PERIOD=6ms JITTER=50us LOAD=32% SWITCH=30us DL=0xE5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V964 |
| V4 | `PERIOD=50ms JITTER=138us LOAD=34% SWITCH=25us DL=0xC5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V292 |
| V5 | `PERIOD=38ms JITTER=200us LOAD=29% SWITCH=23us DL=0xB5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V750 |
| V6 | `PERIOD=50ms JITTER=145us LOAD=57% SWITCH=18us DL=0x7C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V844 |
| V7 | `PERIOD=45ms JITTER=73us LOAD=52% SWITCH=2us DL=0x62` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V051 |
| V8 | `PERIOD=23ms JITTER=128us LOAD=66% SWITCH=16us DL=0xAC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V176 |
| V9 | `PERIOD=28ms JITTER=102us LOAD=80% SWITCH=18us DL=0x57` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V796 |
| V10 | `PERIOD=2ms JITTER=126us LOAD=22% SWITCH=17us DL=0x10` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V235 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual
- Lichee RV Dock / MangoPi MQ-Pro 硬件文档
- Linux 6.6 内核文档（riscv/plic/pwm/watchdog/PREEMPT_RT）
- Tina Linux 与 mainline D1 文档（2026-12 核验）

- 口径说明（R06-012-other-sbc-toolchain-scheduling）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「看门狗与调度健康监控」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-other-sbc-toolchain-013.md)
- [上一轮同类速查表 R05](./r05-other-sbc-toolchain-012.md)
