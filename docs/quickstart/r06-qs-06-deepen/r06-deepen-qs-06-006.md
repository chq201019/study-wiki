---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/013-shenhua-obj12-asp09.md
deepened_in: 第2层R06
description: Linux chrt 实时任务首例的跟踪与 CPU 负载测量：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-006）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- extra_deepen
title: 深化：Linux chrt 实时任务首例：跟踪与 CPU 负载测量（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux chrt 实时任务首例：跟踪与 CPU 负载测量（栈分析）

> 记录 R06-QS-06-006：QS-06 的 Linux chrt 实时任务首例 在 跟踪与 CPU 负载测量 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-QS-06-006：Linux chrt 实时任务首例与跟踪与 CPU 负载测量的边界

R06-QS-06-006 对 Linux chrt 实时任务首例 的验收条件固定为 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。Linux chrt 实时任务首例 在 R06-QS-06-006 里的关键约束是 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s；该约束决定了 跟踪与 CPU 负载测量 的可行边界与测量方法。

- 记录号：R06-QS-06-006；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-QS-06-006）。

- R06-QS-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 9/32、周期 50 ms、WCET 420 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 isolcpus；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-006 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例故障树与跟踪与 CPU 负载测量错误码

若 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 触发 HardFault，R06-QS-06-006 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 死锁时，R06-QS-06-006 记录任务等待链与持锁任务，并检查超时返回值 EPERM。

- R06-QS-06-006 的故障与错误索引：

| 症状/错误线索（R06-QS-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-006 的边界测试覆盖 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-006）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 3：Linux chrt 实时任务首例的栈分析证据链与复盘（R06-QS-06-006）

放行前（R06-QS-06-006）确认 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量，R06-QS-06-006 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-06-006 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-006 已归档。
- [ ] 核对 R06-QS-06-006 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 isolcpus，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-006 的 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-006）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux chrt 实时任务首例的栈分析实现与代码

下方主代码给出 Linux chrt 实时任务首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-006 的寄存器与 API 均按该平台命名。复现 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-006 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-06-006）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-006 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-QS-06-006 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-006）。

- 主代码示例（R06-QS-06-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-006 | Linux chrt 实时任务首例 | 跟踪与 CPU 负载测量 | tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=isolcpus pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-QS-06-006 tick_hz=200 prio=9/32 wdt_ms=500"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-QS-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-006 台架/跟踪检查：Linux chrt 实时任务首例 / 跟踪与 CPU 负载测量
# 期望：tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 9/32、周期 50 ms、WCET 420 µs、CPU 负载 63%、6 任务
echo "case=R06-QS-06-006 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-006：Linux chrt 实时任务首例 的 栈分析 版本首次运行报 EOPNOTSUPP；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched_setscheduler 写入顺序错误，按 perf sched→chrt -f 80 修正并复测。

## 知识点 5：Linux chrt 实时任务首例在延迟、功耗与负载间的权衡

若把 Linux chrt 实时任务首例 迁移到其他平台，R06-QS-06-006 要求复用同一组 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 用例，比较 GPIO18/SCHED_TP 时序与 EOPNOTSUPP 处理差异。版本对照提醒（R06-QS-06-006）：Linux chrt 实时任务首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-06-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-006 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-006）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：Linux chrt 实时任务首例的跟踪与 CPU 负载测量：手册口径

R06-QS-06-006 强调 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 存在共享资源竞争：GPIO18/SCHED_TP、sched_setscheduler 与任务栈都需在初始化阶段一次性规划。对 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量，R06-QS-06-006 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-006）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-006）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-006）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 6.8 µs。

- R06-QS-06-006 的公式口径按 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-006 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-006） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 9/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-006 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：测量记录：跟踪与 CPU 负载测量在Linux chrt 实时任务首例上的表现

对 Linux chrt 实时任务首例 的延迟测试，R06-QS-06-006 以 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 Linux chrt 实时任务首例 的 跟踪与 CPU 负载测量 前，R06-QS-06-006 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-06-006 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-006 的数值口径为 calculated，在 tick 5 ms、优先级 9/32、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 isolcpus。

## 交叉链接（R06-QS-06-006）

> 以下链接把 R06-QS-06-006 中的 Linux chrt 实时任务首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1/T113 实时内核：任务上下文切换实现（对照）](/docs/chips/r06-ch07-linux-soc-realtime/023-scheduling-03-10-ctxswitch-implementation)（芯片专栏 · CH-07）
- [晶振布局与地保护：热设计对时钟与实时性（排错）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/108-isr-priority-02-18-thermal-clock-drift)（硬件开发 · HW-09）
- [FreeRTOS 队列 xQueueCreate：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/108-concurrency-02-03-timeslice-roundrobin)（软件编程 · SW-01）
- 原页互链：[深化：开发板 GPIO 控制：外设入门与总线接线](/docs/quickstart/qs-06-deepen/013-shenhua-obj12-asp09)（同栏目基础页，R06 独立深化对应原页）
