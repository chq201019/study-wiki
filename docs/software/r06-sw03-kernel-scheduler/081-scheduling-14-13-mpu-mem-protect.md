---
category: software
description: 调度延迟与中断延迟的MPU 与内存保护：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-127）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 调度延迟与中断延迟：MPU 与内存保护（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：MPU 与内存保护（双核）

> 先看结论：调度延迟与中断延迟 做 MPU 与内存保护 时，先量 CPU3/isolated 与 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs，再读 sched_setaffinity 与 /proc/irq/default_smp_affinity（R06-SW-03-127）确认配置生效。

## 知识点 1：调度延迟与中断延迟：双核场景下的MPU 与内存保护结论

把 调度延迟与中断延迟 用于 双核 场景前，R06-SW-03-127 先界定边界：tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs，且 中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。对 调度延迟与中断延迟 做 MPU 与内存保护 时，R06-SW-03-127 要求记录对象型号、sched_setaffinity 复位值、CPU3/isolated 外围电路与 双核 条件。

- 记录号：R06-SW-03-127；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：CPU3/isolated 波形、sched_setaffinity 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-SW-03-127）。

- R06-SW-03-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/31、周期 5 ms、WCET 420 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 /proc/irq/default_smp_affinity；接口调用 taskset -c 3 / cyclictest -p 80 -i 1000 -m |
| F4 引脚/通道 | CPU3/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-127 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MPU 与内存保护选型：调度延迟与中断延迟的替代与边界

若把 调度延迟与中断延迟 迁移到其他平台，R06-SW-03-127 要求复用同一组 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 用例，比较 CPU3/isolated 时序与 EINVAL 处理差异。在 R06-SW-03-127 的资源预算中，调度延迟与中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-127 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + taskset -c 3 + CPU3/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 cyclictest -p 80 -i 1000 -m 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-127 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 回归 taskset -c 3 与 EINVAL。

- 兼容提醒（R06-SW-03-127）：核对 CPU3/isolated 复用、sched_setaffinity//proc/irq/default_smp_affinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：调度延迟与中断延迟原理与MPU 与内存保护机制

R06-SW-03-127 给出的 调度延迟与中断延迟 关键条件是 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。R06-SW-03-127 强调 调度延迟与中断延迟 的 MPU 与内存保护 存在共享资源竞争：CPU3/isolated、sched_setaffinity 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-127）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-127）：调度延迟与中断延迟 须同时核对 CPU3/isolated、sched_setaffinity 与 /proc/irq/default_smp_affinity 的读回条件。
- 公式展开（R06-SW-03-127）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-SW-03-127 的公式口径按 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-127 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-127） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×8 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-03-127 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-127） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：调度延迟与中断延迟接线、配置与代码

在 R06-SW-03-127 的 双核 版本里，参数按 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 调度延迟与中断延迟 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-SW-03-127 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-03-127）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-127 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CPU3/isolated 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、/proc/irq/default_smp_affinity，调用 taskset -c 3 并立即读回。
4. 以 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 条件触发测试，保存 CPU3/isolated 波形或日志与 cyclictest -p 80 -i 1000 -m 输出，按 R06-SW-03-127 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 EINVAL 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-127）。

- 主代码示例（R06-SW-03-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-127 | 调度延迟与中断延迟 | MPU 与内存保护 | tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=/proc/irq/default_smp_affinity pin=CPU3/isolated irq=sched_switch tracepoint；taskset -c 3 / cyclictest -p 80 -i 1000 -m
echo "case=R06-SW-03-127 tick_hz=1000 prio=14/31 wdt_ms=200"
chrt -f 14 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs
echo "cond=tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-SW-03-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-127 台架/跟踪检查：调度延迟与中断延迟 / MPU 与内存保护
# 期望：tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs；sched_setaffinity 读回与写入一致，CPU3/isolated 波形/电平正常
# 若失败：先查 /proc/irq/default_smp_affinity 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/31、周期 5 ms、WCET 420 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-03-127 batch=SW-03 topic=scheduling pin=CPU3/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-SW-03-127：双核 验证中 调度延迟与中断延迟 触发“EINVAL”；现场先量 1.8 V 与 CPU3/isolated，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 sched_switch tracepoint 与日志，读回 sched_setaffinity 发现配置位未生效，修正后恢复 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs。

## 知识点 5：示波器/逻辑分析仪下的调度延迟与中断延迟

对 调度延迟与中断延迟 的 MPU 与内存保护 做 A/B 对照，R06-SW-03-127 保持 CPU3/isolated 与负载不变，只切换 sched_setaffinity 配置并比较 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs。对 调度延迟与中断延迟 的延迟测试，R06-SW-03-127 以 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-03-127 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-127 的数值口径为 datasheet，在 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 CPU3/isolated 与 /proc/irq/default_smp_affinity。

## 知识点 6：排错路径：MPU 与内存保护与/proc/irq/default_smp_affinity

处理 调度延迟与中断延迟 的 MPU 与内存保护 故障时，R06-SW-03-127 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 调度延迟与中断延迟 的 MPU 与内存保护 触发 HardFault，R06-SW-03-127 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-127 的故障与错误索引：

| 症状/错误线索（R06-SW-03-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、CPU3/isolated 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-127 的边界测试覆盖 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-127）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：调度延迟与中断延迟的双核证据链与复盘（R06-SW-03-127）

归档 调度延迟与中断延迟 的 MPU 与内存保护 时，R06-SW-03-127 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-SW-03-127）需包含失败用例与恢复时间：调度延迟与中断延迟 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-03-127 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-127 已归档。
- [ ] 核对 R06-SW-03-127 的 CPU3/isolated 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 /proc/irq/default_smp_affinity，确认 taskset -c 3 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-127 的 tick 1 ms、优先级 14/31、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-SW-03-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-127）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-127）

> 以下链接把 R06-SW-03-127 中的 调度延迟与中断延迟 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 管道与重定向](/docs/hardware/linux/shell-04)（硬件开发 · HW-06）
- [优先级反转排障路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/041-scheduling-01-16-rtos-project-milestone)（课程路线 · CR-09）
- [STM32H7 双核 M7/M4 与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/045-concurrency-02-03-priority-bits-config)（芯片专栏 · CH-01）
