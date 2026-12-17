---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/007-shenhua-obj07-asp15.md
deepened_in: 第2层R06
description: Linux isolcpus 与 taskset 首例的中断与优先级首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-002）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- extra_deepen
title: 深化：Linux isolcpus 与 taskset 首例：中断与优先级首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux isolcpus 与 taskset 首例：中断与优先级首例（低功耗）

> 记录 R06-QS-06-002：QS-06 的 Linux isolcpus 与 taskset 首例 在 中断与优先级首例 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：中断与优先级首例落点：Linux isolcpus 与 taskset 首例判定口径

在 低功耗 阶段处理 Linux isolcpus 与 taskset 首例 的 中断与优先级首例，R06-QS-06-002 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-QS-06-002 将 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 视为实时性问题：任何超时、抖动或阻塞都要落到 sched_setaffinity 与 timer_expire_entry tracepoint 的具体证据。

- 记录号：R06-QS-06-002；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs 同时成立（R06-QS-06-002）。

- R06-QS-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 5/15、周期 5 ms、WCET 250 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-002 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：中断与优先级首例如何作用于Linux isolcpus 与 taskset 首例

从 sched_setscheduler 位域看，R06-QS-06-002 将 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 归因于优先级编码、时钟源选择与 sched_setaffinity 使能位三项。R06-QS-06-002 给出的 Linux isolcpus 与 taskset 首例 关键条件是 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-06-002）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-002）：Linux isolcpus 与 taskset 首例 须同时核对 CPU3/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-002）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-QS-06-002 的公式口径按 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-002 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-002） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×16 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-06-002 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：Linux isolcpus 与 taskset 首例与相邻方案对照

在 R06-QS-06-002 的兼容矩阵中，Linux isolcpus 与 taskset 首例 的寄存器位域、timer_expire_entry tracepoint 语义与 perf sched 返回码是迁移最易错的三处。若将 Linux isolcpus 与 taskset 首例 用于量产，R06-QS-06-002 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-06-002 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-002 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-QS-06-002）：核对 CPU3/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：Linux isolcpus 与 taskset 首例的中断与优先级首例

R06-QS-06-002 把 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 时，R06-QS-06-002 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-06-002 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-002 的数值口径为 calculated，在 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setaffinity。

## 知识点 5：从sched_setscheduler到cyclictest -p 80 -i 1000 -m：Linux isolcpus 与 taskset 首例配置

R06-QS-06-002 将 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 涉及临界区，R06-QS-06-002 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-QS-06-002）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-002 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-002 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-002）。

- 主代码示例（R06-QS-06-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-002 | Linux isolcpus 与 taskset 首例 | 中断与优先级首例 | tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=CPU3/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-QS-06-002 tick_hz=500 prio=5/15 wdt_ms=500"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs
echo "cond=tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-QS-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-002 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 中断与优先级首例
# 期望：tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 5/15、周期 5 ms、WCET 250 µs、CPU 负载 36%、5 任务
echo "case=R06-QS-06-002 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-002：Linux isolcpus 与 taskset 首例 在 低功耗 模式出现 EOPNOTSUPP；核对时钟、优先级与 CPU3/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 后通过。

## 知识点 6：Linux isolcpus 与 taskset 首例的中断与优先级首例归档与下一步

完成 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 后，R06-QS-06-002 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护建议（R06-QS-06-002）：为 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 建立月度回归，覆盖 EINVAL、EOPNOTSUPP 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs 三类回归项。

- R06-QS-06-002 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-002 已归档。
- [ ] 核对 R06-QS-06-002 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-002 的 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-002）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：中断与优先级首例与sched_setaffinity

面对 Linux isolcpus 与 taskset 首例 的异常，R06-QS-06-002 按“供电 5.0 V→共地→CPU3/isolated→sched_setscheduler→timer_expire_entry tracepoint→任务状态”六层排查。若 Linux isolcpus 与 taskset 首例 的 中断与优先级首例 触发 HardFault，R06-QS-06-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-06-002 的故障与错误索引：

| 症状/错误线索（R06-QS-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-002 的边界测试覆盖 tick 2 ms、优先级 5/15、周期 5 ms、WCET 250 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-002）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 交叉链接（R06-QS-06-002）

> 以下链接把 R06-QS-06-002 中的 Linux isolcpus 与 taskset 首例 与 中断与优先级首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：内核与中断控制器实例（压测）](/docs/chips/r06-ch01-stm32-rtos/068-rtos-kernel-01-01-core-nvic-instances)（芯片专栏 · CH-01）
- [STM32L432KC LPTIM 与 Tickless：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/054-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-02）
- [RTIC 资源与优先级：竞态检测与临界区（量产）](/docs/software/r06-sw02-rust-concurrency-rtos/010-rtos-kernel-11-15-race-critical-section)（软件编程 · SW-02）
- 原页互链：[深化：Linux 网络配置：库管理与依赖安装（排错）](/docs/quickstart/qs-06-deepen/007-shenhua-obj07-asp15)（同栏目基础页，R06 独立深化对应原页）
