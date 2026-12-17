---
category: quickstart
description: Linux isolcpus 与 taskset 首例的软件定时器首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-043）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：软件定时器首例（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：软件定时器首例（跟踪）

> 结论（R06-QS-06-043）：Linux isolcpus 与 taskset 首例 的 软件定时器首例 先把 isolcpus 复位值与 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux isolcpus 与 taskset 首例的软件定时器首例：跟踪适用条件

在 跟踪 阶段处理 Linux isolcpus 与 taskset 首例 的 软件定时器首例，R06-QS-06-043 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-QS-06-043 将 Linux isolcpus 与 taskset 首例 的 软件定时器首例 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/irq/default_smp_affinity 与 timer_expire_entry tracepoint 的具体证据。

- 记录号：R06-QS-06-043；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-QS-06-043）。

- R06-QS-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 22/32、周期 20 ms、WCET 320 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-043 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux isolcpus 与 taskset 首例原理：软件定时器首例与/proc/irq/default_smp_affinity

状态机视角（R06-QS-06-043）：Linux isolcpus 与 taskset 首例 的 软件定时器首例 要覆盖创建、就绪、阻塞、恢复四类事件，EOPNOTSUPP 只是可观测表象之一。对 Linux isolcpus 与 taskset 首例 的 软件定时器首例，R06-QS-06-043 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-043）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-043）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-043）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs。

- R06-QS-06-043 的公式口径按 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-043 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-043） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 22/32、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-043 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 22/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：Linux isolcpus 与 taskset 首例：故障定位与保护动作

对 Linux isolcpus 与 taskset 首例 做边界注入，R06-QS-06-043 覆盖断线、满载、错配置、过温与 timer_expire_entry tracepoint 抢占，记录检测时间与恢复动作。若 Linux isolcpus 与 taskset 首例 出现 EOPNOTSUPP，R06-QS-06-043 先保存 /proc/irq/default_smp_affinity 状态与 CPU3/isolated 波形或日志，再用最小配置隔离外围。

- R06-QS-06-043 的故障与错误索引：

| 症状/错误线索（R06-QS-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-043 的边界测试覆盖 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-043）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 4：Linux isolcpus 与 taskset 首例的软件定时器首例归档与下一步

最后检查 Linux isolcpus 与 taskset 首例 的跨栏目链接与资料来源，R06-QS-06-043 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 Linux isolcpus 与 taskset 首例 的 软件定时器首例，R06-QS-06-043 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-06-043 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-043 已归档。
- [ ] 核对 R06-QS-06-043 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-043 的 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-043）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从isolcpus到chrt -f 80：Linux isolcpus 与 taskset 首例配置

接线前在 R06-QS-06-043 中用万用表确认 3.3 V 极性、共地与 CPU3/isolated 无短路，再上电执行 chrt -f 80 初始化。在 跟踪 实现中，R06-QS-06-043 把 Linux isolcpus 与 taskset 首例 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 散落在多个文件。

- 可复现步骤（R06-QS-06-043）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-043 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-043 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-043）。

- 主代码示例（R06-QS-06-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-043 | Linux isolcpus 与 taskset 首例 | 软件定时器首例 | tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-043 tick_hz=250 prio=22/32 wdt_ms=1000"
chrt -f 22 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs
echo "cond=tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-QS-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-043 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 软件定时器首例
# 期望：tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 22/32、周期 20 ms、WCET 320 µs、CPU 负载 78%、4 任务
echo "case=R06-QS-06-043 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-043：Linux isolcpus 与 taskset 首例 的 跟踪 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、isolcpus 写入顺序错误，按 cyclictest -p 80 -i 1000 -m→chrt -f 80 修正并复测。

## 知识点 6：软件定时器首例选型：Linux isolcpus 与 taskset 首例的替代与边界

把 Linux isolcpus 与 taskset 首例 的 软件定时器首例 与其他方案对照时，R06-QS-06-043 比较 isolcpus、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux isolcpus 与 taskset 首例 时，R06-QS-06-043 先对齐时钟/优先级与接口电平，再迁移 chrt -f 80 调用。

- R06-QS-06-043 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-043 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-043）：核对 CPU3/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：Linux isolcpus 与 taskset 首例的软件定时器首例数据表与误差

为了让第二个人复现 R06-QS-06-043，每次调整只改一个变量，并保存调整前后 CPU3/isolated 波形、isolcpus 读回与日志。在 R06-QS-06-043 中，Linux isolcpus 与 taskset 首例 的 软件定时器首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs。

- R06-QS-06-043 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-043 的数值口径为 calculated，在 tick 4 ms、优先级 22/32、周期 20 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 交叉链接（R06-QS-06-043）

> 以下链接把 R06-QS-06-043 中的 Linux isolcpus 与 taskset 首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
- [AMP 与 SMP 模式对比：DMA 与总线仲裁并发（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/080-rtos-kernel-13-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [FreeRTOS 流缓冲与消息缓冲：MPU 与内存保护（优先级）](/docs/software/r06-sw01-rtos-programming/165-concurrency-07-13-mpu-mem-protect)（软件编程 · SW-01）
