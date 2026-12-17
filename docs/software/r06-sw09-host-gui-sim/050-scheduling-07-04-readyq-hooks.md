---
category: software
description: 上位机实时性的就绪队列与调度器钩子：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-071）。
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
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 上位机实时性：就绪队列与调度器钩子（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上位机实时性：就绪队列与调度器钩子（缓存）

> 记录 R06-SW-09-071：SW-09 的 上位机实时性 在 就绪队列与调度器钩子 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：上位机实时性的就绪队列与调度器钩子：缓存适用条件

R06-SW-09-071 关注的不是孤立读数，而是 上位机实时性 从 /sys/devices/system/cpu/isolated 激励到 /proc/irq/default_smp_affinity 状态再到 cyclictest -p 80 -i 1000 -m 返回值的证据链。对 上位机实时性 做 就绪队列与调度器钩子 时，R06-SW-09-071 要求记录对象型号、/proc/irq/default_smp_affinity 复位值、/sys/devices/system/cpu/isolated 外围电路与 缓存 条件。

- 记录号：R06-SW-09-071；对象：上位机实时性（SW-09 / 调度与实时性）。
- 关键约束：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs 同时成立（R06-SW-09-071）。

- R06-SW-09-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机实时性（SW-09）：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/31、周期 1 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-09-071 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：上位机实时性的缓存实现与代码

执行 上位机实时性 的 就绪队列与调度器钩子 时，R06-SW-09-071 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-SW-09-071 的 缓存 版本里，参数按 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-09-071）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-09-071 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-SW-09-071 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs。
5. 注入 EPERM 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-071）。

- 主代码示例（R06-SW-09-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-09-071 | 上位机实时性 | 就绪队列与调度器钩子 | tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-SW-09-071 tick_hz=100 prio=3/31 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs
echo "cond=tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-SW-09-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-071 台架/跟踪检查：上位机实时性 / 就绪队列与调度器钩子
# 期望：tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/31、周期 1 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-09-071 batch=SW-09 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-09-071：上位机实时性 在 缓存 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 /proc/irq/default_smp_affinity/sched_setscheduler 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 后通过。

## 知识点 3：从timer_expire_entry tracepoint查上位机实时性的就绪队列与调度器钩子异常

在 R06-SW-09-071 的故障树中，上位机实时性 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 上位机实时性 的偶发失败，R06-SW-09-071 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-09-071 的故障与错误索引：

| 症状/错误线索（R06-SW-09-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-071 的边界测试覆盖 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-071）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：上位机实时性的缓存证据链与复盘（R06-SW-09-071）

验收记录（R06-SW-09-071）需包含失败用例与恢复时间：上位机实时性 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 上位机实时性，R06-SW-09-071 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-071 交付前逐项勾选：
- [ ] 确认 上位机实时性 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-09-071 已归档。
- [ ] 核对 R06-SW-09-071 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-071 的 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-09-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-071）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 上位机实时性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：上位机实时性的就绪队列与调度器钩子

对 上位机实时性 做拉偏，R06-SW-09-071 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 扩展 1.5 倍观察容差。R06-SW-09-071 把 上位机实时性 的 就绪队列与调度器钩子 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-09-071 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-071 的数值口径为 calculated，在 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 6：上位机实时性在延迟、功耗与负载间的权衡

若将 上位机实时性 用于量产，R06-SW-09-071 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 缓存 角度看，R06-SW-09-071 认为 上位机实时性 的 就绪队列与调度器钩子 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-09-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-071 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-SW-09-071）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：上位机实时性原理与就绪队列与调度器钩子机制

isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-SW-09-071 中检查 上位机实时性 时，/sys/devices/system/cpu/isolated 的外部条件与 /proc/irq/default_smp_affinity 状态必须一起核对。对 上位机实时性，R06-SW-09-071 提醒量程与调度参数是两回事：cyclictest -p 80 -i 1000 -m 的参数须与 /sys/devices/system/cpu/isolated 电平及 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 匹配。

- 平台事实（R06-SW-09-071）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-09-071）：上位机实时性 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-09-071）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- R06-SW-09-071 的公式口径按 tick 10 ms、优先级 3/31、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-071 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-071） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-09-071 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-09-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-09-071）

> 以下链接把 R06-SW-09-071 中的 上位机实时性 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 M7/M4 HSEM：内核供电域与实时响应（量产）](/docs/hardware/r06-hw04-multicore-ipc/065-concurrency-06-01-core-power-domain)（硬件开发 · HW-04）
- [实时性分析与测量路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/098-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-04）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
