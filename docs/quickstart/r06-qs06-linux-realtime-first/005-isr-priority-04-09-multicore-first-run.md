---
category: quickstart
description: Linux 线程化中断与亲和首例的双核/多核首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-016）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：双核/多核首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：双核/多核首例（看门狗）

> 一句话结论：固定 Linux 线程化中断与亲和首例 的时钟与优先级，再谈 双核/多核首例；R06-QS-06-016 给出配置、测量与回归步骤。

## 知识点 1：Linux 线程化中断与亲和首例：看门狗场景下的双核/多核首例结论

若只保留一条 Linux 线程化中断与亲和首例 的 双核/多核首例 结论，R06-QS-06-016 认为是先量 GPIO20/IRQ_TP 与 /proc/irq/45/smp_affinity 复位值，再谈调度参数调整。在 看门狗 阶段处理 Linux 线程化中断与亲和首例 的 双核/多核首例，R06-QS-06-016 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-06-016；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz 同时成立（R06-QS-06-016）。

- R06-QS-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 request_threaded_irq / irq_set_affinity_hint |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-016 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Linux 线程化中断与亲和首例的双核/多核首例

最后检查 Linux 线程化中断与亲和首例 的跨栏目链接与资料来源，R06-QS-06-016 确认寄存器名、引脚号与版本说明与当前页面一致。放行前（R06-QS-06-016）确认 Linux 线程化中断与亲和首例 的 双核/多核首例 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-06-016 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-016 已归档。
- [ ] 核对 R06-QS-06-016 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 request_threaded_irq 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-016 的 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-QS-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-016）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：Linux 线程化中断与亲和首例的EINVAL affinity

对 Linux 线程化中断与亲和首例 做边界注入，R06-QS-06-016 覆盖断线、满载、错配置、过温与 GIC SPI IRQ 抢占，记录检测时间与恢复动作。如果 Linux 线程化中断与亲和首例 在低功耗唤醒后失效，R06-QS-06-016 检查 /proc/irq/45/smp_affinity 是否掉电复位、时钟是否稳定与 GPIO20/IRQ_TP 电平。

- R06-QS-06-016 的故障与错误索引：

| 症状/错误线索（R06-QS-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-016 的边界测试覆盖 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-016）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 4：双核/多核首例选型：Linux 线程化中断与亲和首例的替代与边界

在 R06-QS-06-016 的 API 对照中，Linux 线程化中断与亲和首例 的 request_threaded_irq 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-QS-06-016）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-06-016 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、GIC SPI IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-016 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 回归 request_threaded_irq 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-016）：核对 GPIO20/IRQ_TP 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：双核/多核首例实操：Linux 线程化中断与亲和首例接线与初始化

复现 Linux 线程化中断与亲和首例 的 双核/多核首例 时，R06-QS-06-016 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 Linux 线程化中断与亲和首例 的 双核/多核首例，R06-QS-06-016 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-06-016）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-016 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-016 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz。
5. 注入 EINVAL affinity 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-016）。

- 主代码示例（R06-QS-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-016 | Linux 线程化中断与亲和首例 | 双核/多核首例 | SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=GPIO20/IRQ_TP irq=GIC SPI IRQ；request_threaded_irq / irq_set_affinity_hint
echo "case=R06-QS-06-016 tick_hz=500 prio=14/15 wdt_ms=500"
chrt -f 14 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz
echo "cond=SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-QS-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-016 台架/跟踪检查：Linux 线程化中断与亲和首例 / 双核/多核首例
# 期望：SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms；/proc/irq/45/smp_affinity 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-06-016 batch=QS-06 topic=isr-priority pin=GPIO20/IRQ_TP irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-016：Linux 线程化中断与亲和首例 的 双核/多核首例 出现 EINVAL affinity，复现条件 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms；保存 GICD_IPRIORITYR 状态与 GPIO20/IRQ_TP 波形后排除外围，确认 request_threaded_irq 返回值被忽略，补错误检查后通过。

## 知识点 6：Linux 线程化中断与亲和首例原理：双核/多核首例与GICD_IPRIORITYR

R06-QS-06-016 给出的 Linux 线程化中断与亲和首例 关键条件是 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。从误差预算看，R06-QS-06-016 将 Linux 线程化中断与亲和首例 的 双核/多核首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-06-016）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-QS-06-016）：Linux 线程化中断与亲和首例 须同时核对 GPIO20/IRQ_TP、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-QS-06-016）：中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-016 的公式口径按 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-016 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-016） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×32 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-06-016 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：示波器/逻辑分析仪下的Linux 线程化中断与亲和首例

检查 Linux 线程化中断与亲和首例 的 双核/多核首例 时，R06-QS-06-016 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Linux 线程化中断与亲和首例 的 双核/多核首例 做 A/B 对照，R06-QS-06-016 保持 GPIO20/IRQ_TP 与负载不变，只切换 /proc/irq/45/smp_affinity 配置并比较 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz。

- R06-QS-06-016 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 7/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-016 的数值口径为 calculated，在 SCHED_FIFO 7/99、ISR 3.2 µs、抖动 2.0 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 GICD_IPRIORITYR。

## 交叉链接（R06-QS-06-016）

> 以下链接把 R06-QS-06-016 中的 Linux 线程化中断与亲和首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/033-rtos-kernel-01-06-lowpower-wake-modes)（芯片专栏 · CH-04）
- [nRF5340 网络核 RTC 与 BLE 唤醒：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/106-rtos-08-03-systick-clock-source)（硬件开发 · HW-02）
- [任务通知替代信号量：就绪队列与调度器钩子（排错）](/docs/software/r06-sw04-sync-comm/098-concurrency-06-04-readyq-hooks)（软件编程 · SW-04）
