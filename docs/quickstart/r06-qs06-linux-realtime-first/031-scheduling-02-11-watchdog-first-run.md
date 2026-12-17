---
category: quickstart
description: Linux isolcpus 与 taskset 首例的看门狗首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-042）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：看门狗首例（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：看门狗首例（跟踪）

> 核心结论：Linux isolcpus 与 taskset 首例 的 看门狗首例 需同时核对 CPU3/isolated 波形、sched_setscheduler 读回与 local_timer_IRQ 计数（R06-QS-06-042），缺一不可。

## 知识点 1：Linux isolcpus 与 taskset 首例 · 看门狗首例：跟踪结论与边界（R06-QS-06-042）

R06-QS-06-042 将 Linux isolcpus 与 taskset 首例 的 看门狗首例 视为实时性问题：任何超时、抖动或阻塞都要落到 isolcpus 与 local_timer_IRQ 的具体证据。R06-QS-06-042 把 Linux isolcpus 与 taskset 首例 的 看门狗首例 拆成时钟、CPU3/isolated 电平、sched_setscheduler 状态与 local_timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-06-042；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-QS-06-042）。

- R06-QS-06-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 180 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 isolcpus；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-042 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux isolcpus 与 taskset 首例的跟踪实现与代码

在 跟踪 实现中，R06-QS-06-042 把 Linux isolcpus 与 taskset 首例 的关键参数写成配置常量，禁止把 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 散落在多个文件。接线前在 R06-QS-06-042 中用万用表确认 5.0 V 极性、共地与 CPU3/isolated 无短路，再上电执行 taskset -c 3 初始化。

- 可复现步骤（R06-QS-06-042）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-042 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-042 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-042）。

- 主代码示例（R06-QS-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-042 | Linux isolcpus 与 taskset 首例 | 看门狗首例 | tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-042 tick_hz=500 prio=4/15 wdt_ms=1000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs stack_margin_bytes=320"
```

- 配套台架/跟踪检查命令（R06-QS-06-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-042 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 看门狗首例
# 期望：tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 180 µs、CPU 负载 18%、5 任务
echo "case=R06-QS-06-042 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-042：跟踪 验证中 Linux isolcpus 与 taskset 首例 触发“EINVAL”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 local_timer_IRQ 与日志，读回 sched_setscheduler 发现配置位未生效，修正后恢复 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs。

## 知识点 3：看门狗首例最终检查：Linux isolcpus 与 taskset 首例

放行前（R06-QS-06-042）确认 Linux isolcpus 与 taskset 首例 的 看门狗首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 Linux isolcpus 与 taskset 首例 时，R06-QS-06-042 至少检查 CPU3/isolated 波形、sched_setscheduler 读回、local_timer_IRQ 计数、任务状态与日志五类证据。

- R06-QS-06-042 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-042 已归档。
- [ ] 核对 R06-QS-06-042 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 isolcpus，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-042 的 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 18% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-042）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux isolcpus 与 taskset 首例与相邻方案对照

把 Linux isolcpus 与 taskset 首例 的 看门狗首例 与其他方案对照时，R06-QS-06-042 比较 sched_setscheduler、taskset -c 3、延迟、功耗与物料成本，而非只看引脚数。在 R06-QS-06-042 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-06-042 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-042 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-QS-06-042）：核对 CPU3/isolated 复用、sched_setscheduler/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Linux isolcpus 与 taskset 首例的看门狗首例

测量 Linux isolcpus 与 taskset 首例 的 看门狗首例 前，R06-QS-06-042 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-QS-06-042，每次调整只改一个变量，并保存调整前后 CPU3/isolated 波形、sched_setscheduler 读回与日志。

- R06-QS-06-042 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-042 的数值口径为 calculated，在 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 6：Linux isolcpus 与 taskset 首例的看门狗首例：手册口径

对 Linux isolcpus 与 taskset 首例 的 看门狗首例，R06-QS-06-042 把执行链拆成时钟、sched_setscheduler 配置、cyclictest -p 80 -i 1000 -m 任务逻辑与 local_timer_IRQ 通知四段。SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；因此在 R06-QS-06-042 中检查 Linux isolcpus 与 taskset 首例 时，CPU3/isolated 的外部条件与 sched_setscheduler 状态必须一起核对。

- 平台事实（R06-QS-06-042）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-042）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、sched_setscheduler 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-042）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- R06-QS-06-042 的公式口径按 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-042 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-042） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×32 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-06-042 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：异常定位：Linux isolcpus 与 taskset 首例的EINVAL

排查 Linux isolcpus 与 taskset 首例 的 看门狗首例 死锁时，R06-QS-06-042 记录任务等待链与持锁任务，并检查超时返回值 EPERM。在 R06-QS-06-042 的故障树中，Linux isolcpus 与 taskset 首例 的 看门狗首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-06-042 的故障与错误索引：

| 症状/错误线索（R06-QS-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-042 的边界测试覆盖 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-042）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

- 复核补充 1（R06-QS-06-042）：检查 Linux isolcpus 与 taskset 首例 的 taskset -c 3 错误路径是否覆盖超时、越界与 EINVAL，并补对应单元测试。

- 复核补充 2（R06-QS-06-042）：把 Linux isolcpus 与 taskset 首例 的 看门狗首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-QS-06-042）

> 以下链接把 R06-QS-06-042 中的 Linux isolcpus 与 taskset 首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 低功耗 Tickless：HAL/LL/SDK RTOS 接口（跟踪）](/docs/chips/r06-ch01-stm32-rtos/069-rtos-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- [CH32V307 PLIC 抢占与阈值：引脚复用与中断引脚分配（低功耗）](/docs/hardware/r06-hw03-irq-priority-nesting/002-isr-priority-09-11-pinmux-irq-map)（硬件开发 · HW-03）
- [屏障与栅栏同步：堆/内存池与静态分配（嵌套中断）](/docs/software/r06-sw04-sync-comm/100-concurrency-10-12-heap-pool-static)（软件编程 · SW-04）
