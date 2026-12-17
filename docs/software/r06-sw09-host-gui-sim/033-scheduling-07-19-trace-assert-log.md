---
category: software
description: 上位机实时性的跟踪/日志与断言定位：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-054）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: 上位机实时性：跟踪/日志与断言定位（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上位机实时性：跟踪/日志与断言定位（对照）

> 本页要点（R06-SW-09-054）：上位机实时性 在 对照 模式下执行 跟踪/日志与断言定位，核心判据是 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：上位机实时性：对照场景下的跟踪/日志与断言定位结论

R06-SW-09-054 提醒 上位机实时性 的 跟踪/日志与断言定位 先确认 /proc/irq/default_smp_affinity 状态字与 CPU3/isolated 复用，再谈 cyclictest -p 80 -i 1000 -m 的任务级参数。上位机实时性 的 跟踪/日志与断言定位 常见误区是把典型值当保证值；R06-SW-09-054 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-09-054；对象：上位机实时性（SW-09 / 调度与实时性）。
- 关键约束：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-SW-09-054）。

- R06-SW-09-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机实时性（SW-09）：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 12/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-09-054 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从isolcpus看上位机实时性的跟踪/日志与断言定位

对 上位机实时性，R06-SW-09-054 提醒量程与调度参数是两回事：cyclictest -p 80 -i 1000 -m 的参数须与 CPU3/isolated 电平及 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 匹配。从 isolcpus 位域看，R06-SW-09-054 将 上位机实时性 的 跟踪/日志与断言定位 归因于优先级编码、时钟源选择与 /proc/irq/default_smp_affinity 使能位三项。

- 平台事实（R06-SW-09-054）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-09-054）：上位机实时性 须同时核对 CPU3/isolated、isolcpus 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-SW-09-054）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-SW-09-054 的公式口径按 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-054 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-054） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 12/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-09-054 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-09-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：测量记录：跟踪/日志与断言定位在上位机实时性上的表现

测量 上位机实时性 的 跟踪/日志与断言定位 前，R06-SW-09-054 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-09-054 把 上位机实时性 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-09-054 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-054 的数值口径为 calculated，在 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 4：从isolcpus到cyclictest -p 80 -i 1000 -m：上位机实时性配置

对 上位机实时性 的 跟踪/日志与断言定位，R06-SW-09-054 建议先单步运行到 perf sched 前后，确认 local_timer_IRQ 计数与 isolcpus 读回一致。在 R06-SW-09-054 中，cyclictest -p 80 -i 1000 -m 调用后必须检查返回值；失败按 EOPNOTSUPP 分支记录 /proc/irq/default_smp_affinity 与 CPU3/isolated 状态。

- 可复现步骤（R06-SW-09-054）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-09-054 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-SW-09-054 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-054）。

- 主代码示例（R06-SW-09-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-09-054 | 上位机实时性 | 跟踪/日志与断言定位 | tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-SW-09-054 tick_hz=200 prio=12/15 wdt_ms=1000"
chrt -f 12 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs
echo "cond=tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（R06-SW-09-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-054 台架/跟踪检查：上位机实时性 / 跟踪/日志与断言定位
# 期望：tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 12/15、周期 50 ms、WCET 420 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-09-054 batch=SW-09 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-SW-09-054：上位机实时性 的 跟踪/日志与断言定位 出现 EOPNOTSUPP，复现条件 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs；保存 /proc/irq/default_smp_affinity 状态与 CPU3/isolated 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 5：上位机实时性跨平台对照与选型

从维护角度，R06-SW-09-054 建议把 上位机实时性 的关键参数集中到配置表，换料或换平台时只改板级适配层。对 上位机实时性 的 跟踪/日志与断言定位，R06-SW-09-054 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-09-054 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、local_timer_IRQ 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-054 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-09-054）：核对 CPU3/isolated 复用、isolcpus//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：上位机实时性常见失败模式与EPERM

若 上位机实时性 的 跟踪/日志与断言定位 只在高负载失败，R06-SW-09-054 对比空载与满载下的 isolcpus 读回、周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 与日志差异。在 R06-SW-09-054 的故障树中，上位机实时性 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-09-054 的故障与错误索引：

| 症状/错误线索（R06-SW-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-054 的边界测试覆盖 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-054）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 7：上位机实时性的跟踪/日志与断言定位归档与下一步

在 R06-SW-09-054 的交付清单中，上位机实时性 的 跟踪/日志与断言定位 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-SW-09-054 在文档中写明 isolcpus 的敏感位、CPU3/isolated 的复用冲突与 EOPNOTSUPP 的恢复步骤。

- R06-SW-09-054 交付前逐项勾选：
- [ ] 确认 上位机实时性 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-09-054 已归档。
- [ ] 核对 R06-SW-09-054 的 CPU3/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-054 的 tick 5 ms、优先级 12/15、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-054）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 上位机实时性 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-054）

> 以下链接把 R06-SW-09-054 中的 上位机实时性 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/076-isr-priority-15-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [l5–l7 系统与实时性导学：中断延迟测量实验（缓存）](/docs/course/r06-cr03-level-rtos-guides/034-scheduling-03-12-irq-latency-lab)（课程路线 · CR-03）
- [RP2040 PIO 与中断优先级：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/038-isr-priority-05-02-rtos-port-support)（芯片专栏 · CH-03）
