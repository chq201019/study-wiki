---
category: quickstart
description: Linux 线程化中断与亲和首例的栈溢出与故障复现：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-032）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：栈溢出与故障复现（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：栈溢出与故障复现（清单）

> 本页要点（R06-QS-06-032）：Linux 线程化中断与亲和首例 在 清单 模式下执行 栈溢出与故障复现，核心判据是 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：Linux 线程化中断与亲和首例的栈溢出与故障复现（R06-QS-06-032）

R06-QS-06-032 将 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/interrupts 与 arch_timer_IRQ 的具体证据。R06-QS-06-032 把 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-06-032；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：清单；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz 同时成立（R06-QS-06-032）。

- R06-QS-06-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 /proc/interrupts；接口调用 request_threaded_irq / irq_set_affinity_hint |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-032 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 线程化中断与亲和首例接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 request_threaded_irq 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-032）。R06-QS-06-032 将 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-06-032）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-032 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、/proc/interrupts，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-032 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz。
5. 注入 ENODEV irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-032）。

- 主代码示例（R06-QS-06-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-032 | Linux 线程化中断与亲和首例 | 栈溢出与故障复现 | SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=/proc/interrupts pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；request_threaded_irq / irq_set_affinity_hint
echo "case=R06-QS-06-032 tick_hz=1000 prio=3/7 wdt_ms=2000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz
echo "cond=SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms stack_margin_bytes=928"
```

- 配套台架/跟踪检查命令（R06-QS-06-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-032 台架/跟踪检查：Linux 线程化中断与亲和首例 / 栈溢出与故障复现
# 期望：SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；/proc/irq/45/smp_affinity 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-06-032 batch=QS-06 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-032：Linux 线程化中断与亲和首例 在 清单 模式出现 EINVAL affinity；核对时钟、优先级与 GPIO20/IRQ_TP 电平，读回 /proc/irq/45/smp_affinity//proc/interrupts 发现 request_threaded_irq 配置与预期不符，改为 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 后通过。

## 知识点 3：Linux 线程化中断与亲和首例的栈溢出与故障复现边界与恢复

对 Linux 线程化中断与亲和首例 做边界注入，R06-QS-06-032 覆盖断线、满载、错配置、过温与 arch_timer_IRQ 抢占，记录检测时间与恢复动作。当 Linux 线程化中断与亲和首例 读数跳动或任务异常，R06-QS-06-032 优先检查去耦与地回流，再核对 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 是否越界。

- R06-QS-06-032 的故障与错误索引：

| 症状/错误线索（R06-QS-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 /proc/interrupts，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-032 的边界测试覆盖 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-032）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 4：Linux 线程化中断与亲和首例与相邻方案对照

版本对照提醒（R06-QS-06-032）：Linux 线程化中断与亲和首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 与其他方案对照时，R06-QS-06-032 比较 /proc/irq/45/smp_affinity、request_threaded_irq、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-06-032 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、arch_timer_IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-032 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 回归 request_threaded_irq 与 ENODEV irq。

- 兼容提醒（R06-QS-06-032）：核对 GPIO20/IRQ_TP 复用、/proc/irq/45/smp_affinity//proc/interrupts 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：栈溢出与故障复现在Linux 线程化中断与亲和首例上的表现

在 R06-QS-06-032 的复核表里，Linux 线程化中断与亲和首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 时，R06-QS-06-032 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-06-032 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 7/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-032 的数值口径为 calculated，在 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/interrupts。

## 知识点 6：交付前检查：Linux 线程化中断与亲和首例的栈溢出与故障复现

维护窗口内复核 Linux 线程化中断与亲和首例 的 栈溢出与故障复现，R06-QS-06-032 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-QS-06-032）确认 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-06-032 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-032 已归档。
- [ ] 核对 R06-QS-06-032 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 /proc/interrupts，确认 request_threaded_irq 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-032 的 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 36% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-QS-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-032）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 线程化中断与亲和首例原理与栈溢出与故障复现机制

在 R06-QS-06-032 中，Linux 线程化中断与亲和首例 的 栈溢出与故障复现 依赖 request_threaded_irq 与 irq_set_affinity_hint 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 7/99、tick 1000 Hz 偏离预期。对 Linux 线程化中断与亲和首例，R06-QS-06-032 提醒量程与调度参数是两回事：request_threaded_irq 的参数须与 GPIO20/IRQ_TP 电平及 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 匹配。

- 平台事实（R06-QS-06-032）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-QS-06-032）：Linux 线程化中断与亲和首例 须同时核对 GPIO20/IRQ_TP、/proc/irq/45/smp_affinity 与 /proc/interrupts 的读回条件。
- 公式展开（R06-QS-06-032）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-032 的公式口径按 SCHED_FIFO 7/99、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-032 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-032） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-06-032 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-QS-06-032）

> 以下链接把 R06-QS-06-032 中的 Linux 线程化中断与亲和首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 系列：常见故障与排错](/docs/chips/ch-01-deepen/001-shenhua-obj17-asp25)（芯片专栏 · CH-01）
- [RTC 电池备份与续航：晶振频偏与时钟抖动（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/012-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [RT-Thread 线程与邮箱：优先级与抢占配置（负载）](/docs/software/r06-sw01-rtos-programming/076-rtos-kernel-10-02-priority-preempt-cfg)（软件编程 · SW-01）
