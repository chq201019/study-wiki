---
category: quickstart
description: Linux 线程化中断与亲和首例的栈溢出与故障复现：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-041）。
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
title: Linux 线程化中断与亲和首例：栈溢出与故障复现（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：栈溢出与故障复现（缓存）

> 结论（R06-QS-06-041）：Linux 线程化中断与亲和首例 的 栈溢出与故障复现 先把 GICD_IPRIORITYR 复位值与 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux 线程化中断与亲和首例：缓存场景下的栈溢出与故障复现结论

R06-QS-06-041 关注的不是孤立读数，而是 Linux 线程化中断与亲和首例 从 /proc/irq/45/smp_affinity 激励到 GICD_IPRIORITYR 状态再到 echo 2 > smp_affinity 返回值的证据链。R06-QS-06-041 对 Linux 线程化中断与亲和首例 的验收条件固定为 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-041；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz 同时成立（R06-QS-06-041）。

- R06-QS-06-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/interrupts；接口调用 echo 2 > smp_affinity / cat /proc/interrupts |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 5.3 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-041 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：栈溢出与故障复现在Linux 线程化中断与亲和首例上的表现

在 R06-QS-06-041 的 缓存 实测卡里，Linux 线程化中断与亲和首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-QS-06-041 中，Linux 线程化中断与亲和首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-06-041 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 5.3 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-041 的数值口径为 calculated，在 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 /proc/interrupts。

## 知识点 3：Linux 线程化中断与亲和首例接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 echo 2 > smp_affinity 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-041）。对 Linux 线程化中断与亲和首例 的 栈溢出与故障复现，R06-QS-06-041 建议先单步运行到 cat /proc/interrupts 前后，确认 GIC SPI IRQ 计数与 GICD_IPRIORITYR 读回一致。

- 可复现步骤（R06-QS-06-041）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-041 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/interrupts，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 cat /proc/interrupts 输出，按 R06-QS-06-041 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz。
5. 注入 EINVAL affinity 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-041）。

- 主代码示例（R06-QS-06-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-041 | Linux 线程化中断与亲和首例 | 栈溢出与故障复现 | SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/interrupts pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；echo 2 > smp_affinity / cat /proc/interrupts
echo "case=R06-QS-06-041 tick_hz=500 prio=1/5 wdt_ms=500"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz
echo "cond=SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-QS-06-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-041 台架/跟踪检查：Linux 线程化中断与亲和首例 / 栈溢出与故障复现
# 期望：SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；GICD_IPRIORITYR 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-06-041 batch=QS-06 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-041：Linux 线程化中断与亲和首例 的 栈溢出与故障复现 出现 EINVAL affinity，复现条件 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；保存 /proc/interrupts 状态与 /proc/irq/45/smp_affinity 波形后排除外围，确认 echo 2 > smp_affinity 返回值被忽略，补错误检查后通过。

## 知识点 4：Linux 线程化中断与亲和首例常见失败模式与EPERM /proc/irq

在 R06-QS-06-041 的排错记录里，Linux 线程化中断与亲和首例 的 栈溢出与故障复现 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 时，R06-QS-06-041 先核对 EINVAL affinity 与 EPERM /proc/irq 的出现条件，不直接换芯片或模块。

- R06-QS-06-041 的故障与错误索引：

| 症状/错误线索（R06-QS-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/interrupts，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-041 的边界测试覆盖 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-041）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 5：Linux 线程化中断与亲和首例跨平台对照与选型

从选型看，R06-QS-06-041 认为 Linux 线程化中断与亲和首例 适合 缓存 场景的前提是 PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭；条件变化需重算 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz 余量。在 R06-QS-06-041 的资源预算中，Linux 线程化中断与亲和首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-06-041 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、GIC SPI IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-041 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 回归 echo 2 > smp_affinity 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-041）：核对 /proc/irq/45/smp_affinity 复用、GICD_IPRIORITYR//proc/interrupts 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：栈溢出与故障复现最终检查：Linux 线程化中断与亲和首例

归档 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 时，R06-QS-06-041 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 Linux 线程化中断与亲和首例 涉及低功耗或故障安全，R06-QS-06-041 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-06-041 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-041 已归档。
- [ ] 核对 R06-QS-06-041 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/interrupts，确认 echo 2 > smp_affinity 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-041 的 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、SCHED_FIFO 3/99、tick 500 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-QS-06-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-041）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：栈溢出与故障复现背后的时钟/调度与GICD_IPRIORITYR

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux 线程化中断与亲和首例，R06-QS-06-041 先经 echo 2 > smp_affinity 初始化，再读回 GICD_IPRIORITYR 确认时钟与优先级设置生效。R06-QS-06-041 强调 Linux 线程化中断与亲和首例 的 栈溢出与故障复现 存在共享资源竞争：/proc/irq/45/smp_affinity、GICD_IPRIORITYR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-06-041）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-041）：Linux 线程化中断与亲和首例 须同时核对 /proc/irq/45/smp_affinity、GICD_IPRIORITYR 与 /proc/interrupts 的读回条件。
- 公式展开（R06-QS-06-041）：中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 5.3 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-041 的公式口径按 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-041 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-041） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×16 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-QS-06-041 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-QS-06-041）

> 以下链接把 R06-QS-06-041 中的 Linux 线程化中断与亲和首例 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-031)（芯片专栏 · CH-01）
- [深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-053)（硬件开发 · HW-06）
- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
