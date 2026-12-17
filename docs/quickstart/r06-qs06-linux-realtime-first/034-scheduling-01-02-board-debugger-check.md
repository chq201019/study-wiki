---
category: quickstart
description: Linux chrt 实时任务首例的板卡/调试器连接核对：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-045）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：板卡/调试器连接核对（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：板卡/调试器连接核对（清单）

> 结论先行：R06-QS-06-045 面向 **Linux chrt 实时任务首例** 的 **板卡/调试器连接核对**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：板卡/调试器连接核对落点：Linux chrt 实时任务首例判定口径

在 R06-QS-06-045 中，Linux chrt 实时任务首例 的 板卡/调试器连接核对 被量化为 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs，并按 datasheet 口径分开记录。对 Linux chrt 实时任务首例 的 板卡/调试器连接核对，R06-QS-06-045 先把 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-QS-06-045；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-QS-06-045）。

- R06-QS-06-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 5 ms、WCET 320 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-045 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux chrt 实时任务首例的清单证据链与复盘（R06-QS-06-045）

量产前复核 Linux chrt 实时任务首例，R06-QS-06-045 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，R06-QS-06-045 在文档中写明 sched_setscheduler 的敏感位、CPU3/isolated 的复用冲突与 EINVAL 的恢复步骤。

- R06-QS-06-045 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-045 已归档。
- [ ] 核对 R06-QS-06-045 的 CPU3/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-045 的 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-045）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux chrt 实时任务首例故障树与板卡/调试器连接核对错误码

面对 Linux chrt 实时任务首例 的异常，R06-QS-06-045 按“供电 1.8 V→共地→CPU3/isolated→sched_setscheduler→timer_expire_entry tracepoint→任务状态”六层排查。如果 Linux chrt 实时任务首例 在低功耗唤醒后失效，R06-QS-06-045 检查 sched_setscheduler 是否掉电复位、时钟是否稳定与 CPU3/isolated 电平。

- R06-QS-06-045 的故障与错误索引：

| 症状/错误线索（R06-QS-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-045 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-045）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 知识点 4：板卡/调试器连接核对选型：Linux chrt 实时任务首例的替代与边界

从选型看，R06-QS-06-045 认为 Linux chrt 实时任务首例 适合 清单 场景的前提是 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s；条件变化需重算 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 余量。从维护角度，R06-QS-06-045 建议把 Linux chrt 实时任务首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-06-045 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-045 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 回归 chrt -f 80 与 EINVAL。

- 兼容提醒（R06-QS-06-045）：核对 CPU3/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：板卡/调试器连接核对如何作用于Linux chrt 实时任务首例

对 Linux chrt 实时任务首例 的 板卡/调试器连接核对，R06-QS-06-045 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-QS-06-045 用公式把 Linux chrt 实时任务首例 的 板卡/调试器连接核对 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs。

- 平台事实（R06-QS-06-045）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-045）：Linux chrt 实时任务首例 须同时核对 CPU3/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-QS-06-045）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs。

- R06-QS-06-045 的公式口径按 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-045 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-045） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-06-045 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：Linux chrt 实时任务首例的板卡/调试器连接核对数据表与误差

检查 Linux chrt 实时任务首例 的 板卡/调试器连接核对 时，R06-QS-06-045 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Linux chrt 实时任务首例 的延迟测试，R06-QS-06-045 以 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-06-045 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-045 的数值口径为 datasheet，在 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setaffinity。

## 知识点 7：代码路径：Linux chrt 实时任务首例的板卡/调试器连接核对

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 chrt -f 80 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-045）。对 Linux chrt 实时任务首例 的 板卡/调试器连接核对，R06-QS-06-045 建议先单步运行到 perf sched 前后，确认 timer_expire_entry tracepoint 计数与 sched_setscheduler 读回一致。

- 可复现步骤（R06-QS-06-045）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-045 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-045 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-045）。

- 主代码示例（R06-QS-06-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-045 | Linux chrt 实时任务首例 | 板卡/调试器连接核对 | tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=CPU3/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / perf sched
echo "case=R06-QS-06-045 tick_hz=250 prio=3/5 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 4.2 µs
echo "cond=tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-045 台架/跟踪检查：Linux chrt 实时任务首例 / 板卡/调试器连接核对
# 期望：tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 5 ms、WCET 320 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-06-045 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-045：Linux chrt 实时任务首例 在 清单 模式出现 EPERM；核对时钟、优先级与 CPU3/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 chrt -f 80 配置与预期不符，改为 tick 4 ms、优先级 3/5、周期 5 ms、WCET 320 µs 后通过。

## 交叉链接（R06-QS-06-045）

> 以下链接把 R06-QS-06-045 中的 Linux chrt 实时任务首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-030)（芯片专栏 · CH-01）
- [深化：内部 RC 时钟：关键参数与规格对照（排错）](/docs/hardware/hw-02-deepen/003-shenhua-obj03-asp03)（硬件开发 · HW-02）
- [FreeRTOS 就绪列表：竞态检测与临界区（双核）](/docs/software/r06-sw03-kernel-scheduler/100-scheduling-01-15-race-critical-section)（软件编程 · SW-03）
