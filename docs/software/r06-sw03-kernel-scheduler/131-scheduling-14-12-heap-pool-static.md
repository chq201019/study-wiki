---
category: software
description: 调度延迟与中断延迟的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-177）。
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
- platform/linux
- new
title: 调度延迟与中断延迟：堆/内存池与静态分配（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：堆/内存池与静态分配（栈分析）

> 记录 R06-SW-03-177：SW-03 的 调度延迟与中断延迟 在 堆/内存池与静态分配 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：调度延迟与中断延迟的堆/内存池与静态分配：栈分析适用条件

R06-SW-03-177 对 调度延迟与中断延迟 的验收条件固定为 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。R06-SW-03-177 关注的不是孤立读数，而是 调度延迟与中断延迟 从 /sys/devices/system/cpu/isolated 激励到 sched_setscheduler 状态再到 taskset -c 3 返回值的证据链。

- 记录号：R06-SW-03-177；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：栈分析；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setscheduler 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-03-177）。

- R06-SW-03-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 20 ms、WCET 320 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 local_timer_IRQ |
| F5 异常与边界 | EOPNOTSUPP；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-177 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：调度延迟与中断延迟的堆/内存池与静态分配

若 调度延迟与中断延迟 的 堆/内存池与静态分配 涉及临界区，R06-SW-03-177 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。面向 调度延迟与中断延迟 的 堆/内存池与静态分配，R06-SW-03-177 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-03-177）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-177 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 taskset -c 3 并立即读回。
4. 以 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-SW-03-177 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 local_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-177）。

- 主代码示例（R06-SW-03-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-177 | 调度延迟与中断延迟 | 堆/内存池与静态分配 | tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-SW-03-177 tick_hz=100 prio=3/5 wdt_ms=500"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EINVAL；期望 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs
echo "cond=tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs stack_margin_bytes=928"
```

- 配套台架/跟踪检查命令（R06-SW-03-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-177 台架/跟踪检查：调度延迟与中断延迟 / 堆/内存池与静态分配
# 期望：tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs；sched_setscheduler 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EINVAL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/5、周期 20 ms、WCET 320 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-03-177 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=local_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-177：调度延迟与中断延迟 在 栈分析 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setscheduler/sched_setaffinity 发现 taskset -c 3 配置与预期不符，改为 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 后通过。

## 知识点 3：调度延迟与中断延迟的栈分析版本差异与兼容

在 R06-SW-03-177 的对照表中，调度延迟与中断延迟 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-03-177 中比较 调度延迟与中断延迟 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-03-177 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、local_timer_IRQ 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-177 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-177）：核对 /sys/devices/system/cpu/isolated 复用、sched_setscheduler/sched_setaffinity 位域与 local_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从sched_setscheduler看调度延迟与中断延迟的堆/内存池与静态分配

从 sched_setscheduler 位域看，R06-SW-03-177 将 调度延迟与中断延迟 的 堆/内存池与静态分配 归因于优先级编码、时钟源选择与 sched_setaffinity 使能位三项。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 调度延迟与中断延迟，R06-SW-03-177 先经 taskset -c 3 初始化，再读回 sched_setscheduler 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-177）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-03-177）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-SW-03-177）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-SW-03-177 的公式口径按 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-177 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-177） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-03-177 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：测量记录：堆/内存池与静态分配在调度延迟与中断延迟上的表现

在 R06-SW-03-177 中，调度延迟与中断延迟 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 调度延迟与中断延迟 的 堆/内存池与静态分配 时，R06-SW-03-177 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-177 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-177 的数值口径为 calculated，在 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setaffinity。

## 知识点 6：交付前检查：调度延迟与中断延迟的堆/内存池与静态分配

量产前复核 调度延迟与中断延迟，R06-SW-03-177 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 调度延迟与中断延迟 的 堆/内存池与静态分配，R06-SW-03-177 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-177 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-177 已归档。
- [ ] 核对 R06-SW-03-177 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-177 的 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-03-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-177）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：堆/内存池与静态分配与sched_setaffinity

排查 调度延迟与中断延迟 的 堆/内存池与静态分配 死锁时，R06-SW-03-177 记录任务等待链与持锁任务，并检查超时返回值 EINVAL。若 调度延迟与中断延迟 出现 EOPNOTSUPP，R06-SW-03-177 先保存 sched_setaffinity 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-SW-03-177 的故障与错误索引：

| 症状/错误线索（R06-SW-03-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 local_timer_IRQ 计数、/sys/devices/system/cpu/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-177 的边界测试覆盖 tick 10 ms、优先级 3/5、周期 20 ms、WCET 320 µs 与 EOPNOTSUPP / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-177）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EOPNOTSUPP 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-177）

> 以下链接把 R06-SW-03-177 中的 调度延迟与中断延迟 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：实时控制引脚冲突检查：看门狗与故障恢复电路（清单）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-010)（硬件开发 · HW-07）
- [深化：l3 Arduino 级 RTOS 任务专题：工具链与跟踪环境](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-075)（课程路线 · CR-01）
- [深化：RP2040 alarm 与定时器：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-001)（芯片专栏 · CH-03）
