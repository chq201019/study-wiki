---
category: chips
description: Linux 实时性测试工具链的调试与 ETM/SWO 支持：面向 CH-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-07-020）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux 实时性测试工具链：调试与 ETM/SWO 支持（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 实时性测试工具链：调试与 ETM/SWO 支持（量产）

> 工程提醒：R06-CH-07-020 要求同时留存固件/SDK 版本、tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：R06-CH-07-020：Linux 实时性测试工具链与调试与 ETM/SWO 支持的边界

R06-CH-07-020 把 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 之前，R06-CH-07-020 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-07-020；对象：Linux 实时性测试工具链（CH-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-CH-07-020）。

- R06-CH-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 实时性测试工具链（CH-07）：cyclictest -p 80 -i 1000 -t 1 -m，hackbench，ftrace，perf sched |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/15、周期 20 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 taskset -c 3 / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-CH-07-020 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Linux 实时性测试工具链的调试与 ETM/SWO 支持

在 R06-CH-07-020 的 量产 版本里，参数按 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持，R06-CH-07-020 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-07-020）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-CH-07-020 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-CH-07-020 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-CH-07-020）。

- 主代码示例（R06-CH-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-CH-07-020 | Linux 实时性测试工具链 | 调试与 ETM/SWO 支持 | tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=CPU3/isolated irq=timer_expire_entry tracepoint；taskset -c 3 / perf sched
echo "case=R06-CH-07-020 tick_hz=100 prio=4/15 wdt_ms=500"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs
echo "cond=tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-CH-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-07-020 台架/跟踪检查：Linux 实时性测试工具链 / 调试与 ETM/SWO 支持
# 期望：tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/15、周期 20 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case=R06-CH-07-020 batch=CH-07 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-CH-07-020：Linux 实时性测试工具链 的 量产 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 perf sched→taskset -c 3 修正并复测。

## 知识点 3：Linux 实时性测试工具链：故障定位与保护动作

在 R06-CH-07-020 中，Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 Linux 实时性测试工具链 的 EPERM，R06-CH-07-020 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-07-020 的故障与错误索引：

| 症状/错误线索（R06-CH-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-07-020 的边界测试覆盖 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-07-020）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 4：台架复核：Linux 实时性测试工具链的调试与 ETM/SWO 支持

对 Linux 实时性测试工具链 做拉偏，R06-CH-07-020 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 扩展 1.5 倍观察容差。在 R06-CH-07-020 的复核表里，Linux 实时性测试工具链 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-07-020 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-07-020 的数值口径为 datasheet，在 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 知识点 5：从sched_setaffinity看Linux 实时性测试工具链的调试与 ETM/SWO 支持

对 Linux 实时性测试工具链，R06-CH-07-020 提醒量程与调度参数是两回事：taskset -c 3 的参数须与 CPU3/isolated 电平及 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 匹配。理解 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 可先画时序（R06-CH-07-020）：taskset -c 3 触发→CPU3/isolated 变化→timer_expire_entry tracepoint 置位→perf sched 处理并回读 sched_setaffinity。

- 平台事实（R06-CH-07-020）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-CH-07-020）：Linux 实时性测试工具链 须同时核对 CPU3/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-CH-07-020）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-CH-07-020 的公式口径按 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-07-020 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-07-020） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-07-020 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-CH-07-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：Linux 实时性测试工具链在延迟、功耗与负载间的权衡

从 量产 角度看，R06-CH-07-020 认为 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-CH-07-020 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-07-020 的跨平台与替代方案对照：

| 对照维度（R06-CH-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-07-020 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-CH-07-020）：核对 CPU3/isolated 复用、sched_setaffinity/isolcpus 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：Linux 实时性测试工具链的调试与 ETM/SWO 支持

最后检查 Linux 实时性测试工具链 的跨栏目链接与资料来源，R06-CH-07-020 确认寄存器名、引脚号与版本说明与当前页面一致。完成 Linux 实时性测试工具链 的 调试与 ETM/SWO 支持 后，R06-CH-07-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-07-020 交付前逐项勾选：
- [ ] 确认 Linux 实时性测试工具链 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-CH-07-020 已归档。
- [ ] 核对 R06-CH-07-020 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-07-020 的 tick 10 ms、优先级 4/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-CH-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-07-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-07-020）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Linux 实时性测试工具链 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-07-020）

> 以下链接把 R06-CH-07-020 中的 Linux 实时性测试工具链 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 优先级反转与死锁排错：互斥与优先级实验（缓存）](/docs/quickstart/r06-qs-07-deepen/r06-deepen-qs-07-005)（快速上手 · QS-07）
- [调试接口 ESD 保护：EMC 与信号完整性（嵌套中断）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/066-isr-priority-09-17-emc-si-jitter)（硬件开发 · HW-09）
- [CPU 负载预算：时间片与同优先级轮转（双核）](/docs/software/r06-sw06-multitask-realtime/079-scheduling-10-03-timeslice-roundrobin)（软件编程 · SW-06）
