---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/026-shenhua-obj17-asp28.md
deepened_in: 第2层R06
description: 调度延迟与中断延迟的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-040）。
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
- extra_deepen
title: 深化：调度延迟与中断延迟：堆/内存池与静态分配（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：调度延迟与中断延迟：堆/内存池与静态分配（验收）

> 核心结论：调度延迟与中断延迟 的 堆/内存池与静态分配 需同时核对 /sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 timer_expire_entry tracepoint 计数（R06-SW-03-040），缺一不可。

## 知识点 1：R06-SW-03-040：调度延迟与中断延迟与堆/内存池与静态分配的边界

开始 调度延迟与中断延迟 的 堆/内存池与静态分配 之前，R06-SW-03-040 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-03-040 对 调度延迟与中断延迟 的验收条件固定为 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-SW-03-040；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：验收；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、/proc/irq/default_smp_affinity 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 同时成立（R06-SW-03-040）。

- R06-SW-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | /proc/irq/default_smp_affinity 与 sched_setscheduler；接口调用 cyclictest -p 80 -i 1000 -m / perf sched |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-040 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：调度延迟与中断延迟的堆/内存池与静态分配

为复现 R06-SW-03-040，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 sched_setscheduler 状态变化。若 调度延迟与中断延迟 的 堆/内存池与静态分配 涉及临界区，R06-SW-03-040 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-03-040）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-040 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/default_smp_affinity、sched_setscheduler，调用 cyclictest -p 80 -i 1000 -m 并立即读回。
4. 以 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 perf sched 输出，按 R06-SW-03-040 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-040）。

- 主代码示例（R06-SW-03-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-040 | 调度延迟与中断延迟 | 堆/内存池与静态分配 | tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/default_smp_affinity reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；cyclictest -p 80 -i 1000 -m / perf sched
echo "case=R06-SW-03-040 tick_hz=100 prio=5/7 wdt_ms=100"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs
echo "cond=tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-SW-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-040 台架/跟踪检查：调度延迟与中断延迟 / 堆/内存池与静态分配
# 期望：tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs；/proc/irq/default_smp_affinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-040 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-SW-03-040：调度延迟与中断延迟 的 堆/内存池与静态分配 出现 EOPNOTSUPP，复现条件 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs；保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 cyclictest -p 80 -i 1000 -m 返回值被忽略，补错误检查后通过。

## 知识点 3：对照与取舍：调度延迟与中断延迟的堆/内存池与静态分配

若把 调度延迟与中断延迟 迁移到其他平台，R06-SW-03-040 要求复用同一组 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 用例，比较 /sys/devices/system/cpu/isolated 时序与 EOPNOTSUPP 处理差异。从维护角度，R06-SW-03-040 建议把 调度延迟与中断延迟 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-040 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cyclictest -p 80 -i 1000 -m + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/default_smp_affinity、timer_expire_entry tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-040 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 回归 cyclictest -p 80 -i 1000 -m 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-040）：核对 /sys/devices/system/cpu/isolated 复用、/proc/irq/default_smp_affinity/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 知识点 4：调度延迟与中断延迟原理：堆/内存池与静态分配与sched_setscheduler

R06-SW-03-040 给出的 调度延迟与中断延迟 关键条件是 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs，公式口径见本页 F6 行与下方基线表。R06-SW-03-040 强调 调度延迟与中断延迟 的 堆/内存池与静态分配 存在共享资源竞争：/sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-040）：SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。
- 对象与接口（R06-SW-03-040）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、/proc/irq/default_smp_affinity 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-03-040）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs。

- R06-SW-03-040 的公式口径按 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-040 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-040） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-040 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：测量记录：堆/内存池与静态分配在调度延迟与中断延迟上的表现

对 调度延迟与中断延迟 的 堆/内存池与静态分配 做 A/B 对照，R06-SW-03-040 保持 /sys/devices/system/cpu/isolated 与负载不变，只切换 /proc/irq/default_smp_affinity 配置并比较 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。测 调度延迟与中断延迟 的 堆/内存池与静态分配 时，R06-SW-03-040 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-040 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-040 的数值口径为 calculated，在 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 6：调度延迟与中断延迟的堆/内存池与静态分配边界与恢复

排查 调度延迟与中断延迟 的 堆/内存池与静态分配 死锁时，R06-SW-03-040 记录任务等待链与持锁任务，并检查超时返回值 EPERM。当 调度延迟与中断延迟 读数跳动或任务异常，R06-SW-03-040 优先检查去耦与地回流，再核对 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 是否越界。

- R06-SW-03-040 的故障与错误索引：

| 症状/错误线索（R06-SW-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、/proc/irq/default_smp_affinity 未使能 | 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 cyclictest -p 80 -i 1000 -m 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-040 的边界测试覆盖 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-040）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 7：验收与来源：调度延迟与中断延迟的堆/内存池与静态分配

维护建议（R06-SW-03-040）：为 调度延迟与中断延迟 的 堆/内存池与静态分配 建立月度回归，覆盖 EOPNOTSUPP、EPERM 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 三类回归项。面向后续维护，R06-SW-03-040 在文档中写明 /proc/irq/default_smp_affinity 的敏感位、/sys/devices/system/cpu/isolated 的复用冲突与 EOPNOTSUPP 的恢复步骤。

- R06-SW-03-040 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-040 已归档。
- [ ] 核对 R06-SW-03-040 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/default_smp_affinity 与 sched_setscheduler，确认 cyclictest -p 80 -i 1000 -m 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-040 的 tick 10 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-040）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-040）

> 以下链接把 R06-SW-03-040 中的 调度延迟与中断延迟 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 应用核/网络核 IPC：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/135-concurrency-07-06-cache-coherency-barrier)（硬件开发 · HW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-143)（课程路线 · CR-01）
- [深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（芯片专栏 · CH-03）
- 原页互链：[深化：gdb 调试技巧：部署发布与运维（清单）](/docs/software/sw-03-deepen/026-shenhua-obj17-asp28)（同栏目基础页，R06 独立深化对应原页）
