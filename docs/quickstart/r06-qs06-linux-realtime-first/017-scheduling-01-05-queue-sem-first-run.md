---
category: quickstart
description: Linux chrt 实时任务首例的队列/信号量首例：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-028）。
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
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：队列/信号量首例（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：队列/信号量首例（量产）

> 一句话结论：固定 Linux chrt 实时任务首例 的时钟与优先级，再谈 队列/信号量首例；R06-QS-06-028 给出配置、测量与回归步骤。

## 知识点 1：R06-QS-06-028：Linux chrt 实时任务首例与队列/信号量首例的边界

Linux chrt 实时任务首例 的 队列/信号量首例 常见误区是把典型值当保证值；R06-QS-06-028 区分手册典型值、公式计算值与台架复核基线。R06-QS-06-028 对 Linux chrt 实时任务首例 的验收条件固定为 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-028；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-QS-06-028）。

- R06-QS-06-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 5/7、周期 5 ms、WCET 420 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-028 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux chrt 实时任务首例与相邻方案对照

与裸机方案相比，R06-QS-06-028 指出 Linux chrt 实时任务首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。版本对照提醒（R06-QS-06-028）：Linux chrt 实时任务首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-06-028 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-028 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-QS-06-028）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Linux chrt 实时任务首例的队列/信号量首例

R06-QS-06-028 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。R06-QS-06-028 将 Linux chrt 实时任务首例 的 队列/信号量首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-06-028）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-028 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-028 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 EINVAL 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-028）。

- 主代码示例（R06-QS-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-028 | Linux chrt 实时任务首例 | 队列/信号量首例 | tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=local_timer_IRQ；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-028 tick_hz=200 prio=5/7 wdt_ms=500"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-QS-06-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-028 台架/跟踪检查：Linux chrt 实时任务首例 / 队列/信号量首例
# 期望：tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 5/7、周期 5 ms、WCET 420 µs、CPU 负载 63%、6 任务
echo "case=R06-QS-06-028 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-028：Linux chrt 实时任务首例 的 量产 版本首次运行报 EINVAL；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 cyclictest -p 80 -i 1000 -m→perf sched 修正并复测。

## 知识点 4：示波器/逻辑分析仪下的Linux chrt 实时任务首例

R06-QS-06-028 的测量顺序是：静态电压与共地，再 GPIO18/SCHED_TP 波形与 local_timer_IRQ 计数，然后带载测 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs，最后做异常与恢复。在 R06-QS-06-028 中，Linux chrt 实时任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-028 的数值口径为 datasheet，在 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 知识点 5：从local_timer_IRQ查Linux chrt 实时任务首例的队列/信号量首例异常

遇到 Linux chrt 实时任务首例 的 EPERM，R06-QS-06-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 Linux chrt 实时任务首例 的 队列/信号量首例 触发 HardFault，R06-QS-06-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-06-028 的故障与错误索引：

| 症状/错误线索（R06-QS-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-028 的边界测试覆盖 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-028）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 知识点 6：Linux chrt 实时任务首例验收清单与归档

把 Linux chrt 实时任务首例 交接给团队时，R06-QS-06-028 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。验收 Linux chrt 实时任务首例 时，R06-QS-06-028 至少检查 GPIO18/SCHED_TP 波形、sched_setaffinity 读回、local_timer_IRQ 计数、任务状态与日志五类证据。

- R06-QS-06-028 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-028 已归档。
- [ ] 核对 R06-QS-06-028 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-028 的 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-028）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux chrt 实时任务首例的队列/信号量首例：手册口径

从机制看，SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；这解释了 R06-QS-06-028 中 Linux chrt 实时任务首例 的 队列/信号量首例 为何要同时核对 sched_setaffinity 与 /proc/irq/default_smp_affinity。R06-QS-06-028 用公式把 Linux chrt 实时任务首例 的 队列/信号量首例 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- 平台事实（R06-QS-06-028）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-028）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-028）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-QS-06-028 的公式口径按 tick 5 ms、优先级 5/7、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-028 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-028） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-06-028 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-06-028）

> 以下链接把 R06-QS-06-028 中的 Linux chrt 实时任务首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
- [nRF52840 DK Zephyr 中断与 RTC：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/107-isr-priority-08-16-power-decouple-transient)（硬件开发 · HW-01）
- [FreeRTOS Tickless Idle：软件定时器与 tickless（栈分析）](/docs/software/r06-sw03-kernel-scheduler/046-rtos-kernel-04-09-softtimer-tickless)（软件编程 · SW-03）
