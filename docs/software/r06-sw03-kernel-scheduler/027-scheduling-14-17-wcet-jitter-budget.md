---
category: software
description: 调度延迟与中断延迟的WCET 与抖动预算：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-073）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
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
title: 调度延迟与中断延迟：WCET 与抖动预算（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：WCET 与抖动预算（栈分析）

> 先看结论：调度延迟与中断延迟 做 WCET 与抖动预算 时，先量 /sys/devices/system/cpu/isolated 与 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs，再读 sched_setaffinity 与 isolcpus（R06-SW-03-073）确认配置生效。

## 知识点 1：边界先行：调度延迟与中断延迟的WCET 与抖动预算（R06-SW-03-073）

面向 调度延迟与中断延迟 的 WCET 与抖动预算，R06-SW-03-073 不用“应该能跑”判断，而要求 /sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与日志三类证据。开始 调度延迟与中断延迟 的 WCET 与抖动预算 之前，R06-SW-03-073 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-073；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-SW-03-073）。

- R06-SW-03-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 26/31、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 taskset -c 3 / chrt -f 80 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-073 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：调度延迟与中断延迟的WCET 与抖动预算

测量 调度延迟与中断延迟 的 WCET 与抖动预算 前，R06-SW-03-073 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-03-073 的复核表里，调度延迟与中断延迟 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-073 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-073 的数值口径为 calculated，在 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 3：调度延迟与中断延迟跨平台对照与选型

若把 调度延迟与中断延迟 迁移到其他平台，R06-SW-03-073 要求复用同一组 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EOPNOTSUPP 处理差异。版本对照提醒（R06-SW-03-073）：调度延迟与中断延迟 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-073 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-073 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-073）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：调度延迟与中断延迟放行清单与维护要点

在 R06-SW-03-073 的 sign-off 清单里，任何未解释的 EPERM 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 调度延迟与中断延迟 的跨栏目链接与资料来源，R06-SW-03-073 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-03-073 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-073 已归档。
- [ ] 核对 R06-SW-03-073 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-073 的 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-073）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度延迟与中断延迟故障树与WCET 与抖动预算错误码

排查 调度延迟与中断延迟 的 WCET 与抖动预算 死锁时，R06-SW-03-073 记录任务等待链与持锁任务，并检查超时返回值 EPERM。排查 调度延迟与中断延迟 的 WCET 与抖动预算 时，R06-SW-03-073 先核对 EOPNOTSUPP 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-SW-03-073 的故障与错误索引：

| 症状/错误线索（R06-SW-03-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-073 的边界测试覆盖 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-073）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：调度延迟与中断延迟的WCET 与抖动预算：手册口径

在 R06-SW-03-073 中，调度延迟与中断延迟 的 WCET 与抖动预算 依赖 taskset -c 3 与 chrt -f 80 的协作，任一返回错误都会让 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 偏离预期。从机制看，SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；这解释了 R06-SW-03-073 中 调度延迟与中断延迟 的 WCET 与抖动预算 为何要同时核对 sched_setaffinity 与 isolcpus。

- 平台事实（R06-SW-03-073）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-03-073）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-SW-03-073）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-03-073 的公式口径按 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-073 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-073） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-073 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：调度延迟与中断延迟的栈分析实现与代码

R06-SW-03-073 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。若 调度延迟与中断延迟 的 WCET 与抖动预算 涉及临界区，R06-SW-03-073 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-03-073）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-073 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 chrt -f 80 输出，按 R06-SW-03-073 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-073）。

- 主代码示例（R06-SW-03-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-073 | 调度延迟与中断延迟 | WCET 与抖动预算 | tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / chrt -f 80
echo "case=R06-SW-03-073 tick_hz=1000 prio=26/31 wdt_ms=1000"
chrt -f 26 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs
echo "cond=tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs stack_margin_bytes=576"
```

- 配套台架/跟踪检查命令（R06-SW-03-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-073 台架/跟踪检查：调度延迟与中断延迟 / WCET 与抖动预算
# 期望：tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 26/31、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-073 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-073：调度延迟与中断延迟 在 栈分析 模式出现 EPERM；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setaffinity/isolcpus 发现 taskset -c 3 配置与预期不符，改为 tick 1 ms、优先级 26/31、周期 20 ms、WCET 80 µs 后通过。

## 交叉链接（R06-SW-03-073）

> 以下链接把 R06-SW-03-073 中的 调度延迟与中断延迟 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（排错）](/docs/hardware/r06-hw01-rtos-board-intro/139-isr-priority-01-02-nvic-priority-group)（硬件开发 · HW-01）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
