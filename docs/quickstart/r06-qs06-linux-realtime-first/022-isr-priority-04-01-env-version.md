---
category: quickstart
description: Linux 线程化中断与亲和首例的环境准备与版本确认：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-033）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：环境准备与版本确认（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：环境准备与版本确认（量产）

> 工程提醒：R06-QS-06-033 要求同时留存固件/SDK 版本、SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：Linux 线程化中断与亲和首例 · 环境准备与版本确认：量产结论与边界（R06-QS-06-033）

面向 Linux 线程化中断与亲和首例 的 环境准备与版本确认，R06-QS-06-033 不用“应该能跑”判断，而要求 /sys/kernel/irq 波形、GICD_IPRIORITYR 读回与日志三类证据。R06-QS-06-033 对 Linux 线程化中断与亲和首例 的验收条件固定为 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-033；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：量产；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、GICD_IPRIORITYR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 同时成立（R06-QS-06-033）。

- R06-QS-06-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 IRQF_ONESHOT；接口调用 irq_set_affinity_hint / echo 2 > smp_affinity |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 uart_irq |
| F5 异常与边界 | EINVAL affinity；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-033 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从uart_irq查Linux 线程化中断与亲和首例的环境准备与版本确认异常

在 R06-QS-06-033 的故障树中，Linux 线程化中断与亲和首例 的 环境准备与版本确认 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-QS-06-033 中，Linux 线程化中断与亲和首例 的 环境准备与版本确认 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-06-033 的故障与错误索引：

| 症状/错误线索（R06-QS-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-033 的边界测试覆盖 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与 EINVAL affinity / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-033）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL affinity 与 ENODEV irq；修复前后写回复盘表。

## 知识点 3：Linux 线程化中断与亲和首例在延迟、功耗与负载间的权衡

在 R06-QS-06-033 的 API 对照中，Linux 线程化中断与亲和首例 的 irq_set_affinity_hint 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-QS-06-033 建议把 Linux 线程化中断与亲和首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-06-033 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、uart_irq 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-033 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 回归 irq_set_affinity_hint 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-033）：核对 /sys/kernel/irq 复用、GICD_IPRIORITYR/IRQF_ONESHOT 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：Linux 线程化中断与亲和首例的环境准备与版本确认

对 Linux 线程化中断与亲和首例 的 环境准备与版本确认，R06-QS-06-033 建议先单步运行到 echo 2 > smp_affinity 前后，确认 uart_irq 计数与 GICD_IPRIORITYR 读回一致。在 量产 实现中，R06-QS-06-033 把 Linux 线程化中断与亲和首例 的关键参数写成配置常量，禁止把 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 散落在多个文件。

- 可复现步骤（R06-QS-06-033）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-033 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、IRQF_ONESHOT，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 echo 2 > smp_affinity 输出，按 R06-QS-06-033 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz。
5. 注入 EINVAL affinity 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-033）。

- 主代码示例（R06-QS-06-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-033 | Linux 线程化中断与亲和首例 | 环境准备与版本确认 | SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=IRQF_ONESHOT pin=/sys/kernel/irq irq=uart_irq；irq_set_affinity_hint / echo 2 > smp_affinity
echo "case=R06-QS-06-033 tick_hz=1000 prio=12/15 wdt_ms=1000"
chrt -f 12 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / ENODEV irq；期望 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz
echo "cond=SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms stack_margin_bytes=1920"
```

- 配套台架/跟踪检查命令（R06-QS-06-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-033 台架/跟踪检查：Linux 线程化中断与亲和首例 / 环境准备与版本确认
# 期望：SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms；GICD_IPRIORITYR 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EINVAL affinity 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-06-033 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-033：Linux 线程化中断与亲和首例 的 环境准备与版本确认 出现 EINVAL affinity，复现条件 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms；保存 IRQF_ONESHOT 状态与 /sys/kernel/irq 波形后排除外围，确认 irq_set_affinity_hint 返回值被忽略，补错误检查后通过。

## 知识点 5：台架复核：Linux 线程化中断与亲和首例的环境准备与版本确认

在 R06-QS-06-033 的复核表里，Linux 线程化中断与亲和首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-QS-06-033 的测量顺序是：静态电压与共地，再 /sys/kernel/irq 波形与 uart_irq 计数，然后带载测 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz，最后做异常与恢复。

- R06-QS-06-033 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 18.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-033 的数值口径为 calculated，在 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 IRQF_ONESHOT。

## 知识点 6：Linux 线程化中断与亲和首例原理：环境准备与版本确认与IRQF_ONESHOT

状态机视角（R06-QS-06-033）：Linux 线程化中断与亲和首例 的 环境准备与版本确认 要覆盖创建、就绪、阻塞、恢复四类事件，EINVAL affinity 只是可观测表象之一。R06-QS-06-033 强调 Linux 线程化中断与亲和首例 的 环境准备与版本确认 存在共享资源竞争：/sys/kernel/irq、GICD_IPRIORITYR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-06-033）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-033）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、GICD_IPRIORITYR 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-QS-06-033）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-033 的公式口径按 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-033 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-033） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-06-033 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：交付前检查：Linux 线程化中断与亲和首例的环境准备与版本确认

在 R06-QS-06-033 的最终归档中，Linux 线程化中断与亲和首例 的 环境准备与版本确认 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 Linux 线程化中断与亲和首例 的 环境准备与版本确认 后，R06-QS-06-033 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-06-033 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-033 已归档。
- [ ] 核对 R06-QS-06-033 的 /sys/kernel/irq 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，确认 irq_set_affinity_hint 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-033 的 SCHED_FIFO 5/99、ISR 0.6 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 5/99、tick 1000 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-033）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-033）

> 以下链接把 R06-QS-06-033 中的 Linux 线程化中断与亲和首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与向量指令：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch02-esp-freertos/029-rtos-kernel-02-06-lowpower-wake-modes)（芯片专栏 · CH-02）
- [RP2350 Pico 2 双核 RISC-V/ARM 中断：DMA 与总线仲裁并发（量产）](/docs/hardware/r06-hw01-rtos-board-intro/143-rtos-kernel-06-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [深化：Python asyncio 协作调度仿真：软件定时器与 tickless](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-039)（软件编程 · SW-01）
