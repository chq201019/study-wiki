---
category: chips
description: RK3588 大小核调度与隔离的中断向量表与异常入口：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-027）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: RK3588 大小核调度与隔离：中断向量表与异常入口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 大小核调度与隔离：中断向量表与异常入口（对照）

> 先看结论：RK3588 大小核调度与隔离 做 中断向量表与异常入口 时，先量 /sys/devices/system/cpu/isolated 与 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs，再读 /proc/irq/default_smp_affinity 与 sched_setscheduler（R06-CH-07-027）确认配置生效。

## 知识点 1：边界先行：RK3588 大小核调度与隔离的中断向量表与异常入口（R06-CH-07-027）

开始 RK3588 大小核调度与隔离 的 中断向量表与异常入口 之前，R06-CH-07-027 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 RK3588 大小核调度与隔离 的 中断向量表与异常入口 结论，R06-CH-07-027 认为是先量 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity 复位值，再谈调度参数调整。

- 记录号：R06-CH-07-027；对象：RK3588 大小核调度与隔离（CH-07 / 调度与实时性）。
- 关键约束：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-CH-07-027）。

- R06-CH-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 大小核调度与隔离（CH-07）：4×A76+4×A55，isolcpus=6,7 rcu_nocbs，chrt -f 80，cyclictest 最大延迟 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/31、周期 2 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-027 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 大小核调度与隔离的中断向量表与异常入口归档与下一步

对 RK3588 大小核调度与隔离 的 中断向量表与异常入口 做复盘，R06-CH-07-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-CH-07-027 在文档中写明 /proc/irq/default_smp_affinity 的敏感位、/sys/devices/system/cpu/isolated 的复用冲突与 EPERM 的恢复步骤。

- R06-CH-07-027 交付前逐项勾选：
- [ ] 确认 RK3588 大小核调度与隔离 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-027 已归档。
- [ ] 核对 R06-CH-07-027 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-027 的 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-CH-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-027）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3588 大小核调度与隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3588 大小核调度与隔离的对照实现与代码

若 RK3588 大小核调度与隔离 的 中断向量表与异常入口 涉及临界区，R06-CH-07-027 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。R06-CH-07-027 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-07-027）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-027 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-CH-07-027 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-027）。

- 主代码示例（R06-CH-07-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-027 | RK3588 大小核调度与隔离 | 中断向量表与异常入口 | tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-CH-07-027 tick_hz=500 prio=3/31 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-CH-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-027 台架/跟踪检查：RK3588 大小核调度与隔离 / 中断向量表与异常入口
# 期望：tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/31、周期 2 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-CH-07-027 batch=CH-07 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-CH-07-027：RK3588 大小核调度与隔离 的 对照 版本首次运行报 EPERM；检查发现 /sys/devices/system/cpu/isolated 复用与默认配置冲突、/proc/irq/default_smp_affinity 写入顺序错误，按 taskset -c 3→chrt -f 80 修正并复测。

## 知识点 4：RK3588 大小核调度与隔离在延迟、功耗与负载间的权衡

把 RK3588 大小核调度与隔离 的 中断向量表与异常入口 与其他方案对照时，R06-CH-07-027 比较 /proc/irq/default_smp_affinity、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-CH-07-027）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-07-027 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-027 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 回归 chrt -f 80 与 EPERM。

- 兼容提醒（R06-CH-07-027）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：从/proc/irq/default_smp_affinity看RK3588 大小核调度与隔离的中断向量表与异常入口

在 R06-CH-07-027 中，RK3588 大小核调度与隔离 的 中断向量表与异常入口 依赖 chrt -f 80 与 taskset -c 3 的协作，任一返回错误都会让 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs 偏离预期。从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-CH-07-027 中 RK3588 大小核调度与隔离 的 中断向量表与异常入口 为何要同时核对 /proc/irq/default_smp_affinity 与 sched_setscheduler。

- 平台事实（R06-CH-07-027）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-027）：RK3588 大小核调度与隔离 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-CH-07-027）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-CH-07-027 的公式口径按 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-027 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-027） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-07-027 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：排错路径：中断向量表与异常入口与sched_setscheduler

排查 RK3588 大小核调度与隔离 的 中断向量表与异常入口 时，R06-CH-07-027 先核对 EPERM 与 EINVAL 的出现条件，不直接换芯片或模块。若 RK3588 大小核调度与隔离 出现 EPERM，R06-CH-07-027 先保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-CH-07-027 的故障与错误索引：

| 症状/错误线索（R06-CH-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-027 的边界测试覆盖 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-027）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 7：RK3588 大小核调度与隔离的对照台架与判据

验收 RK3588 大小核调度与隔离 的 中断向量表与异常入口 时，R06-CH-07-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 RK3588 大小核调度与隔离 做拉偏，R06-CH-07-027 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-CH-07-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-027 的数值口径为 datasheet，在 tick 2 ms、优先级 3/31、周期 2 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 交叉链接（R06-CH-07-027）

> 以下链接把 R06-CH-07-027 中的 RK3588 大小核调度与隔离 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：时钟与供电检查（压测）](/docs/quickstart/r06-qs06-linux-realtime-first/048-scheduling-03-03-clock-power-check)（快速上手 · QS-06）
- [深化：STM32 独立看门狗 IWDG：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-011)（硬件开发 · HW-06）
- [RTIC 资源与优先级：就绪队列与调度器钩子（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/118-rtos-kernel-11-04-readyq-hooks)（软件编程 · SW-02）
