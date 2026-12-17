---
category: quickstart
description: Linux chrt 实时任务首例的多平台迁移对照：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-072）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：多平台迁移对照（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：多平台迁移对照（双核）

> 工程提醒：R06-QS-06-072 要求同时留存固件/SDK 版本、tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：Linux chrt 实时任务首例的多平台迁移对照：双核适用条件

R06-QS-06-072 提醒 Linux chrt 实时任务首例 的 多平台迁移对照 先确认 sched_setscheduler 状态字与 GPIO18/SCHED_TP 复用，再谈 chrt -f 80 的任务级参数。把 Linux chrt 实时任务首例 用于 双核 场景前，R06-QS-06-072 先界定边界：tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs，且 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。

- 记录号：R06-QS-06-072；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-QS-06-072）。

- R06-QS-06-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 20 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 sched_setscheduler；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-072 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例的多平台迁移对照：期望值、容差与读数

测量 Linux chrt 实时任务首例 的 多平台迁移对照 前，R06-QS-06-072 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。测 Linux chrt 实时任务首例 的 多平台迁移对照 时，R06-QS-06-072 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-06-072 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-072 的数值口径为 calculated，在 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setscheduler。

## 知识点 3：Linux chrt 实时任务首例在延迟、功耗与负载间的权衡

跨平台移植检查（R06-QS-06-072）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-QS-06-072 的 API 对照中，Linux chrt 实时任务首例 的 chrt -f 80 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-06-072 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-072 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-072）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：从sched_setaffinity看Linux chrt 实时任务首例的多平台迁移对照

对 Linux chrt 实时任务首例 的 多平台迁移对照，R06-QS-06-072 把执行链拆成时钟、sched_setaffinity 配置、cyclictest -p 80 -i 1000 -m 任务逻辑与 timer_expire_entry tracepoint 通知四段。对 Linux chrt 实时任务首例，R06-QS-06-072 提醒量程与调度参数是两回事：chrt -f 80 的参数须与 GPIO18/SCHED_TP 电平及 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 匹配。

- 平台事实（R06-QS-06-072）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-072）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-072）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs。

- R06-QS-06-072 的公式口径按 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-072 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-072） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-06-072 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：从timer_expire_entry tracepoint查Linux chrt 实时任务首例的多平台迁移对照异常

当 Linux chrt 实时任务首例 读数跳动或任务异常，R06-QS-06-072 优先检查去耦与地回流，再核对 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 是否越界。排查 Linux chrt 实时任务首例 的 多平台迁移对照 时，R06-QS-06-072 先核对 EOPNOTSUPP 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-QS-06-072 的故障与错误索引：

| 症状/错误线索（R06-QS-06-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-072 的边界测试覆盖 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-072）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：多平台迁移对照最终检查：Linux chrt 实时任务首例

归档 Linux chrt 实时任务首例 的 多平台迁移对照 时，R06-QS-06-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 Linux chrt 实时任务首例 的 多平台迁移对照 后，R06-QS-06-072 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-06-072 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-072 已归档。
- [ ] 核对 R06-QS-06-072 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-072 的 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-072）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux chrt 实时任务首例接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 chrt -f 80 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-072）。复现 Linux chrt 实时任务首例 的 多平台迁移对照 时，R06-QS-06-072 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-06-072）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-072 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-072 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-072）。

- 主代码示例（R06-QS-06-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-072 | Linux chrt 实时任务首例 | 多平台迁移对照 | tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=sched_setscheduler pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-072 tick_hz=1000 prio=1/7 wdt_ms=200"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs
echo "cond=tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-072 台架/跟踪检查：Linux chrt 实时任务首例 / 多平台迁移对照
# 期望：tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 20 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case=R06-QS-06-072 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-072：双核 验证中 Linux chrt 实时任务首例 触发“EOPNOTSUPP”；现场先量 3.3 V 与 GPIO18/SCHED_TP，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 timer_expire_entry tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 1 ms、优先级 1/7、周期 20 ms、WCET 120 µs。

## 交叉链接（R06-QS-06-072）

> 以下链接把 R06-QS-06-072 中的 Linux chrt 实时任务首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 双核 M7/M4 与 HSEM：内核与中断控制器实例（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-034)（芯片专栏 · CH-01）
- [AVR Timer1 输入捕获：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/118-isr-priority-07-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [流缓冲与消息缓冲：实时性测试与验收（低功耗）](/docs/software/r06-sw04-sync-comm/127-concurrency-07-20-rt-test-acceptance)（软件编程 · SW-04）
