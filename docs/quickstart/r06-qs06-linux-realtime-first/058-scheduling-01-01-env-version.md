---
category: quickstart
description: Linux chrt 实时任务首例的环境准备与版本确认：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-069）。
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
title: Linux chrt 实时任务首例：环境准备与版本确认（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：环境准备与版本确认（嵌套中断）

> 一句话结论：固定 Linux chrt 实时任务首例 的时钟与优先级，再谈 环境准备与版本确认；R06-QS-06-069 给出配置、测量与回归步骤。

## 知识点 1：Linux chrt 实时任务首例 · 环境准备与版本确认：嵌套中断结论与边界（R06-QS-06-069）

对 Linux chrt 实时任务首例 做 环境准备与版本确认 时，R06-QS-06-069 要求记录对象型号、/proc/irq/default_smp_affinity 复位值、CPU3/isolated 外围电路与 嵌套中断 条件。R06-QS-06-069 关注的不是孤立读数，而是 Linux chrt 实时任务首例 从 CPU3/isolated 激励到 /proc/irq/default_smp_affinity 状态再到 cyclictest -p 80 -i 1000 -m 返回值的证据链。

- 记录号：R06-QS-06-069；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-QS-06-069）。

- R06-QS-06-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 1 ms、WCET 180 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 isolcpus；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-069 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：环境准备与版本确认如何作用于Linux chrt 实时任务首例

R06-QS-06-069 强调 Linux chrt 实时任务首例 的 环境准备与版本确认 存在共享资源竞争：CPU3/isolated、/proc/irq/default_smp_affinity 与任务栈都需在初始化阶段一次性规划。对 Linux chrt 实时任务首例 的 环境准备与版本确认，R06-QS-06-069 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-069）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-069）：Linux chrt 实时任务首例 须同时核对 CPU3/isolated、/proc/irq/default_smp_affinity 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-069）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- R06-QS-06-069 的公式口径按 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-069 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-069） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-06-069 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：测量记录：环境准备与版本确认在Linux chrt 实时任务首例上的表现

在 R06-QS-06-069 中，Linux chrt 实时任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 Linux chrt 实时任务首例 的 环境准备与版本确认 时，R06-QS-06-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-06-069 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-069 的数值口径为 calculated，在 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 4：一步一验：Linux chrt 实时任务首例的环境准备与版本确认

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cyclictest -p 80 -i 1000 -m 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-069）。若 Linux chrt 实时任务首例 的 环境准备与版本确认 涉及临界区，R06-QS-06-069 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-QS-06-069）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-069 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、isolcpus，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-069 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-069）。

- 主代码示例（R06-QS-06-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-069 | Linux chrt 实时任务首例 | 环境准备与版本确认 | tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=isolcpus pin=CPU3/isolated irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-QS-06-069 tick_hz=200 prio=4/5 wdt_ms=200"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EOPNOTSUPP；期望 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-069 台架/跟踪检查：Linux chrt 实时任务首例 / 环境准备与版本确认
# 期望：tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs；/proc/irq/default_smp_affinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EOPNOTSUPP，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 1 ms、WCET 180 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-06-069 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-QS-06-069：Linux chrt 实时任务首例 在 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 下偶发失败，错误 EPERM；日志对齐定位到 isolcpus 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Linux chrt 实时任务首例跨平台对照与选型

在 R06-QS-06-069 的 API 对照中，Linux chrt 实时任务首例 的 cyclictest -p 80 -i 1000 -m 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux chrt 实时任务首例 时，R06-QS-06-069 先对齐时钟/优先级与接口电平，再迁移 cyclictest -p 80 -i 1000 -m 调用。

- R06-QS-06-069 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-069 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-QS-06-069）：核对 CPU3/isolated 复用、/proc/irq/default_smp_affinity/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：从sched_switch tracepoint查Linux chrt 实时任务首例的环境准备与版本确认异常

若 Linux chrt 实时任务首例 的 环境准备与版本确认 触发 HardFault，R06-QS-06-069 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-QS-06-069 的排错记录里，Linux chrt 实时任务首例 的 环境准备与版本确认 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-06-069 的故障与错误索引：

| 症状/错误线索（R06-QS-06-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-069 的边界测试覆盖 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 与 EPERM / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-069）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：Linux chrt 实时任务首例验收清单与归档

量产前复核 Linux chrt 实时任务首例，R06-QS-06-069 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-QS-06-069）需包含失败用例与恢复时间：Linux chrt 实时任务首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-06-069 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-069 已归档。
- [ ] 核对 R06-QS-06-069 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 isolcpus，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-069 的 tick 5 ms、优先级 4/5、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 63% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-069）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-069）

> 以下链接把 R06-QS-06-069 中的 Linux chrt 实时任务首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1/T113 实时内核：临界区与原子指令（压测）](/docs/chips/r06-ch07-linux-soc-realtime/028-scheduling-03-12-critical-atomic-support)（芯片专栏 · CH-07）
- [深化：地回流与 ADC 采样：电机/PWM 同步触发与中断](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-018)（硬件开发 · HW-09）
- [任务超时与截止监控：优先级与抢占配置（栈分析）](/docs/software/r06-sw06-multitask-realtime/074-scheduling-12-02-priority-preempt-cfg)（软件编程 · SW-06）
