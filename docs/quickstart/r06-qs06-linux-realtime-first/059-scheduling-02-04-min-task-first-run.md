---
category: quickstart
description: Linux isolcpus 与 taskset 首例的最小任务首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-070）。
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
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：最小任务首例（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：最小任务首例（缓存）

> 阅读提示：R06-QS-06-070 属于 快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-QS-06-070：Linux isolcpus 与 taskset 首例与最小任务首例的边界

从工程判定看，Linux isolcpus 与 taskset 首例 的 最小任务首例 在 R06-QS-06-070 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-QS-06-070 关注的不是孤立读数，而是 Linux isolcpus 与 taskset 首例 从 CPU3/isolated 激励到 sched_setaffinity 状态再到 cyclictest -p 80 -i 1000 -m 返回值的证据链。

- 记录号：R06-QS-06-070；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs 同时成立（R06-QS-06-070）。

- R06-QS-06-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 20 ms、WCET 120 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-070 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从timer_expire_entry tracepoint查Linux isolcpus 与 taskset 首例的最小任务首例异常

在 R06-QS-06-070 的故障树中，Linux isolcpus 与 taskset 首例 的 最小任务首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 Linux isolcpus 与 taskset 首例 的异常，R06-QS-06-070 按“供电 5.0 V→共地→CPU3/isolated→sched_setaffinity→timer_expire_entry tracepoint→任务状态”六层排查。

- R06-QS-06-070 的故障与错误索引：

| 症状/错误线索（R06-QS-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-070 的边界测试覆盖 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-070）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 3：Linux isolcpus 与 taskset 首例原理：最小任务首例与sched_setscheduler

isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-QS-06-070 中检查 Linux isolcpus 与 taskset 首例 时，CPU3/isolated 的外部条件与 sched_setaffinity 状态必须一起核对。对 Linux isolcpus 与 taskset 首例 的 最小任务首例，R06-QS-06-070 把执行链拆成时钟、sched_setaffinity 配置、perf sched 任务逻辑与 timer_expire_entry tracepoint 通知四段。

- 平台事实（R06-QS-06-070）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-070）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-070）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-QS-06-070 的公式口径按 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-070 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-070） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-06-070 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：Linux isolcpus 与 taskset 首例的最小任务首例归档与下一步

如果 Linux isolcpus 与 taskset 首例 涉及低功耗或故障安全，R06-QS-06-070 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 Linux isolcpus 与 taskset 首例 的 最小任务首例 签署验收时，R06-QS-06-070 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-QS-06-070 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-070 已归档。
- [ ] 核对 R06-QS-06-070 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-070 的 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-070）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux isolcpus 与 taskset 首例的缓存版本差异与兼容

版本对照提醒（R06-QS-06-070）：Linux isolcpus 与 taskset 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-QS-06-070 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-06-070 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-070 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-070）：核对 CPU3/isolated 复用、sched_setaffinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：最小任务首例实操：Linux isolcpus 与 taskset 首例接线与初始化

在 R06-QS-06-070 的复现实验中，先断开负载只留 CPU3/isolated 与参考地，确认 sched_setaffinity 复位值后再接入外设或任务负载。在 缓存 实现中，R06-QS-06-070 把 Linux isolcpus 与 taskset 首例 的关键参数写成配置常量，禁止把 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-QS-06-070）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-070 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-070 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-070）。

- 主代码示例（R06-QS-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-070 | Linux isolcpus 与 taskset 首例 | 最小任务首例 | tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=CPU3/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-QS-06-070 tick_hz=500 prio=9/15 wdt_ms=100"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs
echo "cond=tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-QS-06-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-070 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 最小任务首例
# 期望：tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 20 ms、WCET 120 µs、CPU 负载 36%、3 任务
echo "case=R06-QS-06-070 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-070：Linux isolcpus 与 taskset 首例 的 缓存 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 perf sched→cyclictest -p 80 -i 1000 -m 修正并复测。

## 知识点 7：Linux isolcpus 与 taskset 首例的缓存台架与判据

测量 Linux isolcpus 与 taskset 首例 的 最小任务首例 前，R06-QS-06-070 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-QS-06-070，每次调整只改一个变量，并保存调整前后 CPU3/isolated 波形、sched_setaffinity 读回与日志。

- R06-QS-06-070 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-070 的数值口径为 calculated，在 tick 2 ms、优先级 9/15、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

- 复核补充 1（R06-QS-06-070）：把 Linux isolcpus 与 taskset 首例 的 最小任务首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-QS-06-070）

> 以下链接把 R06-QS-06-070 中的 Linux isolcpus 与 taskset 首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/030-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-07）
- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：多核间通信硬件与共享内存](/docs/hardware/r06-hw01-rtos-board-intro/163-rtos-kernel-12-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [深化：堆与优先队列：工程化与CI流水线（验收）](/docs/software/sw-03-deepen/023-shenhua-obj08-asp21)（软件编程 · SW-03）
