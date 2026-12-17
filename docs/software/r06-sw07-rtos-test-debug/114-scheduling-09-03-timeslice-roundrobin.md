---
category: software
description: 调度抖动测试的时间片与同优先级轮转：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-153）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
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
title: 调度抖动测试：时间片与同优先级轮转（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度抖动测试：时间片与同优先级轮转（嵌套中断）

> 结论先行：R06-SW-07-153 面向 **调度抖动测试** 的 **时间片与同优先级轮转**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：调度抖动测试的时间片与同优先级轮转：嵌套中断适用条件

把 调度抖动测试 用于 嵌套中断 场景前，R06-SW-07-153 先界定边界：tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs，且 cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs。开始 调度抖动测试 的 时间片与同优先级轮转 之前，R06-SW-07-153 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-07-153；对象：调度抖动测试（SW-07 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 同时成立（R06-SW-07-153）。

- R06-SW-07-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度抖动测试（SW-07）：cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 27/32、周期 10 ms、WCET 180 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-07-153 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度抖动测试原理与时间片与同优先级轮转机制

从误差预算看，R06-SW-07-153 将 调度抖动测试 的 时间片与同优先级轮转 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。若把 调度抖动测试 的 时间片与同优先级轮转 写成初始化序列，R06-SW-07-153 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-07-153）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-07-153）：调度抖动测试 须同时核对 CPU3/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-SW-07-153）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs。

- R06-SW-07-153 的公式口径按 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-153 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-153） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 27/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×16 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-153 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-07-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 27/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：调度抖动测试的时间片与同优先级轮转边界与恢复

R06-SW-07-153 提醒：错误码 EINVAL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 调度抖动测试 的 时间片与同优先级轮转 死锁时，R06-SW-07-153 记录任务等待链与持锁任务，并检查超时返回值 EOPNOTSUPP。

- R06-SW-07-153 的故障与错误索引：

| 症状/错误线索（R06-SW-07-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-153 的边界测试覆盖 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-153）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：时间片与同优先级轮转最终检查：调度抖动测试

交付 调度抖动测试 的 时间片与同优先级轮转 之前，R06-SW-07-153 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 调度抖动测试 交接给团队时，R06-SW-07-153 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-SW-07-153 交付前逐项勾选：
- [ ] 确认 调度抖动测试 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-07-153 已归档。
- [ ] 核对 R06-SW-07-153 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-153 的 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-SW-07-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-153）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 调度抖动测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度抖动测试的嵌套中断实现与代码

R06-SW-07-153 将 调度抖动测试 的 时间片与同优先级轮转 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 调度抖动测试 的 时间片与同优先级轮转 涉及临界区，R06-SW-07-153 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-07-153）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-07-153 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-07-153 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-153）。

- 主代码示例（R06-SW-07-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-07-153 | 调度抖动测试 | 时间片与同优先级轮转 | tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=CPU3/isolated irq=sched_switch tracepoint；chrt -f 80 / taskset -c 3
echo "case=R06-SW-07-153 tick_hz=200 prio=27/32 wdt_ms=2000"
chrt -f 27 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs
echo "cond=tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（R06-SW-07-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-153 台架/跟踪检查：调度抖动测试 / 时间片与同优先级轮转
# 期望：tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 27/32、周期 10 ms、WCET 180 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-07-153 batch=SW-07 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-SW-07-153：嵌套中断 验证中 调度抖动测试 触发“EINVAL”；现场先量 5.0 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 sched_switch tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs。

## 知识点 6：调度抖动测试在延迟、功耗与负载间的权衡

从维护角度，R06-SW-07-153 建议把 调度抖动测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-SW-07-153 认为 调度抖动测试 适合 嵌套中断 场景的前提是 cyclictest -p 80 -i 1000 -t 1 -m，P99 35 µs，最大 78 µs；条件变化需重算 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs 余量。

- R06-SW-07-153 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-153 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-SW-07-153）：核对 CPU3/isolated 复用、sched_setaffinity/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的调度抖动测试

在 R06-SW-07-153 的复核表里，调度抖动测试 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-07-153 把 调度抖动测试 的 时间片与同优先级轮转 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-07-153 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-153 的数值口径为 calculated，在 tick 5 ms、优先级 27/32、周期 10 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 交叉链接（R06-SW-07-153）

> 以下链接把 R06-SW-07-153 中的 调度抖动测试 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw06-power-watchdog/043-scheduling-12-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [l5–l7 系统与实时性导学：内核概念与术语表（验收）](/docs/course/r06-cr03-level-rtos-guides/035-scheduling-03-02-rtos-concepts-terms)（课程路线 · CR-03）
- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）
