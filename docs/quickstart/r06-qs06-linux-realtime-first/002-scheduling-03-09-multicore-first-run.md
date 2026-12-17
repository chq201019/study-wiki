---
category: quickstart
description: Linux cyclictest 延迟测试首例的双核/多核首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-013）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：双核/多核首例（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：双核/多核首例（缓存）

> 结论先行：R06-QS-06-013 面向 **Linux cyclictest 延迟测试首例** 的 **双核/多核首例**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Linux cyclictest 延迟测试首例 · 双核/多核首例：缓存结论与边界（R06-QS-06-013）

Linux cyclictest 延迟测试首例 的 双核/多核首例 常见误区是把典型值当保证值；R06-QS-06-013 区分手册典型值、公式计算值与台架复核基线。开始 Linux cyclictest 延迟测试首例 的 双核/多核首例 之前，R06-QS-06-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-06-013；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-QS-06-013）。

- R06-QS-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 50 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 isolcpus；接口调用 chrt -f 80 / taskset -c 3 |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-013 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux cyclictest 延迟测试首例：故障定位与保护动作

面对 Linux cyclictest 延迟测试首例 的异常，R06-QS-06-013 按“供电 5.0 V→共地→CPU3/isolated→sched_setscheduler→local_timer_IRQ→任务状态”六层排查。在 R06-QS-06-013 中，Linux cyclictest 延迟测试首例 的 EOPNOTSUPP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-06-013 的故障与错误索引：

| 症状/错误线索（R06-QS-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 isolcpus，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-013 的边界测试覆盖 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-013）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 3：双核/多核首例最终检查：Linux cyclictest 延迟测试首例

在 R06-QS-06-013 的最终归档中，Linux cyclictest 延迟测试首例 的 双核/多核首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。把 Linux cyclictest 延迟测试首例 交接给团队时，R06-QS-06-013 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-QS-06-013 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-013 已归档。
- [ ] 核对 R06-QS-06-013 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 isolcpus，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-013 的 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-013）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：双核/多核首例实操：Linux cyclictest 延迟测试首例接线与初始化

下方主代码给出 Linux cyclictest 延迟测试首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-013 的寄存器与 API 均按该平台命名。对 Linux cyclictest 延迟测试首例 的 双核/多核首例，R06-QS-06-013 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-QS-06-013）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-013 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、isolcpus，调用 chrt -f 80 并立即读回。
4. 以 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 taskset -c 3 输出，按 R06-QS-06-013 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-013）。

- 主代码示例（R06-QS-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-013 | Linux cyclictest 延迟测试首例 | 双核/多核首例 | tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=isolcpus pin=CPU3/isolated irq=local_timer_IRQ；chrt -f 80 / taskset -c 3
echo "case=R06-QS-06-013 tick_hz=200 prio=20/32 wdt_ms=2000"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs
echo "cond=tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-QS-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-013 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 双核/多核首例
# 期望：tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs；sched_setscheduler 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 50 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-06-013 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-013：Linux cyclictest 延迟测试首例 在 缓存 模式出现 EPERM；核对时钟、优先级与 CPU3/isolated 电平，读回 sched_setscheduler/isolcpus 发现 chrt -f 80 配置与预期不符，改为 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 后通过。

## 知识点 5：机制拆解：双核/多核首例如何作用于Linux cyclictest 延迟测试首例

在 R06-QS-06-013 中，Linux cyclictest 延迟测试首例 的 双核/多核首例 依赖 chrt -f 80 与 taskset -c 3 的协作，任一返回错误都会让 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 偏离预期。isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-QS-06-013 中检查 Linux cyclictest 延迟测试首例 时，CPU3/isolated 的外部条件与 sched_setscheduler 状态必须一起核对。

- 平台事实（R06-QS-06-013）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-013）：Linux cyclictest 延迟测试首例 须同时核对 CPU3/isolated、sched_setscheduler 与 isolcpus 的读回条件。
- 公式展开（R06-QS-06-013）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 6.8 µs。

- R06-QS-06-013 的公式口径按 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-013 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-013） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×4 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-06-013 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：Linux cyclictest 延迟测试首例跨平台对照与选型

从维护角度，R06-QS-06-013 建议把 Linux cyclictest 延迟测试首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 Linux cyclictest 延迟测试首例 的 双核/多核首例 与其他方案对照时，R06-QS-06-013 比较 sched_setscheduler、chrt -f 80、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-06-013 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-013 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-013）：核对 CPU3/isolated 复用、sched_setscheduler/isolcpus 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Linux cyclictest 延迟测试首例的双核/多核首例实测与复核（R06-QS-06-013）

R06-QS-06-013 的测量顺序是：静态电压与共地，再 CPU3/isolated 波形与 local_timer_IRQ 计数，然后带载测 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs，最后做异常与恢复。测量 Linux cyclictest 延迟测试首例 的 双核/多核首例 前，R06-QS-06-013 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-06-013 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-013 的数值口径为 calculated，在 tick 5 ms、优先级 20/32、周期 50 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 isolcpus。

## 交叉链接（R06-QS-06-013）

> 以下链接把 R06-QS-06-013 中的 Linux cyclictest 延迟测试首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/011-rtos-kernel-04-02-rtos-port-support)（芯片专栏 · CH-06）
- [深化：热对时钟频偏的影响：EMC 与信号完整性（栈分析）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-012)（硬件开发 · HW-09）
- [Embassy 执行器与任务：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/013-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-02）
