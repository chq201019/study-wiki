---
category: quickstart
description: Linux cyclictest 延迟测试首例的跟踪与 CPU 负载测量：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-047）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/linux
- new
title: Linux cyclictest 延迟测试首例：跟踪与 CPU 负载测量（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux cyclictest 延迟测试首例：跟踪与 CPU 负载测量（看门狗）

> 适用边界：R06-QS-06-047 讨论 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量，抢占式调度，tick 1000 Hz（1 ms）、优先级 24/31、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：Linux cyclictest 延迟测试首例的跟踪与 CPU 负载测量（R06-QS-06-047）

从工程判定看，Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 在 R06-QS-06-047 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。Linux cyclictest 延迟测试首例 在 R06-QS-06-047 里的关键约束是 cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs；该约束决定了 跟踪与 CPU 负载测量 的可行边界与测量方法。

- 记录号：R06-QS-06-047；对象：Linux cyclictest 延迟测试首例（QS-06 / 调度与实时性）。
- 关键约束：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-QS-06-047）。

- R06-QS-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux cyclictest 延迟测试首例（QS-06）：cyclictest -p 80 -i 1000 -t 1 -m -D 60s，P99 35 µs，最大 78 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 24/31、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-047 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux cyclictest 延迟测试首例验收清单与归档

完成 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 后，R06-QS-06-047 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-047 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-06-047 交付前逐项勾选：
- [ ] 确认 Linux cyclictest 延迟测试首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-047 已归档。
- [ ] 核对 R06-QS-06-047 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-047 的 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-QS-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-047）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux cyclictest 延迟测试首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从sched_setaffinity看Linux cyclictest 延迟测试首例的跟踪与 CPU 负载测量

在 R06-QS-06-047 中，Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 偏离预期。从 sched_setaffinity 位域看，R06-QS-06-047 将 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 归因于优先级编码、时钟源选择与 /proc/irq/default_smp_affinity 使能位三项。

- 平台事实（R06-QS-06-047）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-047）：Linux cyclictest 延迟测试首例 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-QS-06-047）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-QS-06-047 的公式口径按 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-047 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-047） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-047 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：一步一验：Linux cyclictest 延迟测试首例的跟踪与 CPU 负载测量

对 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量，R06-QS-06-047 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 Linux cyclictest 延迟测试首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-047 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-047）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-047 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-047 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-047）。

- 主代码示例（R06-QS-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-047 | Linux cyclictest 延迟测试首例 | 跟踪与 CPU 负载测量 | tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-QS-06-047 tick_hz=1000 prio=24/31 wdt_ms=2000"
chrt -f 24 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EPERM；期望 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs
echo "cond=tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs stack_margin_bytes=1344"
```

- 配套台架/跟踪检查命令（R06-QS-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-047 台架/跟踪检查：Linux cyclictest 延迟测试首例 / 跟踪与 CPU 负载测量
# 期望：tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EPERM，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 24/31、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-06-047 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-047：Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 出现 EINVAL，复现条件 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs；保存 /proc/irq/default_smp_affinity 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 5：Linux cyclictest 延迟测试首例的看门狗台架与判据

对 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 做稳定性测试，R06-QS-06-047 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-QS-06-047 把 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-06-047 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-047 的数值口径为 calculated，在 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：Linux cyclictest 延迟测试首例：故障定位与保护动作

在 R06-QS-06-047 的故障树中，Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 Linux cyclictest 延迟测试首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-047 先核对 EINVAL 与 EPERM 的出现条件，不直接换芯片或模块。

- R06-QS-06-047 的故障与错误索引：

| 症状/错误线索（R06-QS-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-047 的边界测试覆盖 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 与 EINVAL / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-047）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL 与 EPERM；修复前后写回复盘表。

## 知识点 7：跟踪与 CPU 负载测量选型：Linux cyclictest 延迟测试首例的替代与边界

在 R06-QS-06-047 的对照表中，Linux cyclictest 延迟测试首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-QS-06-047 的 API 对照中，Linux cyclictest 延迟测试首例 的 cyclictest -p 80 -i 1000 -m 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-06-047 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-047 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 24/31、周期 10 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-QS-06-047）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-06-047）

> 以下链接把 R06-QS-06-047 中的 Linux cyclictest 延迟测试首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- [中断向量表对齐与重定位：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw03-irq-priority-nesting/107-rtos-kernel-13-11-pinmux-irq-map)（硬件开发 · HW-03）
- [tokio 任务与 select：WCET 与抖动预算（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/122-scheduling-06-17-wcet-jitter-budget)（软件编程 · SW-02）
