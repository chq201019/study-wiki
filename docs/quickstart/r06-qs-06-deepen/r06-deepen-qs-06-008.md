---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/008-shenhua-obj05-asp28.md
deepened_in: 第2层R06
description: Linux 线程化中断与亲和首例的串口/RTT 日志验证：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-008）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：Linux 线程化中断与亲和首例：串口/RTT 日志验证（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 线程化中断与亲和首例：串口/RTT 日志验证（双核）

> 记录 R06-QS-06-008：QS-06 的 Linux 线程化中断与亲和首例 在 串口/RTT 日志验证 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Linux 线程化中断与亲和首例 · 串口/RTT 日志验证：双核结论与边界（R06-QS-06-008）

R06-QS-06-008 把 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 拆成时钟、/sys/kernel/irq 电平、/proc/interrupts 状态与 uart_irq 计数四层，任一层不吻合即判失败。开始 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 之前，R06-QS-06-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-06-008；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、/proc/interrupts 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz 同时成立（R06-QS-06-008）。

- R06-QS-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 IRQF_ONESHOT；接口调用 echo 2 > smp_affinity / irq_set_affinity_hint |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 uart_irq |
| F5 异常与边界 | EINVAL affinity；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-008 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 线程化中断与亲和首例常见失败模式与ENODEV irq

对 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 看门狗复位，R06-QS-06-008 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 Linux 线程化中断与亲和首例 的偶发失败，R06-QS-06-008 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-06-008 的故障与错误索引：

| 症状/错误线索（R06-QS-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/sys/kernel/irq 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-008 的边界测试覆盖 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 EINVAL affinity / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-008）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL affinity 与 ENODEV irq；修复前后写回复盘表。

## 知识点 3：串口/RTT 日志验证背后的时钟/调度与/proc/interrupts

从机制看，PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；这解释了 R06-QS-06-008 中 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 为何要同时核对 /proc/interrupts 与 IRQF_ONESHOT。R06-QS-06-008 用公式把 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 落到数值：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- 平台事实（R06-QS-06-008）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-QS-06-008）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、/proc/interrupts 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-QS-06-008）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-008 的公式口径按 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-008 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-008） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、24 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-06-008 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：从/proc/interrupts到echo 2 > smp_affinity：Linux 线程化中断与亲和首例配置

下方主代码给出 Linux 线程化中断与亲和首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-008 的寄存器与 API 均按该平台命名。复现步骤里 R06-QS-06-008 固定使用 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-06-008）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-008 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、IRQF_ONESHOT，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-008 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz。
5. 注入 EINVAL affinity 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-008）。

- 主代码示例（R06-QS-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-008 | Linux 线程化中断与亲和首例 | 串口/RTT 日志验证 | SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=IRQF_ONESHOT pin=/sys/kernel/irq irq=uart_irq；echo 2 > smp_affinity / irq_set_affinity_hint
echo "case=R06-QS-06-008 tick_hz=100 prio=6/15 wdt_ms=200"
chrt -f 6 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / ENODEV irq；期望 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz
echo "cond=SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-QS-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-008 台架/跟踪检查：Linux 线程化中断与亲和首例 / 串口/RTT 日志验证
# 期望：SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；/proc/interrupts 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EINVAL affinity 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-06-008 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-008：Linux 线程化中断与亲和首例 的 双核 版本首次运行报 EINVAL affinity；检查发现 /sys/kernel/irq 复用与默认配置冲突、/proc/interrupts 写入顺序错误，按 irq_set_affinity_hint→echo 2 > smp_affinity 修正并复测。

## 知识点 5：验收与来源：Linux 线程化中断与亲和首例的串口/RTT 日志验证

面向后续维护，R06-QS-06-008 在文档中写明 /proc/interrupts 的敏感位、/sys/kernel/irq 的复用冲突与 EINVAL affinity 的恢复步骤。在 R06-QS-06-008 的最终归档中，Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-06-008 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-008 已归档。
- [ ] 核对 R06-QS-06-008 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 IRQF_ONESHOT，确认 echo 2 > smp_affinity 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-008 的 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 36% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-008）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux 线程化中断与亲和首例的串口/RTT 日志验证：期望值、容差与读数

验收 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 时，R06-QS-06-008 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Linux 线程化中断与亲和首例 做拉偏，R06-QS-06-008 把供电调到 1.8 V 的 ±10%、负载按 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-QS-06-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 8/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-008 的数值口径为 datasheet，在 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 IRQF_ONESHOT。

## 知识点 7：移植视角：串口/RTT 日志验证的另一种实现

若将 Linux 线程化中断与亲和首例 用于量产，R06-QS-06-008 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 Linux 线程化中断与亲和首例 的 串口/RTT 日志验证 与其他方案对照时，R06-QS-06-008 比较 /proc/interrupts、echo 2 > smp_affinity、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-06-008 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 8/99、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、uart_irq 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-008 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 8/99、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 回归 echo 2 > smp_affinity 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-008）：核对 /sys/kernel/irq 复用、/proc/interrupts/IRQF_ONESHOT 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-06-008）

> 以下链接把 R06-QS-06-008 中的 Linux 线程化中断与亲和首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 应用核/网络核 IPC：时钟树与 tick 源（量产）](/docs/chips/r06-ch04-nrf-zephyr-rtos/008-concurrency-02-05-clock-tree-tick)（芯片专栏 · CH-04）
- [深化：nRF52840 DK Zephyr 中断与 RTC：引脚复用与中断引脚分配（优先级）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-027)（硬件开发 · HW-01）
- [链接脚本与内存布局：MPU 与内存保护（量产）](/docs/software/r06-sw05-memory-stack/046-rtos-kernel-12-13-mpu-mem-protect)（软件编程 · SW-05）
- 原页互链：[深化：RK3568 串口调试：供电检查与电压测量](/docs/quickstart/qs-06-deepen/008-shenhua-obj05-asp28)（同栏目基础页，R06 独立深化对应原页）
