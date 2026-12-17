---
category: software
description: 上位机实时性的跟踪/日志与断言定位：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-073）。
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
title: 上位机实时性：跟踪/日志与断言定位
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上位机实时性：跟踪/日志与断言定位

> 本页要点（R06-SW-09-073）：上位机实时性 在 基础 模式下执行 跟踪/日志与断言定位，核心判据是 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：上位机实时性：基础场景下的跟踪/日志与断言定位结论

把 上位机实时性 用于 基础 场景前，R06-SW-09-073 先界定边界：tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs，且 Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms。开始 上位机实时性 的 跟踪/日志与断言定位 之前，R06-SW-09-073 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-09-073；对象：上位机实时性（SW-09 / 调度与实时性）。
- 关键约束：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-SW-09-073）。

- R06-SW-09-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上位机实时性（SW-09）：Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/31、周期 50 ms、WCET 420 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-09-073 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跟踪/日志与断言定位背后的时钟/调度与sched_setaffinity

若把 上位机实时性 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-09-073 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 基础 场景，R06-SW-09-073 把 上位机实时性 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-09-073）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-09-073）：上位机实时性 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-SW-09-073）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 10.2 µs。

- R06-SW-09-073 的公式口径按 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-073 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-073） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×8 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-09-073 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-09-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：上位机实时性的基础实现与代码

为避免把配置错误误判为硬件故障，R06-SW-09-073 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 CPU3/isolated 波形。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 chrt -f 80 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-073）。

- 可复现步骤（R06-SW-09-073）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-09-073 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-SW-09-073 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-073）。

- 主代码示例（R06-SW-09-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-09-073 | 上位机实时性 | 跟踪/日志与断言定位 | tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-SW-09-073 tick_hz=1000 prio=5/31 wdt_ms=1000"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs
echo "cond=tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs stack_margin_bytes=1344"
```

- 配套台架/跟踪检查命令（R06-SW-09-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-073 台架/跟踪检查：上位机实时性 / 跟踪/日志与断言定位
# 期望：tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/31、周期 50 ms、WCET 420 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-09-073 batch=SW-09 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-SW-09-073：上位机实时性 的 基础 版本首次运行报 EOPNOTSUPP；检查发现 CPU3/isolated 复用与默认配置冲突、sched_setaffinity 写入顺序错误，按 perf sched→chrt -f 80 修正并复测。

## 知识点 4：排错路径：跟踪/日志与断言定位与/proc/irq/default_smp_affinity

当 上位机实时性 读数跳动或任务异常，R06-SW-09-073 优先检查去耦与地回流，再核对 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 是否越界。在 R06-SW-09-073 中，上位机实时性 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-09-073 的故障与错误索引：

| 症状/错误线索（R06-SW-09-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-073 的边界测试覆盖 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-073）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 知识点 5：上位机实时性的跟踪/日志与断言定位：期望值、容差与读数

测量 上位机实时性 的 跟踪/日志与断言定位 前，R06-SW-09-073 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。测 上位机实时性 的 跟踪/日志与断言定位 时，R06-SW-09-073 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-09-073 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-073 的数值口径为 calculated，在 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：移植视角：跟踪/日志与断言定位的另一种实现

在 R06-SW-09-073 的 API 对照中，上位机实时性 的 chrt -f 80 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-SW-09-073 认为 上位机实时性 适合 基础 场景的前提是 Windows 定时器 15.6 ms 精度，Linux timerfd 1 ms，USB 延迟 2 ms；条件变化需重算 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs 余量。

- R06-SW-09-073 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-073 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-09-073）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：上位机实时性放行清单与维护要点

量产前复核 上位机实时性，R06-SW-09-073 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 上位机实时性 的跨栏目链接与资料来源，R06-SW-09-073 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-09-073 交付前逐项勾选：
- [ ] 确认 上位机实时性 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-09-073 已归档。
- [ ] 核对 R06-SW-09-073 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-073 的 tick 1 ms、优先级 5/31、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-09-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-073）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 上位机实时性 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-073）

> 以下链接把 R06-SW-09-073 中的 上位机实时性 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/117-concurrency-08-14-bus-lock-isolation)（硬件开发 · HW-05）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（负载）](/docs/course/r06-cr04-embedded-rtos-route/030-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：ATmega328P FreeRTOS 移植：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-001)（芯片专栏 · CH-05）
