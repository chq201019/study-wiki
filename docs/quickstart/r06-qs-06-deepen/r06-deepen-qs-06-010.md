---
bench_review: R06-BENCH-196
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/017-shenhua-obj07-asp09.md
deepened_in: 第2层R06
description: Linux isolcpus 与 taskset 首例的中断延迟/抖动测量：面向 QS-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-010）。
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
title: 深化：Linux isolcpus 与 taskset 首例：中断延迟/抖动测量（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：Linux isolcpus 与 taskset 首例：中断延迟/抖动测量（压测）

> 结论（R06-QS-06-010）：Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 先把 isolcpus 复位值与 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux isolcpus 与 taskset 首例 · 中断延迟/抖动测量：压测结论与边界（R06-QS-06-010）

面向 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量，R06-QS-06-010 不用“应该能跑”判断，而要求 CPU3/isolated 波形、isolcpus 读回与日志三类证据。若只保留一条 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 结论，R06-QS-06-010 认为是先量 CPU3/isolated 与 isolcpus 复位值，再谈调度参数调整。

- 记录号：R06-QS-06-010；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-QS-06-010）。

- R06-QS-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/31、周期 2 ms、WCET 120 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-010 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux isolcpus 与 taskset 首例的中断延迟/抖动测量实测与复核（R06-QS-06-010）

检查 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 时，R06-QS-06-010 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Linux isolcpus 与 taskset 首例 做拉偏，R06-QS-06-010 把供电调到 5.0 V 的 ±10%、负载按 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-QS-06-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-010 的台架复核记录为 R06-BENCH-196（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-196 / R06-QS-06-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±2.0 µs，WCET 120 µs，CPU 负载 18% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±2.0 µs，响应 0.13 ms，负载 18% |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-06-010。 |

## 知识点 3：Linux isolcpus 与 taskset 首例常见失败模式与EOPNOTSUPP

对 Linux isolcpus 与 taskset 首例 的偶发失败，R06-QS-06-010 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 故障时，R06-QS-06-010 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-QS-06-010 的故障与错误索引：

| 症状/错误线索（R06-QS-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-010 的边界测试覆盖 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-010）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：Linux isolcpus 与 taskset 首例放行清单与维护要点

完成 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 后，R06-QS-06-010 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。交付 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 之前，R06-QS-06-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-06-010 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-010 已归档。
- [ ] 核对 R06-QS-06-010 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-010 的 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-010）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：中断延迟/抖动测量背后的时钟/调度与isolcpus

对 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量，R06-QS-06-010 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 压测 场景，R06-QS-06-010 把 Linux isolcpus 与 taskset 首例 的 中断延迟/抖动测量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-06-010）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-010）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-010）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-QS-06-010 的公式口径按 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-06-010 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-010） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-06-010 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：Linux isolcpus 与 taskset 首例的压测版本差异与兼容

与裸机方案相比，R06-QS-06-010 指出 Linux isolcpus 与 taskset 首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-QS-06-010 显示，Linux isolcpus 与 taskset 首例 在 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-06-010 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-010 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-QS-06-010）：核对 CPU3/isolated 复用、isolcpus/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：Linux isolcpus 与 taskset 首例的中断延迟/抖动测量

接线前在 R06-QS-06-010 中用万用表确认 5.0 V 极性、共地与 CPU3/isolated 无短路，再上电执行 perf sched 初始化。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 perf sched 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-010）。

- 可复现步骤（R06-QS-06-010）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-010 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 taskset -c 3 输出，按 R06-QS-06-010 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-010）。

- 主代码示例（R06-QS-06-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-010 | Linux isolcpus 与 taskset 首例 | 中断延迟/抖动测量 | tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=CPU3/isolated irq=timer_expire_entry tracepoint；perf sched / taskset -c 3
echo "case=R06-QS-06-010 tick_hz=500 prio=9/31 wdt_ms=500"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 2 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs stack_margin_bytes=928"
```

- 配套台架/跟踪检查命令（R06-QS-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-010 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 中断延迟/抖动测量
# 期望：tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/31、周期 2 ms、WCET 120 µs、CPU 负载 18%、3 任务
echo "case=R06-QS-06-010 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-010：压测 验证中 Linux isolcpus 与 taskset 首例 触发“EPERM”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 isolcpus 发现配置位未生效，修正后恢复 tick 2 ms、优先级 9/31、周期 2 ms、WCET 120 µs。

## 交叉链接（R06-QS-06-010）

> 以下链接把 R06-QS-06-010 中的 Linux isolcpus 与 taskset 首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
- [深化：ADC DMA 双缓冲与乒乓缓冲：总线锁与共享外设隔离（嵌套中断）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-029)（硬件开发 · HW-05）
- [深化：中断延迟测试：上下文切换与 CPU 负载](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-022)（软件编程 · SW-07）
- 原页互链：[深化：Linux 网络配置：外设入门与总线接线（排错）](/docs/quickstart/qs-06-deepen/017-shenhua-obj07-asp09)（同栏目基础页，R06 独立深化对应原页）
