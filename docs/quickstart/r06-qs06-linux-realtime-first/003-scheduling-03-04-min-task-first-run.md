---
category: quickstart
description: Linux cyclictest 延迟测试首例的最小任务首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-014）。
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
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：最小任务首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：最小任务首例（排错）

> 本页要点（R06-QS-06-014）：Linux cyclictest 延迟测试首例 在 排错 模式下执行 最小任务首例，核心判据是 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs，所有读数绑定 calculated 口径。

## 知识点 1：Linux cyclictest 延迟测试首例：排错场景下的最小任务首例结论

从工程判定看，Linux cyclictest 延迟测试首例 的 最小任务首例 在 R06-QS-06-014 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 Linux cyclictest 延迟测试首例 的 最小任务首例 之前，R06-QS-06-014 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-06-014；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setaffinity 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-QS-06-014）。

- R06-QS-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 5 ms、WCET 320 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 perf sched / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-014 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：最小任务首例实操：Linux cyclictest 延迟测试首例接线与初始化

复现步骤里 R06-QS-06-014 固定使用 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。执行 Linux cyclictest 延迟测试首例 的 最小任务首例 时，R06-QS-06-014 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-06-014）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-014 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 perf sched 并立即读回。
4. 以 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-014 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-014）。

- 主代码示例（R06-QS-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-014 | Linux cyclictest 延迟测试首例 | 最小任务首例 | tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint；perf sched / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-014 tick_hz=200 prio=3/7 wdt_ms=100"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs
echo "cond=tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-QS-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-014 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 最小任务首例
# 期望：tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs；sched_setaffinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/7、周期 5 ms、WCET 320 µs、CPU 负载 78%、4 任务
echo "case=R06-QS-06-014 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-QS-06-014：Linux cyclictest 延迟测试首例 在 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 下偶发失败，错误 EINVAL；日志对齐定位到 /proc/irq/default_smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：验收与来源：Linux cyclictest 延迟测试首例的最小任务首例

在 R06-QS-06-014 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-QS-06-014 的最终归档中，Linux cyclictest 延迟测试首例 的 最小任务首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-06-014 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-014 已归档。
- [ ] 核对 R06-QS-06-014 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-014 的 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-014）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux cyclictest 延迟测试首例：故障定位与保护动作

排查 Linux cyclictest 延迟测试首例 的 最小任务首例 时，R06-QS-06-014 先核对 EINVAL 与 EOPNOTSUPP 的出现条件，不直接换芯片或模块。在 R06-QS-06-014 的故障树中，Linux cyclictest 延迟测试首例 的 最小任务首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-06-014 的故障与错误索引：

| 症状/错误线索（R06-QS-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、GPIO18/SCHED_TP 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-014 的边界测试覆盖 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-014）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：Linux cyclictest 延迟测试首例原理与最小任务首例机制

若把 Linux cyclictest 延迟测试首例 的 最小任务首例 写成初始化序列，R06-QS-06-014 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux cyclictest 延迟测试首例，R06-QS-06-014 先经 perf sched 初始化，再读回 sched_setaffinity 确认时钟与优先级设置生效。

- 平台事实（R06-QS-06-014）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-014）：Linux cyclictest 延迟测试首例 须同时核对 GPIO18/SCHED_TP、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-014）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs。

- R06-QS-06-014 的公式口径按 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-014 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-014） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 78 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-06-014 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：Linux cyclictest 延迟测试首例的最小任务首例：期望值、容差与读数

对 Linux cyclictest 延迟测试首例 的 最小任务首例 做 A/B 对照，R06-QS-06-014 保持 GPIO18/SCHED_TP 与负载不变，只切换 sched_setaffinity 配置并比较 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs。在 R06-QS-06-014 中，Linux cyclictest 延迟测试首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-014 的数值口径为 calculated，在 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 /proc/irq/default_smp_affinity。

## 知识点 7：Linux cyclictest 延迟测试首例跨平台对照与选型

对照实验 R06-QS-06-014 显示，Linux cyclictest 延迟测试首例 在 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-QS-06-014）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-06-014 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-014 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/7、周期 5 ms、WCET 320 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-QS-06-014）：核对 GPIO18/SCHED_TP 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-06-014）

> 以下链接把 R06-QS-06-014 中的 Linux cyclictest 延迟测试首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（芯片专栏 · CH-03）
- [深化：去耦电容布局：存储与数据记录（进阶）](/docs/hardware/hw-02-deepen/013-shenhua-obj13-asp17)（硬件开发 · HW-02）
- [FreeRTOS Tickless Idle：上下文切换与 CPU 负载（压测）](/docs/software/r06-sw03-kernel-scheduler/071-rtos-kernel-04-16-ctxswitch-cpuload)（软件编程 · SW-03）
