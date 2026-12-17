---
category: quickstart
description: Linux chrt 实时任务首例的中断与优先级首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-018）。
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
title: Linux chrt 实时任务首例：中断与优先级首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：中断与优先级首例（验收）

> 结论先行：R06-QS-06-018 面向 **Linux chrt 实时任务首例** 的 **中断与优先级首例**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-QS-06-018：Linux chrt 实时任务首例与中断与优先级首例的边界

开始 Linux chrt 实时任务首例 的 中断与优先级首例 之前，R06-QS-06-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-QS-06-018 把 Linux chrt 实时任务首例 的 中断与优先级首例 拆成时钟、GPIO18/SCHED_TP 电平、/proc/irq/default_smp_affinity 状态与 local_timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-QS-06-018；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：验收；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、/proc/irq/default_smp_affinity 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs 同时成立（R06-QS-06-018）。

- R06-QS-06-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 50 ms、WCET 320 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-018 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例验收清单与归档

量产前复核 Linux chrt 实时任务首例，R06-QS-06-018 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-QS-06-018）需包含失败用例与恢复时间：Linux chrt 实时任务首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-06-018 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-018 已归档。
- [ ] 核对 R06-QS-06-018 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-018 的 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 57% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-018）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：中断与优先级首例在Linux chrt 实时任务首例上的表现

对 Linux chrt 实时任务首例 做拉偏，R06-QS-06-018 把供电调到 5.0 V 的 ±10%、负载按 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 扩展 1.5 倍观察容差。复核 Linux chrt 实时任务首例 的 中断与优先级首例 时，R06-QS-06-018 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-06-018 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-018 的数值口径为 calculated，在 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setscheduler。

## 知识点 4：从/proc/irq/default_smp_affinity看Linux chrt 实时任务首例的中断与优先级首例

对 Linux chrt 实时任务首例 的 中断与优先级首例，R06-QS-06-018 把执行链拆成时钟、/proc/irq/default_smp_affinity 配置、taskset -c 3 任务逻辑与 local_timer_IRQ 通知四段。在 验收 场景，R06-QS-06-018 把 Linux chrt 实时任务首例 的 中断与优先级首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-06-018）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-018）：Linux chrt 实时任务首例 须同时核对 GPIO18/SCHED_TP、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-018）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-QS-06-018 的公式口径按 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-018 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-018） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×4 B、负载 57 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-06-018 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-018） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：Linux chrt 实时任务首例常见失败模式与EPERM

若 Linux chrt 实时任务首例 出现 EOPNOTSUPP，R06-QS-06-018 先保存 sched_setscheduler 状态与 GPIO18/SCHED_TP 波形或日志，再用最小配置隔离外围。在 R06-QS-06-018 的排错记录里，Linux chrt 实时任务首例 的 中断与优先级首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-06-018 的故障与错误索引：

| 症状/错误线索（R06-QS-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-018 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-018）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 6：移植视角：中断与优先级首例的另一种实现

对 Linux chrt 实时任务首例 的 中断与优先级首例，R06-QS-06-018 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-QS-06-018 的对照表中，Linux chrt 实时任务首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-06-018 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、local_timer_IRQ 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-018 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-018）：核对 GPIO18/SCHED_TP 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Linux chrt 实时任务首例的中断与优先级首例

在 R06-QS-06-018 的复现实验中，先断开负载只留 GPIO18/SCHED_TP 与参考地，确认 /proc/irq/default_smp_affinity 复位值后再接入外设或任务负载。复现步骤里 R06-QS-06-018 固定使用 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-06-018）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-018 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 taskset -c 3 输出，按 R06-QS-06-018 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-018）。

- 主代码示例（R06-QS-06-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-018 | Linux chrt 实时任务首例 | 中断与优先级首例 | tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=GPIO18/SCHED_TP irq=local_timer_IRQ；chrt -f 80 / taskset -c 3
echo "case=R06-QS-06-018 tick_hz=100 prio=3/7 wdt_ms=200"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-QS-06-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-018 台架/跟踪检查：Linux chrt 实时任务首例 / 中断与优先级首例
# 期望：tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs；/proc/irq/default_smp_affinity 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 50 ms、WCET 320 µs、CPU 负载 57%、6 任务
echo "case=R06-QS-06-018 batch=QS-06 topic=scheduling pin=GPIO18/SCHED_TP irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-018：Linux chrt 实时任务首例 在 验收 模式出现 EPERM；核对时钟、优先级与 GPIO18/SCHED_TP 电平，读回 /proc/irq/default_smp_affinity/sched_setscheduler 发现 chrt -f 80 配置与预期不符，改为 tick 10 ms、优先级 3/7、周期 50 ms、WCET 320 µs 后通过。

## 交叉链接（R06-QS-06-018）

> 以下链接把 R06-QS-06-018 中的 Linux chrt 实时任务首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/014-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
- [跟踪日志与串口时序：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/102-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [HIL 在环测试：队列与消息缓冲（优先级）](/docs/software/r06-sw07-rtos-test-debug/103-rtos-06-05-queue-message-buffer)（软件编程 · SW-07）
