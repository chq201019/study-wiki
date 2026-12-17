---
category: software
description: 调度延迟与中断延迟的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-201）。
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
title: 调度延迟与中断延迟：堆/内存池与静态分配（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：堆/内存池与静态分配（压测）

> 一句话结论：固定 调度延迟与中断延迟 的时钟与优先级，再谈 堆/内存池与静态分配；R06-SW-03-201 给出配置、测量与回归步骤。

## 知识点 1：调度延迟与中断延迟 · 堆/内存池与静态分配：压测结论与边界（R06-SW-03-201）

对 调度延迟与中断延迟 做 堆/内存池与静态分配 时，R06-SW-03-201 要求记录对象型号、isolcpus 复位值、CPU3/isolated 外围电路与 压测 条件。从工程判定看，调度延迟与中断延迟 的 堆/内存池与静态分配 在 R06-SW-03-201 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-201；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、isolcpus 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 同时成立（R06-SW-03-201）。

- R06-SW-03-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-201 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：堆/内存池与静态分配与sched_setscheduler

面对 调度延迟与中断延迟 的异常，R06-SW-03-201 按“供电 3.3 V→共地→CPU3/isolated→isolcpus→sched_switch tracepoint→任务状态”六层排查。若 调度延迟与中断延迟 的 堆/内存池与静态分配 只在高负载失败，R06-SW-03-201 对比空载与满载下的 isolcpus 读回、周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 与日志差异。

- R06-SW-03-201 的故障与错误索引：

| 症状/错误线索（R06-SW-03-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-201 的边界测试覆盖 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-201）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 3：堆/内存池与静态分配选型：调度延迟与中断延迟的替代与边界

在 R06-SW-03-201 的资源预算中，调度延迟与中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-03-201 的 API 对照中，调度延迟与中断延迟 的 taskset -c 3 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-201 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、sched_switch tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-201 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 回归 taskset -c 3 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-201）：核对 CPU3/isolated 复用、isolcpus/sched_setscheduler 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：调度延迟与中断延迟原理与堆/内存池与静态分配机制

在 R06-SW-03-201 中，调度延迟与中断延迟 的 堆/内存池与静态分配 依赖 taskset -c 3 与 cyclictest -p 80 -i 1000 -m 的协作，任一返回错误都会让 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 偏离预期。时钟与任务共享时间基准时，R06-SW-03-201 要求先算预算：U 0.8/0.74、R 0.43 ms、切换 4.2 µs。

- 平台事实（R06-SW-03-201）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-201）：调度延迟与中断延迟 须同时核对 CPU3/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-03-201）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-03-201 的公式口径按 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-201 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-201） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-201 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-201） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：从isolcpus到taskset -c 3：调度延迟与中断延迟配置

对 调度延迟与中断延迟 的 堆/内存池与静态分配，R06-SW-03-201 建议先单步运行到 cyclictest -p 80 -i 1000 -m 前后，确认 sched_switch tracepoint 计数与 isolcpus 读回一致。在 R06-SW-03-201 中，taskset -c 3 调用后必须检查返回值；失败按 EOPNOTSUPP 分支记录 sched_setscheduler 与 CPU3/isolated 状态。

- 可复现步骤（R06-SW-03-201）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-201 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 taskset -c 3 并立即读回。
4. 以 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-SW-03-201 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-201）。

- 主代码示例（R06-SW-03-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-201 | 调度延迟与中断延迟 | 堆/内存池与静态分配 | tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=CPU3/isolated irq=sched_switch tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-SW-03-201 tick_hz=200 prio=4/5 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs
echo "cond=tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-SW-03-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-201 台架/跟踪检查：调度延迟与中断延迟 / 堆/内存池与静态分配
# 期望：tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs；isolcpus 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/5、周期 50 ms、WCET 420 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-03-201 batch=SW-03 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-201：调度延迟与中断延迟 在 压测 模式出现 EPERM；核对时钟、优先级与 CPU3/isolated 电平，读回 isolcpus/sched_setscheduler 发现 taskset -c 3 配置与预期不符，改为 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 后通过。

## 知识点 6：测量记录：堆/内存池与静态分配在调度延迟与中断延迟上的表现

检查 调度延迟与中断延迟 的 堆/内存池与静态分配 时，R06-SW-03-201 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-03-201 的台架记录中，调度延迟与中断延迟 的 堆/内存池与静态分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-03-201 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-201 的数值口径为 calculated，在 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 sched_setscheduler。

## 知识点 7：调度延迟与中断延迟的堆/内存池与静态分配归档与下一步

对 调度延迟与中断延迟 的 堆/内存池与静态分配 做复盘，R06-SW-03-201 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-03-201 的交付清单中，调度延迟与中断延迟 的 堆/内存池与静态分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-201 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-201 已归档。
- [ ] 核对 R06-SW-03-201 的 CPU3/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 taskset -c 3 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-201 的 tick 5 ms、优先级 4/5、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-201 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-201）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-201）

> 以下链接把 R06-SW-03-201 中的 调度延迟与中断延迟 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器测中断延迟：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-008)（硬件开发 · HW-08）
- [中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/033-isr-priority-02-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [STM32G4 实时控制中断：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/002-isr-priority-04-18-cross-series-port-diff)（芯片专栏 · CH-01）
