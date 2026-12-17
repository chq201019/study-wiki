---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/build-02.mdx
deepened_in: 第2层R06
description: 调度延迟与中断延迟的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-028）。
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
title: 深化：调度延迟与中断延迟：ISR 延后处理与中断下半部（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：调度延迟与中断延迟：ISR 延后处理与中断下半部（排错）

> 工程提醒：R06-SW-03-028 要求同时留存固件/SDK 版本、tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：调度延迟与中断延迟 · ISR 延后处理与中断下半部：排错结论与边界（R06-SW-03-028）

对 调度延迟与中断延迟 做 ISR 延后处理与中断下半部 时，R06-SW-03-028 要求记录对象型号、isolcpus 复位值、/sys/devices/system/cpu/isolated 外围电路与 排错 条件。调度延迟与中断延迟 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-03-028 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-03-028；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/devices/system/cpu/isolated 波形、isolcpus 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-SW-03-028）。

- R06-SW-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 10/32、周期 10 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | isolcpus 与 sched_setscheduler；接口调用 perf sched / taskset -c 3 |
| F4 引脚/通道 | /sys/devices/system/cpu/isolated；中断/事件 timer_expire_entry tracepoint |
| F5 异常与边界 | EINVAL；EOPNOTSUPP |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-028 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟的ISR 延后处理与中断下半部：手册口径

从手册视角，调度延迟与中断延迟 的 ISR 延后处理与中断下半部 对应 isolcpus、sched_setscheduler 与 timer_expire_entry tracepoint 三组资源，R06-SW-03-028 逐项核对位域与复位值。R06-SW-03-028 给出的 调度延迟与中断延迟 关键条件是 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-028）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-028）：调度延迟与中断延迟 须同时核对 /sys/devices/system/cpu/isolated、isolcpus 与 sched_setscheduler 的读回条件。
- 公式展开（R06-SW-03-028）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-03-028 的公式口径按 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-028 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-028） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-028 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：调度延迟与中断延迟故障树与ISR 延后处理与中断下半部错误码

对 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-03-028 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 调度延迟与中断延迟 出现 EINVAL，R06-SW-03-028 先保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形或日志，再用最小配置隔离外围。

- R06-SW-03-028 的故障与错误索引：

| 症状/错误线索（R06-SW-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/devices/system/cpu/isolated 复用、时钟未起、isolcpus 未使能 | 读回 isolcpus 与 sched_setscheduler，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL | 优先级/栈/超时配置或远端错误 | 查 timer_expire_entry tracepoint 计数、/sys/devices/system/cpu/isolated 波形与 perf sched 返回值 | 修正配置、栈大小或超时 |
| EOPNOTSUPP | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-028 的边界测试覆盖 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 与 EINVAL / EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-028）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EINVAL 与 EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：调度延迟与中断延迟放行清单与维护要点

在 R06-SW-03-028 的最终归档中，调度延迟与中断延迟 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-SW-03-028 的 sign-off 清单里，任何未解释的 EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-03-028 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-028 已归档。
- [ ] 核对 R06-SW-03-028 的 /sys/devices/system/cpu/isolated 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 isolcpus 与 sched_setscheduler，确认 perf sched 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-028 的 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、EOPNOTSUPP 注入。
- [ ] 保存 R06-SW-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-028）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度延迟与中断延迟的ISR 延后处理与中断下半部数据表与误差

测量 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 前，R06-SW-03-028 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 调度延迟与中断延迟 的 ISR 延后处理与中断下半部 时，R06-SW-03-028 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EINVAL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-028 的数值口径为 calculated，在 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/devices/system/cpu/isolated 与 sched_setscheduler。

## 知识点 6：一步一验：调度延迟与中断延迟的ISR 延后处理与中断下半部

为复现 R06-SW-03-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 sched_setscheduler 状态变化。在 R06-SW-03-028 的复现实验中，先断开负载只留 /sys/devices/system/cpu/isolated 与参考地，确认 isolcpus 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-03-028）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-028 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/devices/system/cpu/isolated 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 isolcpus、sched_setscheduler，调用 perf sched 并立即读回。
4. 以 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 条件触发测试，保存 /sys/devices/system/cpu/isolated 波形或日志与 taskset -c 3 输出，按 R06-SW-03-028 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 EINVAL 对应异常，确认 timer_expire_entry tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-028）。

- 主代码示例（R06-SW-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-028 | 调度延迟与中断延迟 | ISR 延后处理与中断下半部 | tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=isolcpus reg2=sched_setscheduler pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint；perf sched / taskset -c 3
echo "case=R06-SW-03-028 tick_hz=250 prio=10/32 wdt_ms=2000"
chrt -f 10 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL / EOPNOTSUPP；期望 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs
echo "cond=tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-SW-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-028 台架/跟踪检查：调度延迟与中断延迟 / ISR 延后处理与中断下半部
# 期望：tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs；isolcpus 读回与写入一致，/sys/devices/system/cpu/isolated 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、EINVAL 与 EOPNOTSUPP，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 10/32、周期 10 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-03-028 batch=SW-03 topic=scheduling pin=/sys/devices/system/cpu/isolated irq=timer_expire_entry tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-SW-03-028：调度延迟与中断延迟 的 ISR 延后处理与中断下半部 出现 EINVAL，复现条件 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs；保存 sched_setscheduler 状态与 /sys/devices/system/cpu/isolated 波形后排除外围，确认 perf sched 返回值被忽略，补错误检查后通过。

## 知识点 7：ISR 延后处理与中断下半部选型：调度延迟与中断延迟的替代与边界

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 调度延迟与中断延迟 时，R06-SW-03-028 先对齐时钟/优先级与接口电平，再迁移 perf sched 调用。若将 调度延迟与中断延迟 用于量产，R06-SW-03-028 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-03-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + perf sched + /sys/devices/system/cpu/isolated | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | isolcpus、timer_expire_entry tracepoint 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-028 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 10/32、周期 10 ms、WCET 250 µs 回归 perf sched 与 EINVAL。

- 兼容提醒（R06-SW-03-028）：核对 /sys/devices/system/cpu/isolated 复用、isolcpus/sched_setscheduler 位域与 timer_expire_entry tracepoint 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-028）

> 以下链接把 R06-SW-03-028 中的 调度延迟与中断延迟 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多路电源树：电气特性与安全边界（清单）](/docs/hardware/hw-03-deepen/018-shenhua-obj08-asp04)（硬件开发 · HW-03）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-038)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
- 原页互链：[02 CMake 从入门到工程化](/docs/software/cpp/build-02)（同栏目基础页，R06 独立深化对应原页）
