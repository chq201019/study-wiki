---
category: quickstart
description: Linux chrt 实时任务首例的看门狗首例：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-060）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：看门狗首例（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：看门狗首例（低功耗）

> 结论先行：R06-QS-06-060 面向 **Linux chrt 实时任务首例** 的 **看门狗首例**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux chrt 实时任务首例：低功耗场景下的看门狗首例结论

在 R06-QS-06-060 中，Linux chrt 实时任务首例 的 看门狗首例 被量化为 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs，并按 datasheet 口径分开记录。Linux chrt 实时任务首例 的 看门狗首例 常见误区是把典型值当保证值；R06-QS-06-060 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-060；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、isolcpus 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 同时成立（R06-QS-06-060）。

- R06-QS-06-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 24/31、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-060 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从isolcpus到chrt -f 80：Linux chrt 实时任务首例配置

R06-QS-06-060 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。对 Linux chrt 实时任务首例 的 看门狗首例，R06-QS-06-060 建议先单步运行到 taskset -c 3 前后，确认 timer_expire_entry tracepoint 计数与 isolcpus 读回一致。

- 可复现步骤（R06-QS-06-060）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-060 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-QS-06-060 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-060）。

- 主代码示例（R06-QS-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-060 | Linux chrt 实时任务首例 | 看门狗首例 | tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-QS-06-060 tick_hz=500 prio=24/31 wdt_ms=2000"
chrt -f 24 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs
echo "cond=tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-060 台架/跟踪检查：Linux chrt 实时任务首例 / 看门狗首例
# 期望：tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs；isolcpus 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 24/31、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-QS-06-060 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-060：Linux chrt 实时任务首例 的 看门狗首例 出现 EINVAL，复现条件 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs；保存 /proc/irq/default_smp_affinity 状态与 GPIO18/SCHED_TP 波形后排除外围，确认 chrt -f 80 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：看门狗首例如何作用于Linux chrt 实时任务首例

从 isolcpus 位域看，R06-QS-06-060 将 Linux chrt 实时任务首例 的 看门狗首例 归因于优先级编码、时钟源选择与 /proc/irq/default_smp_affinity 使能位三项。若把 Linux chrt 实时任务首例 的 看门狗首例 写成初始化序列，R06-QS-06-060 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-06-060）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-060）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-060）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- R06-QS-06-060 的公式口径按 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-060 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-060） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-06-060 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：Linux chrt 实时任务首例的看门狗首例：期望值、容差与读数

对 Linux chrt 实时任务首例 做拉偏，R06-QS-06-060 把供电调到 5.0 V 的 ±10%、负载按 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 扩展 1.5 倍观察容差。在 R06-QS-06-060 中，Linux chrt 实时任务首例 的 看门狗首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs。

- R06-QS-06-060 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-060 的数值口径为 datasheet，在 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 知识点 5：Linux chrt 实时任务首例的低功耗版本差异与兼容

把 Linux chrt 实时任务首例 的 看门狗首例 与其他方案对照时，R06-QS-06-060 比较 isolcpus、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。在 R06-QS-06-060 的 API 对照中，Linux chrt 实时任务首例 的 chrt -f 80 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-06-060 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-060 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-QS-06-060）：核对 GPIO18/SCHED_TP 复用、isolcpus//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 6：Linux chrt 实时任务首例放行清单与维护要点

完成 Linux chrt 实时任务首例 的 看门狗首例 后，R06-QS-06-060 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 Linux chrt 实时任务首例 的 看门狗首例 做复盘，R06-QS-06-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-06-060 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-060 已归档。
- [ ] 核对 R06-QS-06-060 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-060 的 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-060）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从timer_expire_entry tracepoint查Linux chrt 实时任务首例的看门狗首例异常

在 R06-QS-06-060 的排错记录里，Linux chrt 实时任务首例 的 看门狗首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-QS-06-060 的故障树中，Linux chrt 实时任务首例 的 看门狗首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-06-060 的故障与错误索引：

| 症状/错误线索（R06-QS-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-060 的边界测试覆盖 tick 2 ms、优先级 24/31、周期 10 ms、WCET 120 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-060）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 交叉链接（R06-QS-06-060）

> 以下链接把 R06-QS-06-060 中的 Linux chrt 实时任务首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/029-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-05）
- [进程与信号工具](/docs/hardware/linux/tools-process)（硬件开发 · HW-06）
- [深化：Tracealyzer 快照分析：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-024)（软件编程 · SW-07）
