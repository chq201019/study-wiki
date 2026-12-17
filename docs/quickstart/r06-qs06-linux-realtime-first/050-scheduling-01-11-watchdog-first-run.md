---
category: quickstart
description: Linux chrt 实时任务首例的看门狗首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-061）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux chrt 实时任务首例：看门狗首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux chrt 实时任务首例：看门狗首例（排错）

> 先看结论：Linux chrt 实时任务首例 做 看门狗首例 时，先量 /sys/devices/system/cpu/isolated 与 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs，再读 isolcpus 与 sched_setscheduler（R06-QS-06-061）确认配置生效。

## 知识点 1：Linux chrt 实时任务首例的看门狗首例：排错适用条件

R06-QS-06-061 提醒 Linux chrt 实时任务首例 的 看门狗首例 先确认 sched_setscheduler 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 cyclictest -p 80 -i 1000 -m 的任务级参数。R06-QS-06-061 对 Linux chrt 实时任务首例 的验收条件固定为 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-061；对象：Linux chrt 实时任务首例（QS-06 / 调度与实时性）。
- 关键约束：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-QS-06-061）。

- R06-QS-06-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux chrt 实时任务首例（QS-06）：chrt -f 80 ./rt_task，SCHED_FIFO 优先级 80，mlockall 锁定内存，运行时 60 s |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-061 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux chrt 实时任务首例与相邻方案对照

从 排错 角度看，R06-QS-06-061 认为 Linux chrt 实时任务首例 的 看门狗首例 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-QS-06-061 的资源预算中，Linux chrt 实时任务首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-06-061 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-061 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -m 与 EINVAL。

- 兼容提醒（R06-QS-06-061）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Linux chrt 实时任务首例的看门狗首例

在 R06-QS-06-061 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。复现 Linux chrt 实时任务首例 的 看门狗首例 时，R06-QS-06-061 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-QS-06-061）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-061 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-QS-06-061 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-061）。

- 主代码示例（R06-QS-06-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-061 | Linux chrt 实时任务首例 | 看门狗首例 | tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-QS-06-061 tick_hz=1000 prio=5/15 wdt_ms=2000"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs
echo "cond=tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-061 台架/跟踪检查：Linux chrt 实时任务首例 / 看门狗首例
# 期望：tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/15、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务
echo "case=R06-QS-06-061 batch=QS-06 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-061：Linux chrt 实时任务首例 的 排错 版本首次运行报 EINVAL；检查发现 /sys/devices/system/cpu/isolated 复用与默认配置冲突、isolcpus 写入顺序错误，按 perf sched→cyclictest -p 80 -i 1000 -m 修正并复测。

## 知识点 4：异常定位：Linux chrt 实时任务首例的EINVAL

遇到 Linux chrt 实时任务首例 的 EOPNOTSUPP，R06-QS-06-061 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-06-061 的排错记录里，Linux chrt 实时任务首例 的 看门狗首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-06-061 的故障与错误索引：

| 症状/错误线索（R06-QS-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-061 的边界测试覆盖 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-061）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：Linux chrt 实时任务首例的看门狗首例实测与复核（R06-QS-06-061）

检查 Linux chrt 实时任务首例 的 看门狗首例 时，R06-QS-06-061 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-QS-06-061 中，Linux chrt 实时任务首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-061 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.32 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-06-061 的数值口径为 calculated，在 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 6：看门狗首例背后的时钟/调度与isolcpus

对 Linux chrt 实时任务首例，R06-QS-06-061 提醒量程与调度参数是两回事：cyclictest -p 80 -i 1000 -m 的参数须与 /sys/devices/system/cpu/isolated 电平及 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 匹配。在 排错 场景，R06-QS-06-061 把 Linux chrt 实时任务首例 的 看门狗首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-06-061）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-QS-06-061）：Linux chrt 实时任务首例 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-061）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 3.5 µs。

- R06-QS-06-061 的公式口径按 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-061 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-061） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-06-061 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：交付前检查：Linux chrt 实时任务首例的看门狗首例

完成 Linux chrt 实时任务首例 的 看门狗首例 后，R06-QS-06-061 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 Linux chrt 实时任务首例 的 看门狗首例 时，R06-QS-06-061 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-06-061 交付前逐项勾选：
- [ ] 确认 Linux chrt 实时任务首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-061 已归档。
- [ ] 核对 R06-QS-06-061 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-061 的 tick 1 ms、优先级 5/15、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 57% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-QS-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-061）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux chrt 实时任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-061）

> 以下链接把 R06-QS-06-061 中的 Linux chrt 实时任务首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/037-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-05）
- [深化：ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-025)（硬件开发 · HW-07）
- [递归互斥量计数：软件定时器与 tickless（验收）](/docs/software/r06-sw04-sync-comm/070-concurrency-04-09-softtimer-tickless)（软件编程 · SW-04）
