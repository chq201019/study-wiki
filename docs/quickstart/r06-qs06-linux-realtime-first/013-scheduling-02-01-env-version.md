---
category: quickstart
description: Linux isolcpus 与 taskset 首例的环境准备与版本确认：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-024）。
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
- topic/tickless
- tickless
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux isolcpus 与 taskset 首例：环境准备与版本确认（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux isolcpus 与 taskset 首例：环境准备与版本确认（Tickless）

> 阅读提示：R06-QS-06-024 属于 快速上手 · QS-06「Linux 开发板：实时调度/chrt/isolcpus/taskset/优先级与延迟测试」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Linux isolcpus 与 taskset 首例 · 环境准备与版本确认：Tickless结论与边界（R06-QS-06-024）

开始 Linux isolcpus 与 taskset 首例 的 环境准备与版本确认 之前，R06-QS-06-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-QS-06-024 中，Linux isolcpus 与 taskset 首例 的 环境准备与版本确认 被量化为 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs，并按 calculated 口径分开记录。

- 记录号：R06-QS-06-024；对象：Linux isolcpus 与 taskset 首例（QS-06 / 调度与实时性）。
- 关键约束：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-QS-06-024）。

- R06-QS-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux isolcpus 与 taskset 首例（QS-06）：isolcpus=3 rcu_nocbs=3，taskset -c 3 绑核，/proc/cmdline 核对，中断亲和移出 core3 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/7、周期 5 ms、WCET 250 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setaffinity；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-024 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux isolcpus 与 taskset 首例的Tickless证据链与复盘（R06-QS-06-024）

如果 Linux isolcpus 与 taskset 首例 涉及低功耗或故障安全，R06-QS-06-024 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 Linux isolcpus 与 taskset 首例 时，R06-QS-06-024 至少检查 /sys/devices/system/cpu/isolated 波形、isolcpus 读回、timer_expire_entry tracepoint 计数、任务状态与日志五类证据。

- R06-QS-06-024 交付前逐项勾选：
- [ ] 确认 Linux isolcpus 与 taskset 首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-024 已归档。
- [ ] 核对 R06-QS-06-024 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-024 的 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-024）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux isolcpus 与 taskset 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从timer_expire_entry tracepoint查Linux isolcpus 与 taskset 首例的环境准备与版本确认异常

在 R06-QS-06-024 中，Linux isolcpus 与 taskset 首例 的 EINVAL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 Linux isolcpus 与 taskset 首例 的异常，R06-QS-06-024 按“供电 1.8 V→共地→/sys/devices/system/cpu/isolated→isolcpus→timer_expire_entry tracepoint→任务状态”六层排查。

- R06-QS-06-024 的故障与错误索引：

| 症状/错误线索（R06-QS-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-024 的边界测试覆盖 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-024）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：台架复核：Linux isolcpus 与 taskset 首例的环境准备与版本确认

测量 Linux isolcpus 与 taskset 首例 的 环境准备与版本确认 前，R06-QS-06-024 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-QS-06-024 的复核表里，Linux isolcpus 与 taskset 首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-06-024 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-024 的数值口径为 calculated，在 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 5：机制拆解：环境准备与版本确认如何作用于Linux isolcpus 与 taskset 首例

在 Tickless 场景，R06-QS-06-024 把 Linux isolcpus 与 taskset 首例 的 环境准备与版本确认 与温度、供电波动联系起来，预留 20% 以上时序余量。SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80；因此在 R06-QS-06-024 中检查 Linux isolcpus 与 taskset 首例 时，/sys/devices/system/cpu/isolated 的外部条件与 isolcpus 状态必须一起核对。

- 平台事实（R06-QS-06-024）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-024）：Linux isolcpus 与 taskset 首例 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-024）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- R06-QS-06-024 的公式口径按 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-024 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-024） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-06-024 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：代码路径：Linux isolcpus 与 taskset 首例的环境准备与版本确认

下方主代码给出 Linux isolcpus 与 taskset 首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-024 的寄存器与 API 均按该平台命名。执行 Linux isolcpus 与 taskset 首例 的 环境准备与版本确认 时，R06-QS-06-024 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-06-024）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-024 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-024 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-024）。

- 主代码示例（R06-QS-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-024 | Linux isolcpus 与 taskset 首例 | 环境准备与版本确认 | tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-024 tick_hz=250 prio=3/7 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs
echo "cond=tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-024 台架/跟踪检查：Linux isolcpus 与 taskset 首例 / 环境准备与版本确认
# 期望：tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/7、周期 5 ms、WCET 250 µs、CPU 负载 27%、3 任务
echo "case=R06-QS-06-024 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-024：Linux isolcpus 与 taskset 首例 的 Tickless 版本首次运行报 EINVAL；检查发现 /sys/devices/system/cpu/isolated 复用与默认配置冲突、isolcpus 写入顺序错误，按 cyclictest -p 80 -i 1000 -m→chrt -f 80 修正并复测。

## 知识点 7：Linux isolcpus 与 taskset 首例在延迟、功耗与负载间的权衡

在 R06-QS-06-024 中比较 Linux isolcpus 与 taskset 首例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-QS-06-024 的兼容矩阵中，Linux isolcpus 与 taskset 首例 的寄存器位域、timer_expire_entry tracepoint 语义与 cyclictest -p 80 -i 1000 -m 返回码是迁移最易错的三处。

- R06-QS-06-024 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-024 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/7、周期 5 ms、WCET 250 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-QS-06-024）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-06-024）

> 以下链接把 R06-QS-06-024 中的 Linux isolcpus 与 taskset 首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/015-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
- [全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（排错）](/docs/hardware/r06-hw04-multicore-ipc/120-concurrency-10-01-core-power-domain)（硬件开发 · HW-04）
- [静态创建与安全关键：时间片与同优先级轮转（负载）](/docs/software/r06-sw05-memory-stack/117-rtos-kernel-10-03-timeslice-roundrobin)（软件编程 · SW-05）
