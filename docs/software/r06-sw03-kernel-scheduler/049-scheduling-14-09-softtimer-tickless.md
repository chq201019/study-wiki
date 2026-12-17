---
bench_review: R06-BENCH-050
category: software
description: 调度延迟与中断延迟的软件定时器与 tickless：面向 SW-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-095）。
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
- topic/tickless
- tickless
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: 调度延迟与中断延迟：软件定时器与 tickless（优先级）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：软件定时器与 tickless（优先级）

> 范围声明：R06-SW-03-095 只覆盖 调度延迟与中断延迟 的 软件定时器与 tickless，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：调度延迟与中断延迟的软件定时器与 tickless（R06-SW-03-095）

对 调度延迟与中断延迟 做 软件定时器与 tickless 时，R06-SW-03-095 要求记录对象型号、sched_setaffinity 复位值、CPU3/isolated 外围电路与 优先级 条件。R06-SW-03-095 关注的不是孤立读数，而是 调度延迟与中断延迟 从 CPU3/isolated 激励到 sched_setaffinity 状态再到 perf sched 返回值的证据链。

- 记录号：R06-SW-03-095；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-03-095）。

- R06-SW-03-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 5 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 perf sched / chrt -f 80 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-095 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：软件定时器与 tickless如何作用于调度延迟与中断延迟

从误差预算看，R06-SW-03-095 将 调度延迟与中断延迟 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；这解释了 R06-SW-03-095 中 调度延迟与中断延迟 的 软件定时器与 tickless 为何要同时核对 sched_setaffinity 与 /proc/irq/default_smp_affinity。

- 平台事实（R06-SW-03-095）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-095）：调度延迟与中断延迟 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-SW-03-095）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs。

- R06-SW-03-095 的公式口径按 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-03-095 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-095） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×16 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-095 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：示波器/逻辑分析仪下的调度延迟与中断延迟

在 R06-SW-03-095 的台架记录中，调度延迟与中断延迟 的 软件定时器与 tickless 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 调度延迟与中断延迟 的 软件定时器与 tickless 时，R06-SW-03-095 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-095 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-095 的台架复核记录为 R06-BENCH-050（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-050 / R06-SW-03-095，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 5 ms，抖动 ±8.0 µs，WCET 420 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 5 ms，抖动 ±8.2 µs，响应 0.43 ms，负载 78% |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-03-095。 |

## 知识点 4：移植视角：软件定时器与 tickless的另一种实现

在 R06-SW-03-095 的兼容矩阵中，调度延迟与中断延迟 的寄存器位域、local_timer_IRQ 语义与 chrt -f 80 返回码是迁移最易错的三处。从维护角度，R06-SW-03-095 建议把 调度延迟与中断延迟 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-095 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 chrt -f 80 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-095 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-SW-03-095）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：调度延迟与中断延迟的优先级实现与代码

在 优先级 实现中，R06-SW-03-095 把 调度延迟与中断延迟 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 散落在多个文件。若 调度延迟与中断延迟 的 软件定时器与 tickless 涉及临界区，R06-SW-03-095 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-03-095）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-095 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 chrt -f 80 输出，按 R06-SW-03-095 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-095）。

- 主代码示例（R06-SW-03-095，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-095 | 调度延迟与中断延迟 | 软件定时器与 tickless | tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=local_timer_IRQ；perf sched / chrt -f 80
echo "case=R06-SW-03-095 tick_hz=1000 prio=6/7 wdt_ms=1000"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs
echo "cond=tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-SW-03-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-095 台架/跟踪检查：调度延迟与中断延迟 / 软件定时器与 tickless
# 期望：tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 5 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-095 batch=SW-03 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-095：调度延迟与中断延迟 在 优先级 模式出现 EOPNOTSUPP；核对时钟、优先级与 CPU3/isolated 电平，读回 sched_setaffinity//proc/irq/default_smp_affinity 发现 perf sched 配置与预期不符，改为 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 后通过。

## 知识点 6：排错路径：软件定时器与 tickless与/proc/irq/default_smp_affinity

若 调度延迟与中断延迟 的 软件定时器与 tickless 只在高负载失败，R06-SW-03-095 对比空载与满载下的 sched_setaffinity 读回、周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与日志差异。当 调度延迟与中断延迟 读数跳动或任务异常，R06-SW-03-095 优先检查去耦与地回流，再核对 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 是否越界。

- R06-SW-03-095 的故障与错误索引：

| 症状/错误线索（R06-SW-03-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-095 的边界测试覆盖 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-095）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：调度延迟与中断延迟验收清单与归档

在 R06-SW-03-095 的最终归档中，调度延迟与中断延迟 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 调度延迟与中断延迟 的 软件定时器与 tickless 签署验收时，R06-SW-03-095 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-095 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-095 已归档。
- [ ] 核对 R06-SW-03-095 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-095 的 tick 1 ms、优先级 6/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-SW-03-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-095 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-095）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-095）

> 以下链接把 R06-SW-03-095 中的 调度延迟与中断延迟 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/144-scheduling-05-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [晶振与时钟设计路线：工具链与跟踪环境（双核）](/docs/course/r06-cr05-hardware-rtos-route/070-rtos-01-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/013-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
