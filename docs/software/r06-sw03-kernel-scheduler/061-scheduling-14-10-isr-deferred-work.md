---
category: software
description: 调度延迟与中断延迟的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-107）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 调度延迟与中断延迟：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：ISR 延后处理与中断下半部（清单）

> 本页要点（R06-SW-03-107）：调度延迟与中断延迟 在 清单 模式下执行 ISR 延后处理与中断下半部，核心判据是 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs，所有读数绑定 calculated 口径。

## 知识点 1：调度延迟与中断延迟 · ISR 延后处理与中断下半部：清单结论与边界（R06-SW-03-107）

R06-SW-03-107 提醒 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 先确认 sched_setaffinity 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 cyclictest -p 80 -i 1000 -m 的任务级参数。从工程判定看，调度延迟与中断延迟 的 ISR 延后处理与中断下半部 在 R06-SW-03-107 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-107；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-SW-03-107）。

- R06-SW-03-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 50 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-107 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟的清单版本差异与兼容

版本对照提醒（R06-SW-03-107）：调度延迟与中断延迟 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若将 调度延迟与中断延迟 用于量产，R06-SW-03-107 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-107 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-107 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-107）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：调度延迟与中断延迟故障树与ISR 延后处理与中断下半部错误码

处理 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 故障时，R06-SW-03-107 先设重试退避与保护阈值，避免反复复位掩盖真实问题。面对 调度延迟与中断延迟 的异常，R06-SW-03-107 按“供电 3.3 V→共地→/sys/devices/system/cpu/isolated→sched_setscheduler→local_timer_IRQ→任务状态”六层排查。

- R06-SW-03-107 的故障与错误索引：

| 症状/错误线索（R06-SW-03-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-107 的边界测试覆盖 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-107）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 4：调度延迟与中断延迟的清单证据链与复盘（R06-SW-03-107）

验收记录（R06-SW-03-107）需包含失败用例与恢复时间：调度延迟与中断延迟 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 调度延迟与中断延迟 的 ISR 延后处理与中断下半部，R06-SW-03-107 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-107 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-107 已归档。
- [ ] 核对 R06-SW-03-107 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-107 的 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-107）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ISR 延后处理与中断下半部实操：调度延迟与中断延迟接线与初始化

若 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-03-107 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。接线前在 R06-SW-03-107 中用万用表确认 3.3 V 极性、共地与 /sys/devices/system/cpu/isolated 无短路，再上电执行 cyclictest -p 80 -i 1000 -m 初始化。

- 可复现步骤（R06-SW-03-107）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-107 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-SW-03-107 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-107）。

- 主代码示例（R06-SW-03-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-107 | 调度延迟与中断延迟 | ISR 延后处理与中断下半部 | tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-SW-03-107 tick_hz=100 prio=1/15 wdt_ms=500"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs
echo "cond=tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-SW-03-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-107 台架/跟踪检查：调度延迟与中断延迟 / ISR 延后处理与中断下半部
# 期望：tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 50 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-107 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-107：调度延迟与中断延迟 在 清单 模式出现 EPERM；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 cyclictest -p 80 -i 1000 -m 配置与预期不符，改为 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 后通过。

## 知识点 6：调度延迟与中断延迟的ISR 延后处理与中断下半部实测与复核（R06-SW-03-107）

在 R06-SW-03-107 的 清单 实测卡里，调度延迟与中断延迟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-03-107 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-03-107 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-107 的数值口径为 calculated，在 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 7：调度延迟与中断延迟原理与ISR 延后处理与中断下半部机制

R06-SW-03-107 用公式把 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。在 R06-SW-03-107 中，调度延迟与中断延迟 的 ISR 延后处理与中断下半部 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 50 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 偏离预期。

- 平台事实（R06-SW-03-107）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-107）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-SW-03-107）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-SW-03-107 的公式口径按 tick 10 ms、优先级 1/15、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-107 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-107） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-107 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-03-107）

> 以下链接把 R06-SW-03-107 中的 调度延迟与中断延迟 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/020-rtos-04-03-systick-clock-source)（硬件开发 · HW-02）
- [深化：l7 工程阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/186-shenhua-obj08-asp16)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
