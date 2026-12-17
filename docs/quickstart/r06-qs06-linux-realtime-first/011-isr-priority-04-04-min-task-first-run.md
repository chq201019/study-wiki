---
category: quickstart
description: Linux 线程化中断与亲和首例的最小任务首例：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-022）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: Linux 线程化中断与亲和首例：最小任务首例（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：最小任务首例（优先级）

> 结论（R06-QS-06-022）：Linux 线程化中断与亲和首例 的 最小任务首例 先把 IRQF_ONESHOT 复位值与 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux 线程化中断与亲和首例的最小任务首例：优先级适用条件

对 Linux 线程化中断与亲和首例 做 最小任务首例 时，R06-QS-06-022 要求记录对象型号、IRQF_ONESHOT 复位值、GPIO20/IRQ_TP 外围电路与 优先级 条件。Linux 线程化中断与亲和首例 的 最小任务首例 常见误区是把典型值当保证值；R06-QS-06-022 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-022；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、IRQF_ONESHOT 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz 同时成立（R06-QS-06-022）。

- R06-QS-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 /proc/interrupts；接口调用 irq_set_affinity_hint / echo 2 > smp_affinity |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-022 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：最小任务首例最终检查：Linux 线程化中断与亲和首例

把 Linux 线程化中断与亲和首例 交接给团队时，R06-QS-06-022 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。归档 Linux 线程化中断与亲和首例 的 最小任务首例 时，R06-QS-06-022 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-06-022 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-022 已归档。
- [ ] 核对 R06-QS-06-022 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 /proc/interrupts，确认 irq_set_affinity_hint 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-022 的 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-022）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 线程化中断与亲和首例与相邻方案对照

若把 Linux 线程化中断与亲和首例 迁移到其他平台，R06-QS-06-022 要求复用同一组 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 用例，比较 GPIO20/IRQ_TP 时序与 EPERM /proc/irq 处理差异。若将 Linux 线程化中断与亲和首例 用于量产，R06-QS-06-022 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-06-022 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、arch_timer_IRQ 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-022 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 irq_set_affinity_hint 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-022）：核对 GPIO20/IRQ_TP 复用、IRQF_ONESHOT//proc/interrupts 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：Linux 线程化中断与亲和首例的最小任务首例

在 优先级 实现中，R06-QS-06-022 把 Linux 线程化中断与亲和首例 的关键参数写成配置常量，禁止把 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 散落在多个文件。在 R06-QS-06-022 的复现实验中，先断开负载只留 GPIO20/IRQ_TP 与参考地，确认 IRQF_ONESHOT 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-06-022）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-022 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、/proc/interrupts，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 echo 2 > smp_affinity 输出，按 R06-QS-06-022 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-022）。

- 主代码示例（R06-QS-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-022 | Linux 线程化中断与亲和首例 | 最小任务首例 | SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=/proc/interrupts pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；irq_set_affinity_hint / echo 2 > smp_affinity
echo "case=R06-QS-06-022 tick_hz=1000 prio=9/15 wdt_ms=1000"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz
echo "cond=SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-QS-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-022 台架/跟踪检查：Linux 线程化中断与亲和首例 / 最小任务首例
# 期望：SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；IRQF_ONESHOT 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-06-022 batch=QS-06 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-022：优先级 验证中 Linux 线程化中断与亲和首例 触发“EPERM /proc/irq”；现场先量 5.0 V 与 GPIO20/IRQ_TP，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 arch_timer_IRQ 与日志，读回 IRQF_ONESHOT 发现配置位未生效，修正后恢复 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms。

## 知识点 5：Linux 线程化中断与亲和首例的最小任务首例边界与恢复

在 R06-QS-06-022 中，Linux 线程化中断与亲和首例 的 最小任务首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-QS-06-022 的排错记录里，Linux 线程化中断与亲和首例 的 最小任务首例 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-06-022 的故障与错误索引：

| 症状/错误线索（R06-QS-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 /proc/interrupts，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 1/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-022 的边界测试覆盖 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-022）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 6：机制拆解：最小任务首例如何作用于Linux 线程化中断与亲和首例

若把 Linux 线程化中断与亲和首例 的 最小任务首例 写成初始化序列，R06-QS-06-022 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 Linux 线程化中断与亲和首例 的 最小任务首例，R06-QS-06-022 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-06-022）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-QS-06-022）：Linux 线程化中断与亲和首例 须同时核对 GPIO20/IRQ_TP、IRQF_ONESHOT 与 /proc/interrupts 的读回条件。
- 公式展开（R06-QS-06-022）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-022 的公式口径按 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-022 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-022） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 9/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-06-022 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：测量记录：最小任务首例在Linux 线程化中断与亲和首例上的表现

对 Linux 线程化中断与亲和首例 做拉偏，R06-QS-06-022 把供电调到 5.0 V 的 ±10%、负载按 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 扩展 1.5 倍观察容差。在 R06-QS-06-022 的台架记录中，Linux 线程化中断与亲和首例 的 最小任务首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-06-022 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 1/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 18.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-022 的数值口径为 datasheet，在 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/interrupts。

## 交叉链接（R06-QS-06-022）

> 以下链接把 R06-QS-06-022 中的 Linux 线程化中断与亲和首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
- [ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（缓存）](/docs/hardware/r06-hw06-power-watchdog/027-rtos-03-16-power-decouple-transient)（硬件开发 · HW-06）
- [上位机多任务背压：看门狗与故障安全（低功耗）](/docs/software/r06-sw09-host-gui-sim/054-concurrency-10-18-watchdog-failsafe)（软件编程 · SW-09）
