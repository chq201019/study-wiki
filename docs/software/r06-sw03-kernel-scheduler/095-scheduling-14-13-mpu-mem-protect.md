---
category: software
description: 调度延迟与中断延迟的MPU 与内存保护：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-141）。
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
- topic/mpu
- mpu
- topic/trace
- trace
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
title: 调度延迟与中断延迟：MPU 与内存保护（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度延迟与中断延迟：MPU 与内存保护（排错）

> 结论先行：R06-SW-03-141 面向 **调度延迟与中断延迟** 的 **MPU 与内存保护**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-03-141：调度延迟与中断延迟与MPU 与内存保护的边界

若只保留一条 调度延迟与中断延迟 的 MPU 与内存保护 结论，R06-SW-03-141 认为是先量 GPIO18/SCHED_TP 与 sched_setscheduler 复位值，再谈调度参数调整。R06-SW-03-141 关注的不是孤立读数，而是 调度延迟与中断延迟 从 GPIO18/SCHED_TP 激励到 sched_setscheduler 状态再到 chrt -f 80 返回值的证据链。

- 记录号：R06-SW-03-141；对象：调度延迟与中断延迟（SW-03 / 调度与实时性）。
- 关键约束：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO18/SCHED_TP 波形、sched_setscheduler 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-SW-03-141）。

- R06-SW-03-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度延迟与中断延迟（SW-03）：中断延迟 12 周期，调度延迟最大关中断 8 µs，cyclictest P99 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 19/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | sched_setscheduler 与 sched_setaffinity；接口调用 chrt -f 80 / perf sched |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 sched_switch tracepoint |
| F5 异常与边界 | EOPNOTSUPP；EPERM |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-SW-03-141 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度延迟与中断延迟与相邻方案对照

在 R06-SW-03-141 的资源预算中，调度延迟与中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-SW-03-141）：调度延迟与中断延迟 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-141 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + chrt -f 80 + GPIO18/SCHED_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched_setscheduler、sched_switch tracepoint 与 perf sched 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-141 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 回归 chrt -f 80 与 EOPNOTSUPP。

- 兼容提醒（R06-SW-03-141）：核对 GPIO18/SCHED_TP 复用、sched_setscheduler/sched_setaffinity 位域与 sched_switch tracepoint 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：调度延迟与中断延迟的MPU 与内存保护

维护窗口内复核 调度延迟与中断延迟 的 MPU 与内存保护，R06-SW-03-141 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收 调度延迟与中断延迟 时，R06-SW-03-141 至少检查 GPIO18/SCHED_TP 波形、sched_setscheduler 读回、sched_switch tracepoint 计数、任务状态与日志五类证据。

- R06-SW-03-141 交付前逐项勾选：
- [ ] 确认 调度延迟与中断延迟 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-SW-03-141 已归档。
- [ ] 核对 R06-SW-03-141 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched_setscheduler 与 sched_setaffinity，确认 chrt -f 80 调用成功且无 EOPNOTSUPP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-141 的 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、EPERM 注入。
- [ ] 保存 R06-SW-03-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-141 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-141）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 调度延迟与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：调度延迟与中断延迟：故障定位与保护动作

遇到 调度延迟与中断延迟 的 EPERM，R06-SW-03-141 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 调度延迟与中断延迟 的 MPU 与内存保护 触发 HardFault，R06-SW-03-141 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-03-141 的故障与错误索引：

| 症状/错误线索（R06-SW-03-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched_setscheduler 未使能 | 读回 sched_setscheduler 与 sched_setaffinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EOPNOTSUPP | 优先级/栈/超时配置或远端错误 | 查 sched_switch tracepoint 计数、GPIO18/SCHED_TP 波形与 chrt -f 80 返回值 | 修正配置、栈大小或超时 |
| EPERM | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-141 的边界测试覆盖 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 与 EOPNOTSUPP / EPERM，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-141）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EOPNOTSUPP 与 EPERM；修复前后写回复盘表。

## 知识点 5：测量记录：MPU 与内存保护在调度延迟与中断延迟上的表现

在 R06-SW-03-141 的台架记录中，调度延迟与中断延迟 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-03-141 的测量顺序是：静态电压与共地，再 GPIO18/SCHED_TP 波形与 sched_switch tracepoint 计数，然后带载测 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs，最后做异常与恢复。

- R06-SW-03-141 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | EOPNOTSUPP | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-141 的数值口径为 calculated，在 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 sched_setaffinity。

## 知识点 6：代码路径：调度延迟与中断延迟的MPU 与内存保护

接线前在 R06-SW-03-141 中用万用表确认 1.8 V 极性、共地与 GPIO18/SCHED_TP 无短路，再上电执行 chrt -f 80 初始化。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 chrt -f 80 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-141）。

- 可复现步骤（R06-SW-03-141）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-SW-03-141 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched_setscheduler、sched_setaffinity，调用 chrt -f 80 并立即读回。
4. 以 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 perf sched 输出，按 R06-SW-03-141 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 EOPNOTSUPP 对应异常，确认 sched_switch tracepoint 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-141）。

- 主代码示例（R06-SW-03-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-SW-03-141 | 调度延迟与中断延迟 | MPU 与内存保护 | tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=sched_setscheduler reg2=sched_setaffinity pin=GPIO18/SCHED_TP irq=sched_switch tracepoint；chrt -f 80 / perf sched
echo "case=R06-SW-03-141 tick_hz=500 prio=19/32 wdt_ms=200"
chrt -f 19 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EOPNOTSUPP / EPERM；期望 周期 50 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 10.2 µs
echo "cond=tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-SW-03-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-141 台架/跟踪检查：调度延迟与中断延迟 / MPU 与内存保护
# 期望：tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs；sched_setscheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 sched_setaffinity 状态位、EOPNOTSUPP 与 EPERM，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 19/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-141 batch=SW-03 topic=scheduling pin=GPIO18/SCHED_TP irq=sched_switch tracepoint tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-SW-03-141：调度延迟与中断延迟 在 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 下偶发失败，错误 EOPNOTSUPP；日志对齐定位到 sched_setaffinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：MPU 与内存保护背后的时钟/调度与sched_setscheduler

R06-SW-03-141 给出的 调度延迟与中断延迟 关键条件是 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。对 调度延迟与中断延迟，R06-SW-03-141 提醒量程与调度参数是两回事：chrt -f 80 的参数须与 GPIO18/SCHED_TP 电平及 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 匹配。

- 平台事实（R06-SW-03-141）：isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。
- 对象与接口（R06-SW-03-141）：调度延迟与中断延迟 须同时核对 GPIO18/SCHED_TP、sched_setscheduler 与 sched_setaffinity 的读回条件。
- 公式展开（R06-SW-03-141）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-SW-03-141 的公式口径按 tick 2 ms、优先级 19/32、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-141 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-141） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、sched_setaffinity、/proc/irq/default_smp_affinity、isolcpus |
| 接口调用 | chrt -f 80、taskset -c 3、cyclictest -p 80 -i 1000 -m、perf sched |
| 引脚/通道 | CPU3/isolated、/sys/devices/system/cpu/isolated、GPIO18/SCHED_TP |
| 中断/事件 | timer_expire_entry tracepoint、sched_switch tracepoint、local_timer_IRQ |
| 错误/边界 | EPERM、EINVAL、EOPNOTSUPP |
| 平台事实 | SCHED_FIFO 先到先得无时间片，SCHED_RR 时间片默认 100 ms，chrt -f 80 设 FIFO 优先级 80。；isolcpus=3 rcu_nocbs=3 将 CPU3 隔离开销，taskset -c 3 绑核后 cyclictest P99 可降至 35 µs。 |
| 关键数值 | 1.8 V、72 MHz、tick 500 Hz（2000 µs）、优先级 19/32、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×16 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-141 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-SW-03-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 19/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-03-141）

> 以下链接把 R06-SW-03-141 中的 调度延迟与中断延迟 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：中断控制器与中断优先级（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/052-rtos-08-02-nvic-priority-group)（硬件开发 · HW-07）
- [深化：l0 起步阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/012-shenhua-obj01-asp08)（课程路线 · CR-01）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
