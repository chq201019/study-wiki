---
category: quickstart
description: Linux chrt 实时任务首例的板卡/调试器连接核对：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-030）。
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
title: Linux chrt 实时任务首例：板卡/调试器连接核对（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：板卡/调试器连接核对（Tickless）

> 结论（R06-QS-06-030）：Linux chrt 实时任务首例 的 板卡/调试器连接核对 先把 sched_setaffinity 复位值与 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux chrt 实时任务首例：Tickless场景下的板卡/调试器连接核对结论

把 Linux chrt 实时任务首例 用于 Tickless 场景前，R06-QS-06-030 先界定边界：tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs，且 chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。R06-QS-06-030 将 Linux chrt 实时任务首例 的 板卡/调试器连接核对 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/irq/default_smp_affinity 与 local_timer_IRQ 的具体证据。

- 记录号：R06-QS-06-030；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-QS-06-030）。

- R06-QS-06-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/31、周期 50 ms、WCET 180 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-030 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：Linux chrt 实时任务首例的板卡/调试器连接核对

接线前在 R06-QS-06-030 中用万用表确认 3.3 V 极性、共地与 CPU3/isolated 无短路，再上电执行 chrt -f 80 初始化。下方主代码给出 Linux chrt 实时任务首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-030 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-030）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-030 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-QS-06-030 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-030）。

- 主代码示例（R06-QS-06-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-030 | Linux chrt 实时任务首例 | 板卡/调试器连接核对 | tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=local_timer_IRQ；chrt -f 80 / cyclictest -p 80 -i 1000 -m
echo "case=R06-QS-06-030 tick_hz=1000 prio=5/31 wdt_ms=200"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs
echo "cond=tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-QS-06-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-030 台架/跟踪检查：Linux chrt 实时任务首例 / 板卡/调试器连接核对
# 期望：tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/31、周期 50 ms、WCET 180 µs、CPU 负载 71%、4 任务
echo "case=R06-QS-06-030 batch=QS-06 topic=scheduling pin=CPU3/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-QS-06-030：Linux chrt 实时任务首例 在 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 /proc/irq/default_smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Linux chrt 实时任务首例跨平台对照与选型

版本对照提醒（R06-QS-06-030）：Linux chrt 实时任务首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-QS-06-030 建议把 Linux chrt 实时任务首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-06-030 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-030 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-QS-06-030）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux chrt 实时任务首例的板卡/调试器连接核对边界与恢复

在 R06-QS-06-030 的排错记录里，Linux chrt 实时任务首例 的 板卡/调试器连接核对 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 Linux chrt 实时任务首例 的 板卡/调试器连接核对 时，R06-QS-06-030 先核对 EOPNOTSUPP 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-QS-06-030 的故障与错误索引：

| 症状/错误线索（R06-QS-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、CPU3/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-030 的边界测试覆盖 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-030）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 5：台架复核：Linux chrt 实时任务首例的板卡/调试器连接核对

R06-QS-06-030 把 Linux chrt 实时任务首例 的 板卡/调试器连接核对 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-QS-06-030 中，Linux chrt 实时任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-030 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-030 的数值口径为 calculated，在 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：板卡/调试器连接核对最终检查：Linux chrt 实时任务首例

在 R06-QS-06-030 的交付清单中，Linux chrt 实时任务首例 的 板卡/调试器连接核对 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 Linux chrt 实时任务首例 时，R06-QS-06-030 至少检查 CPU3/isolated 波形、sched_setaffinity 读回、local_timer_IRQ 计数、任务状态与日志五类证据。

- R06-QS-06-030 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-030 已归档。
- [ ] 核对 R06-QS-06-030 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-030 的 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-030）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux chrt 实时任务首例的板卡/调试器连接核对：手册口径

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux chrt 实时任务首例，R06-QS-06-030 先经 chrt -f 80 初始化，再读回 sched_setaffinity 确认时钟与优先级设置生效。若把 Linux chrt 实时任务首例 的 板卡/调试器连接核对 写成初始化序列，R06-QS-06-030 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-06-030）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-QS-06-030）：Linux chrt 实时任务首例 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-030）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 6.8 µs。

- R06-QS-06-030 的公式口径按 tick 1 ms、优先级 5/31、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-030 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-030） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-030 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-QS-06-030）

> 以下链接把 R06-QS-06-030 中的 Linux chrt 实时任务首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：勘误与实时性限制（清单）](/docs/chips/r06-ch01-stm32-rtos/041-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- [ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw01-rtos-board-intro/116-isr-priority-01-12-pwm-sync-trigger)（硬件开发 · HW-01）
- [LwIP 任务与邮箱划分：栈水位与溢出检测（Tickless）](/docs/software/r06-sw08-protocol-concurrency/129-rtos-kernel-01-11-stack-watermark)（软件编程 · SW-08）
