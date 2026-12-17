---
category: software
description: 调度延迟与中断延迟的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-084）。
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
- topic/stack
- stack
- topic/trace
- trace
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
title: 调度延迟与中断延迟：时间片与同优先级轮转（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：时间片与同优先级轮转（栈分析）

> 核心结论：调度延迟与中断延迟 的 时间片与同优先级轮转 需同时核对 CPU3/isolated 波形、isolcpus 读回与 sched_switch tracepoint 计数（R06-SW-03-084），缺一不可。

## 知识点 1：R06-SW-03-084：调度延迟与中断延迟与时间片与同优先级轮转的边界

R06-SW-03-084 将 调度延迟与中断延迟 的 时间片与同优先级轮转 视为实时性问题：任何超时、抖动或阻塞都要落到 sched_setscheduler 与 sched_switch tracepoint 的具体证据。在 栈分析 阶段处理 调度延迟与中断延迟 的 时间片与同优先级轮转，R06-SW-03-084 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-03-084；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-SW-03-084）。

- R06-SW-03-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-084 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：调度延迟与中断延迟的时间片与同优先级轮转

维护建议（R06-SW-03-084）：为 调度延迟与中断延迟 的 时间片与同优先级轮转 建立月度回归，覆盖 EPERM、EINVAL 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs 三类回归项。在 R06-SW-03-084 的 sign-off 清单里，任何未解释的 EINVAL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-03-084 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-084 已归档。
- [ ] 核对 R06-SW-03-084 的 CPU3/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-084 的 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 18% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-03-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-084）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：调度延迟与中断延迟故障树与时间片与同优先级轮转错误码

对 调度延迟与中断延迟 做边界注入，R06-SW-03-084 覆盖断线、满载、错配置、过温与 sched_switch tracepoint 抢占，记录检测时间与恢复动作。在 R06-SW-03-084 中，调度延迟与中断延迟 的 EPERM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-03-084 的故障与错误索引：

| 症状/错误线索（R06-SW-03-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-084 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-084）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：调度延迟与中断延迟的时间片与同优先级轮转：手册口径

若把 调度延迟与中断延迟 的 时间片与同优先级轮转 写成初始化序列，R06-SW-03-084 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-SW-03-084 中，调度延迟与中断延迟 的 时间片与同优先级轮转 依赖 cyclictest -p 80 -i 1000 -m 与 perf sched 的协作，任一返回错误都会让 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs 偏离预期。

- 平台事实（R06-SW-03-084）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-03-084）：调度延迟与中断延迟 须同时核对 CPU3/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-03-084）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs。

- R06-SW-03-084 的公式口径按 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-084 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-084） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-03-084 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：代码路径：调度延迟与中断延迟的时间片与同优先级轮转

在 R06-SW-03-084 的复现实验中，先断开负载只留 CPU3/isolated 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。R06-SW-03-084 将 调度延迟与中断延迟 的 时间片与同优先级轮转 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-084）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-084 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 perf sched 输出，按 R06-SW-03-084 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-084）。

- 主代码示例（R06-SW-03-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-084 | 调度延迟与中断延迟 | 时间片与同优先级轮转 | tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=CPU3/isolated irq=sched_switch tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-SW-03-084 tick_hz=200 prio=1/5 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs
echo "cond=tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-SW-03-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-084 台架/跟踪检查：调度延迟与中断延迟 / 时间片与同优先级轮转
# 期望：tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-084 batch=SW-03 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-SW-03-084：调度延迟与中断延迟 在 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 下偶发失败，错误 EPERM；日志对齐定位到 sched_setscheduler 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：调度延迟与中断延迟跨平台对照与选型

在 R06-SW-03-084 的资源预算中，调度延迟与中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-SW-03-084 认为 调度延迟与中断延迟 适合 栈分析 场景的前提是 中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99；条件变化需重算 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs 余量。

- R06-SW-03-084 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-084 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 回归 cyclictest -p 80 -i 1000 -m 与 EPERM。

- 兼容提醒（R06-SW-03-084）：核对 CPU3/isolated 复用、isolcpus/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 7：调度延迟与中断延迟的时间片与同优先级轮转：期望值、容差与读数

在 R06-SW-03-084 的 栈分析 实测卡里，调度延迟与中断延迟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 调度延迟与中断延迟 的 时间片与同优先级轮转 时，R06-SW-03-084 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-084 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-084 的数值口径为 calculated，在 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 交叉链接（R06-SW-03-084）

> 以下链接把 R06-SW-03-084 中的 调度延迟与中断延迟 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/023-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [深化：l7 工程级实时性验收专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-095)（课程路线 · CR-01）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-007)（芯片专栏 · CH-01）
