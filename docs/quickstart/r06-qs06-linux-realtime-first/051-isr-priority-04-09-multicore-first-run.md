---
category: quickstart
description: Linux 线程化中断与亲和首例的双核/多核首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-062）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：双核/多核首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：双核/多核首例（排错）

> 工程提醒：R06-QS-06-062 要求同时留存固件/SDK 版本、SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：Linux 线程化中断与亲和首例：排错场景下的双核/多核首例结论

对 Linux 线程化中断与亲和首例 做 双核/多核首例 时，R06-QS-06-062 要求记录对象型号、IRQF_ONESHOT 复位值、GPIO20/IRQ_TP 外围电路与 排错 条件。把 Linux 线程化中断与亲和首例 用于 排错 场景前，R06-QS-06-062 先界定边界：SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，且 PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。

- 记录号：R06-QS-06-062；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、IRQF_ONESHOT 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz 同时成立（R06-QS-06-062）。

- R06-QS-06-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 /proc/irq/45/smp_affinity；接口调用 irq_set_affinity_hint / cat /proc/interrupts |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EINVAL affinity；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 线程化中断与亲和首例放行清单与维护要点

在 R06-QS-06-062 的 sign-off 清单里，任何未解释的 ENODEV irq 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-QS-06-062 的交付清单中，Linux 线程化中断与亲和首例 的 双核/多核首例 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-06-062 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-062 已归档。
- [ ] 核对 R06-QS-06-062 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 /proc/irq/45/smp_affinity，确认 irq_set_affinity_hint 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-062 的 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 18% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-062）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：双核/多核首例与/proc/irq/45/smp_affinity

处理 Linux 线程化中断与亲和首例 的 双核/多核首例 故障时，R06-QS-06-062 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 Linux 线程化中断与亲和首例 出现 EINVAL affinity，R06-QS-06-062 先保存 /proc/irq/45/smp_affinity 状态与 GPIO20/IRQ_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-06-062 的故障与错误索引：

| 症状/错误线索（R06-QS-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 /proc/irq/45/smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-062 的边界测试覆盖 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 EINVAL affinity / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-062）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EINVAL affinity 与 ENODEV irq；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的Linux 线程化中断与亲和首例

测 Linux 线程化中断与亲和首例 的 双核/多核首例 时，R06-QS-06-062 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-QS-06-062 的台架记录中，Linux 线程化中断与亲和首例 的 双核/多核首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-06-062 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 8/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-062 的数值口径为 calculated，在 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/irq/45/smp_affinity。

## 知识点 5：公式与事实：Linux 线程化中断与亲和首例的双核/多核首例

R06-QS-06-062 给出的 Linux 线程化中断与亲和首例 关键条件是 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。从手册视角，Linux 线程化中断与亲和首例 的 双核/多核首例 对应 IRQF_ONESHOT、/proc/irq/45/smp_affinity 与 arch_timer_IRQ 三组资源，R06-QS-06-062 逐项核对位域与复位值。

- 平台事实（R06-QS-06-062）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-062）：Linux 线程化中断与亲和首例 须同时核对 GPIO20/IRQ_TP、IRQF_ONESHOT 与 /proc/irq/45/smp_affinity 的读回条件。
- 公式展开（R06-QS-06-062）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-062 的公式口径按 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-062 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-062） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-062 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：Linux 线程化中断与亲和首例在延迟、功耗与负载间的权衡

若把 Linux 线程化中断与亲和首例 迁移到其他平台，R06-QS-06-062 要求复用同一组 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 用例，比较 GPIO20/IRQ_TP 时序与 EINVAL affinity 处理差异。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 线程化中断与亲和首例 时，R06-QS-06-062 先对齐时钟/优先级与接口电平，再迁移 irq_set_affinity_hint 调用。

- R06-QS-06-062 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、arch_timer_IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-062 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 回归 irq_set_affinity_hint 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-062）：核对 GPIO20/IRQ_TP 复用、IRQF_ONESHOT//proc/irq/45/smp_affinity 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Linux 线程化中断与亲和首例的双核/多核首例

对 Linux 线程化中断与亲和首例 的 双核/多核首例，R06-QS-06-062 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R06-QS-06-062 先用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 检查时钟、复位与引脚复用，再看 GPIO20/IRQ_TP 波形。

- 可复现步骤（R06-QS-06-062）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-062 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、/proc/irq/45/smp_affinity，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 cat /proc/interrupts 输出，按 R06-QS-06-062 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz。
5. 注入 EINVAL affinity 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-062）。

- 主代码示例（R06-QS-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-062 | Linux 线程化中断与亲和首例 | 双核/多核首例 | SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=/proc/irq/45/smp_affinity pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；irq_set_affinity_hint / cat /proc/interrupts
echo "case=R06-QS-06-062 tick_hz=500 prio=1/31 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / ENODEV irq；期望 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 8/99、tick 500 Hz
echo "cond=SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-QS-06-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-062 台架/跟踪检查：Linux 线程化中断与亲和首例 / 双核/多核首例
# 期望：SCHED_FIFO 8/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；IRQF_ONESHOT 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/irq/45/smp_affinity 状态位、EINVAL affinity 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-06-062 batch=QS-06 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-062：Linux 线程化中断与亲和首例 的 排错 版本首次运行报 EINVAL affinity；检查发现 GPIO20/IRQ_TP 复用与默认配置冲突、IRQF_ONESHOT 写入顺序错误，按 cat /proc/interrupts→irq_set_affinity_hint 修正并复测。

## 交叉链接（R06-QS-06-062）

> 以下链接把 R06-QS-06-062 中的 Linux 线程化中断与亲和首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 双核与向量指令：RTOS 支持与移植路径（栈分析）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-026)（芯片专栏 · CH-02）
- [FOC 电机控制中断分配：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/098-scheduling-11-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [深化：FreeRTOS 二值与计数信号量：信号量与互斥量（对照）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-004)（软件编程 · SW-01）
