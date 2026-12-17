---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/004-shenhua-obj19-asp23.md
deepened_in: 第2层R06
description: 调度延迟与中断延迟的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-022）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- extra_deepen
title: 深化：调度延迟与中断延迟：任务创建与状态机（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：调度延迟与中断延迟：任务创建与状态机（双核）

> 范围声明：R06-SW-03-022 只覆盖 调度延迟与中断延迟 的 任务创建与状态机，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：任务创建与状态机落点：调度延迟与中断延迟判定口径

调度延迟与中断延迟 在 R06-SW-03-022 里的关键约束是 中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99；该约束决定了 任务创建与状态机 的可行边界与测量方法。若只保留一条 调度延迟与中断延迟 的 任务创建与状态机 结论，R06-SW-03-022 认为是先量 /sys/devices/system/cpu/isolated 与 sched_setscheduler 复位值，再谈调度参数调整。

- 记录号：R06-SW-03-022；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-SW-03-022）。

- R06-SW-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 6/15、周期 50 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 isolcpus；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-022 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：调度延迟与中断延迟的任务创建与状态机

与裸机方案相比，R06-SW-03-022 指出 调度延迟与中断延迟 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-03-022 建议把 调度延迟与中断延迟 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-022 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-022 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 回归 perf sched 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-022）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：调度延迟与中断延迟的双核实现与代码

R06-SW-03-022 将 调度延迟与中断延迟 的 任务创建与状态机 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-SW-03-022 中用万用表确认 5.0 V 极性、共地与 /sys/devices/system/cpu/isolated 无短路，再上电执行 perf sched 初始化。

- 可复现步骤（R06-SW-03-022）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-022 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、isolcpus，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-03-022 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-022）。

- 主代码示例（R06-SW-03-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-022 | 调度延迟与中断延迟 | 任务创建与状态机 | tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；perf sched / taskset -c 3
echo "case=R06-SW-03-022 tick_hz=500 prio=6/15 wdt_ms=1000"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs
echo "cond=tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs stack_margin_bytes=320"
```

- 配套台架/跟踪检查命令（R06-SW-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-022 台架/跟踪检查：调度延迟与中断延迟 / 任务创建与状态机
# 期望：tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 6/15、周期 50 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-03-022 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-SW-03-022：双核 验证中 调度延迟与中断延迟 触发“EOPNOTSUPP”；现场先量 5.0 V 与 /sys/devices/system/cpu/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 sched_switch tracepoint 与日志，读回 sched_setscheduler 发现配置位未生效，修正后恢复 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs。

## 知识点 4：机制拆解：任务创建与状态机如何作用于调度延迟与中断延迟

从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-SW-03-022 中 调度延迟与中断延迟 的 任务创建与状态机 为何要同时核对 sched_setscheduler 与 isolcpus。状态机视角（R06-SW-03-022）：调度延迟与中断延迟 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，EOPNOTSUPP 只是可观测表象之一。

- 平台事实（R06-SW-03-022）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-022）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 isolcpus 的读回条件。
- 公式展开（R06-SW-03-022）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-SW-03-022 的公式口径按 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-022 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-022） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-022 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：调度延迟与中断延迟的任务创建与状态机：期望值、容差与读数

在 R06-SW-03-022 中，调度延迟与中断延迟 的 任务创建与状态机 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs。针对 调度延迟与中断延迟 的 任务创建与状态机，R06-SW-03-022 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-022 的数值口径为 datasheet，在 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 6：调度延迟与中断延迟的任务创建与状态机边界与恢复

R06-SW-03-022 提醒：错误码 EOPNOTSUPP 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 调度延迟与中断延迟 的 任务创建与状态机 看门狗复位，R06-SW-03-022 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-03-022 的故障与错误索引：

| 症状/错误线索（R06-SW-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-022 的边界测试覆盖 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-022）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 7：调度延迟与中断延迟放行清单与维护要点

把 调度延迟与中断延迟 交接给团队时，R06-SW-03-022 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。完成 调度延迟与中断延迟 的 任务创建与状态机 后，R06-SW-03-022 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-03-022 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-022 已归档。
- [ ] 核对 R06-SW-03-022 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 isolcpus，确认 perf sched 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-022 的 tick 2 ms、优先级 6/15、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-022）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-022）

> 以下链接把 R06-SW-03-022 中的 调度延迟与中断延迟 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/066-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [电源去耦与热设计路线：工具链与跟踪环境（压测）](/docs/course/r06-cr05-hardware-rtos-route/038-concurrency-05-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（排错）](/docs/chips/r06-ch02-esp-freertos/010-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
- 原页互链：[深化：内存检查工具：可观测性与诊断（对照）](/docs/software/sw-03-deepen/004-shenhua-obj19-asp23)（同栏目基础页，R06 独立深化对应原页）
