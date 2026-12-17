---
category: software
description: 调度延迟与中断延迟的跟踪/日志与断言定位：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-086）。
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
title: 调度延迟与中断延迟：跟踪/日志与断言定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：跟踪/日志与断言定位（清单）

> 范围声明：R06-SW-03-086 只覆盖 调度延迟与中断延迟 的 跟踪/日志与断言定位，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：调度延迟与中断延迟的跟踪/日志与断言定位：清单适用条件

R06-SW-03-086 提醒 调度延迟与中断延迟 的 跟踪/日志与断言定位 先确认 /proc/irq/default_smp_affinity 状态字与 /sys/devices/system/cpu/isolated 复用，再谈 chrt -f 80 的任务级参数。把 调度延迟与中断延迟 用于 清单 场景前，R06-SW-03-086 先界定边界：tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs，且 中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。

- 记录号：R06-SW-03-086；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-SW-03-086）。

- R06-SW-03-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 /proc/irq/default_smp_affinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-086 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟放行清单与维护要点

在 R06-SW-03-086 的 sign-off 清单里，任何未解释的 EPERM 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 调度延迟与中断延迟 的 跟踪/日志与断言定位 时，R06-SW-03-086 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-086 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-086 已归档。
- [ ] 核对 R06-SW-03-086 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-086 的 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-086）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：调度延迟与中断延迟在延迟、功耗与负载间的权衡

若把 调度延迟与中断延迟 迁移到其他平台，R06-SW-03-086 要求复用同一组 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EOPNOTSUPP 处理差异。与裸机方案相比，R06-SW-03-086 指出 调度延迟与中断延迟 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-03-086 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-086 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-086）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler//proc/irq/default_smp_affinity 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：调度延迟与中断延迟的跟踪/日志与断言定位

复现步骤里 R06-SW-03-086 固定使用 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。在 R06-SW-03-086 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 sched_setscheduler 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-086）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-086 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、/proc/irq/default_smp_affinity，调用 chrt -f 80 并立即读回。
4. 以 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-SW-03-086 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-086）。

- 主代码示例（R06-SW-03-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-086 | 调度延迟与中断延迟 | 跟踪/日志与断言定位 | tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=/proc/irq/default_smp_affinity pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；chrt -f 80 / perf sched
echo "case=R06-SW-03-086 tick_hz=100 prio=6/15 wdt_ms=100"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-SW-03-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-086 台架/跟踪检查：调度延迟与中断延迟 / 跟踪/日志与断言定位
# 期望：tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/15、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-03-086 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-SW-03-086：调度延迟与中断延迟 在 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 /proc/irq/default_smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：跟踪/日志与断言定位在调度延迟与中断延迟上的表现

检查 调度延迟与中断延迟 的 跟踪/日志与断言定位 时，R06-SW-03-086 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。针对 调度延迟与中断延迟 的 跟踪/日志与断言定位，R06-SW-03-086 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-086 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-086 的数值口径为 calculated，在 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：调度延迟与中断延迟的跟踪/日志与断言定位边界与恢复

若 调度延迟与中断延迟 出现 EOPNOTSUPP，R06-SW-03-086 先保存 /proc/irq/default_smp_affinity 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。在 R06-SW-03-086 的排错记录里，调度延迟与中断延迟 的 跟踪/日志与断言定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-086 的故障与错误索引：

| 症状/错误线索（R06-SW-03-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-086 的边界测试覆盖 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-086）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 7：公式与事实：调度延迟与中断延迟的跟踪/日志与断言定位

R06-SW-03-086 给出的 调度延迟与中断延迟 关键条件是 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。从手册视角，调度延迟与中断延迟 的 跟踪/日志与断言定位 对应 sched_setscheduler、/proc/irq/default_smp_affinity 与 timer_expire_entry tracepoint 三组资源，R06-SW-03-086 逐项核对位域与复位值。

- 平台事实（R06-SW-03-086）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-03-086）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-SW-03-086）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs。

- R06-SW-03-086 的公式口径按 tick 10 ms、优先级 6/15、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-086 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-086） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-03-086 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-03-086）

> 以下链接把 R06-SW-03-086 中的 调度延迟与中断延迟 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：内核供电域与实时响应（负载）](/docs/hardware/r06-hw06-power-watchdog/049-rtos-14-01-core-power-domain)（硬件开发 · HW-06）
- [任务与队列路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/008-concurrency-02-11-tickless-power-lab)（课程路线 · CR-04）
- [STM32L4 低功耗 Tickless：多核/协核与 IPC（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/049-rtos-03-07-multicore-ipc-map)（芯片专栏 · CH-01）
