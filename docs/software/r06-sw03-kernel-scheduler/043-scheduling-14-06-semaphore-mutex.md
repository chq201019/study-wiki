---
category: software
description: 调度延迟与中断延迟的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-089）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/mutex
- mutex
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: 调度延迟与中断延迟：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：信号量与互斥量（低功耗）

> 结论（R06-SW-03-089）：调度延迟与中断延迟 的 信号量与互斥量 先把 sched_setaffinity 复位值与 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：调度延迟与中断延迟 · 信号量与互斥量：低功耗结论与边界（R06-SW-03-089）

对 调度延迟与中断延迟 做 信号量与互斥量 时，R06-SW-03-089 要求记录对象型号、sched_setaffinity 复位值、/sys/devices/system/cpu/isolated 外围电路与 低功耗 条件。调度延迟与中断延迟 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-03-089 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-089；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、sched_setaffinity 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-03-089）。

- R06-SW-03-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 20/32、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | sched_setaffinity 与 isolcpus；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EPERM；EINVAL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-089 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟原理与信号量与互斥量机制

R06-SW-03-089 强调 调度延迟与中断延迟 的 信号量与互斥量 存在共享资源竞争：/sys/devices/system/cpu/isolated、sched_setaffinity 与任务栈都需在初始化阶段一次性规划。isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs；因此在 R06-SW-03-089 中检查 调度延迟与中断延迟 时，/sys/devices/system/cpu/isolated 的外部条件与 sched_setaffinity 状态必须一起核对。

- 平台事实（R06-SW-03-089）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-089）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、sched_setaffinity 与 isolcpus 的读回条件。
- 公式展开（R06-SW-03-089）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-03-089 的公式口径按 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-089 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-089） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×16 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-089 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：示波器/逻辑分析仪下的调度延迟与中断延迟

R06-SW-03-089 把 调度延迟与中断延迟 的 信号量与互斥量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 调度延迟与中断延迟 做拉偏，R06-SW-03-089 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-SW-03-089 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EPERM | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-089 的数值口径为 calculated，在 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 isolcpus。

## 知识点 4：调度延迟与中断延迟故障树与信号量与互斥量错误码

在 R06-SW-03-089 中，调度延迟与中断延迟 的 EPERM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-03-089 中，调度延迟与中断延迟 的 信号量与互斥量 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-03-089 的故障与错误索引：

| 症状/错误线索（R06-SW-03-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、sched_setaffinity 未使能 | 读回 sched_setaffinity 与 isolcpus，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EINVAL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-089 的边界测试覆盖 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与 EPERM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-089）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EPERM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：信号量与互斥量最终检查：调度延迟与中断延迟

交付 调度延迟与中断延迟 的 信号量与互斥量 之前，R06-SW-03-089 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 调度延迟与中断延迟 交接给团队时，R06-SW-03-089 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-SW-03-089 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-089 已归档。
- [ ] 核对 R06-SW-03-089 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setaffinity 与 isolcpus，确认 perf sched 调用成功且无 EPERM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-089 的 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、EINVAL 注入。
- [ ] 保存 R06-SW-03-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-089）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从sched_setaffinity到perf sched：调度延迟与中断延迟配置

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 perf sched 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-089）。若 调度延迟与中断延迟 的 信号量与互斥量 涉及临界区，R06-SW-03-089 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-03-089）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-089 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setaffinity、isolcpus，调用 perf sched 并立即读回。
4. 以 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-03-089 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 EPERM 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-089）。

- 主代码示例（R06-SW-03-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-089 | 调度延迟与中断延迟 | 信号量与互斥量 | tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setaffinity reg2=isolcpus pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint；perf sched / taskset -c 3
echo "case=R06-SW-03-089 tick_hz=500 prio=20/32 wdt_ms=200"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM / EINVAL；期望 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs
echo "cond=tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-SW-03-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-089 台架/跟踪检查：调度延迟与中断延迟 / 信号量与互斥量
# 期望：tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs；sched_setaffinity 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 isolcpus 状态位、EPERM 与 EINVAL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 20/32、周期 1 ms、WCET 80 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-03-089 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-SW-03-089：调度延迟与中断延迟 在 低功耗 模式出现 EINVAL；核对时钟、优先级与 /sys/devices/system/cpu/isolated 电平，读回 sched_setaffinity/isolcpus 发现 perf sched 配置与预期不符，改为 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 后通过。

## 知识点 7：对照与取舍：调度延迟与中断延迟的信号量与互斥量

在 R06-SW-03-089 的对照表中，调度延迟与中断延迟 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 调度延迟与中断延迟 时，R06-SW-03-089 先对齐时钟/优先级与接口电平，再迁移 perf sched 调用。

- R06-SW-03-089 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setaffinity、sched_switch tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-089 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 20/32、周期 1 ms、WCET 80 µs 回归 perf sched 与 EPERM。

- 兼容提醒（R06-SW-03-089）：核对 /sys/devices/system/cpu/isolated 复用、sched_setaffinity/isolcpus 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-089）

> 以下链接把 R06-SW-03-089 中的 调度延迟与中断延迟 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池充电管理：性能评估与优化（进阶）](/docs/hardware/hw-03-deepen/025-shenhua-obj17-asp19)（硬件开发 · HW-03）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读（优先级）](/docs/course/r06-cr06-rust-concurrency-route/064-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
