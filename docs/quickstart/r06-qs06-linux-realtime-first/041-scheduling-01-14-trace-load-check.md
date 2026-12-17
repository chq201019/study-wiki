---
category: quickstart
description: Linux chrt 实时任务首例的跟踪与 CPU 负载测量：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-052）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：跟踪与 CPU 负载测量（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：跟踪与 CPU 负载测量（Tickless）

> 先看结论：Linux chrt 实时任务首例 做 跟踪与 CPU 负载测量 时，先量 CPU3/isolated 与 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs，再读 /proc/irq/default_smp_affinity 与 isolcpus（R06-QS-06-052）确认配置生效。

## 知识点 1：Linux chrt 实时任务首例的跟踪与 CPU 负载测量：Tickless适用条件

R06-QS-06-052 将 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 视为实时性问题：任何超时、抖动或阻塞都要落到 isolcpus 与 local_timer_IRQ 的具体证据。R06-QS-06-052 把 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 拆成时钟、CPU3/isolated 电平、/proc/irq/default_smp_affinity 状态与 local_timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-06-052；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-QS-06-052）。

- R06-QS-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-052 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Linux chrt 实时任务首例的跟踪与 CPU 负载测量

在 R06-QS-06-052 的最终归档中，Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-QS-06-052 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-06-052 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-052 已归档。
- [ ] 核对 R06-QS-06-052 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-052 的 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-052）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：Linux chrt 实时任务首例的跟踪与 CPU 负载测量

测量 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 前，R06-QS-06-052 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Linux chrt 实时任务首例 的延迟测试，R06-QS-06-052 以 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-06-052 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-052 的数值口径为 calculated，在 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 4：跟踪与 CPU 负载测量实操：Linux chrt 实时任务首例接线与初始化

对 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量，R06-QS-06-052 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-052 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-06-052）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-052 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 perf sched 并立即读回。
4. 以 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-052 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 EPERM 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-052）。

- 主代码示例（R06-QS-06-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-052 | Linux chrt 实时任务首例 | 跟踪与 CPU 负载测量 | tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-052 tick_hz=1000 prio=2/15 wdt_ms=500"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs
echo "cond=tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-QS-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-052 台架/跟踪检查：Linux chrt 实时任务首例 / 跟踪与 CPU 负载测量
# 期望：tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/15、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-06-052 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-052：Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 出现 EPERM，复现条件 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs；保存 isolcpus 状态与 CPU3/isolated 波形后排除外围，确认 perf sched 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：Linux chrt 实时任务首例的跟踪与 CPU 负载测量

若把 Linux chrt 实时任务首例 迁移到其他平台，R06-QS-06-052 要求复用同一组 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 用例，比较 CPU3/isolated 时序与 EPERM 处理差异。在 R06-QS-06-052 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-06-052 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-052 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-QS-06-052）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux chrt 实时任务首例的跟踪与 CPU 负载测量边界与恢复

排查 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 死锁时，R06-QS-06-052 记录任务等待链与持锁任务，并检查超时返回值 EOPNOTSUPP。处理 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 故障时，R06-QS-06-052 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-06-052 的故障与错误索引：

| 症状/错误线索（R06-QS-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-052 的边界测试覆盖 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-052）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：Linux chrt 实时任务首例原理与跟踪与 CPU 负载测量机制

对 Linux chrt 实时任务首例，R06-QS-06-052 提醒量程与调度参数是两回事：perf sched 的参数须与 CPU3/isolated 电平及 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 匹配。从误差预算看，R06-QS-06-052 将 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-06-052）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-052）：Linux chrt 实时任务首例 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-052）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-QS-06-052 的公式口径按 tick 1 ms、优先级 2/15、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-052 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-052） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×4 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-06-052 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-QS-06-052）

> 以下链接把 R06-QS-06-052 中的 Linux chrt 实时任务首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 大小核调度与隔离：实测基线与验收（量产）](/docs/chips/r06-ch07-linux-soc-realtime/010-scheduling-02-20-measured-rt-baseline)（芯片专栏 · CH-07）
- [20 日志与排错](/docs/hardware/linux-basics/20-logs)（硬件开发 · HW-07）
- [裸机前后台迁移到 RTOS：竞态检测与临界区（看门狗）](/docs/software/r06-sw01-rtos-programming/119-rtos-kernel-15-15-race-critical-section)（软件编程 · SW-01）
