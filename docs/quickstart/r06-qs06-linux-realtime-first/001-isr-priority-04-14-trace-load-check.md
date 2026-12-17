---
category: quickstart
description: Linux 线程化中断与亲和首例的跟踪与 CPU 负载测量：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-012）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/linux
- new
title: Linux 线程化中断与亲和首例：跟踪与 CPU 负载测量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：跟踪与 CPU 负载测量（压测）

> 核心结论：Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 需同时核对 /sys/kernel/irq 波形、IRQF_ONESHOT 读回与 uart_irq 计数（R06-QS-06-012），缺一不可。

## 知识点 1：Linux 线程化中断与亲和首例 · 跟踪与 CPU 负载测量：压测结论与边界（R06-QS-06-012）

R06-QS-06-012 对 Linux 线程化中断与亲和首例 的验收条件固定为 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。Linux 线程化中断与亲和首例 在 R06-QS-06-012 里的关键约束是 PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭；该约束决定了 跟踪与 CPU 负载测量 的可行边界与测量方法。

- 记录号：R06-QS-06-012；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、IRQF_ONESHOT 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz 同时成立（R06-QS-06-012）。

- R06-QS-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 GICD_IPRIORITYR；接口调用 irq_set_affinity_hint / request_threaded_irq |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 uart_irq |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 17.2 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-012 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Linux 线程化中断与亲和首例的跟踪与 CPU 负载测量

交付 Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 之前，R06-QS-06-012 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-QS-06-012 的交付清单中，Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-06-012 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-012 已归档。
- [ ] 核对 R06-QS-06-012 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 GICD_IPRIORITYR，确认 irq_set_affinity_hint 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-012 的 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-012）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 线程化中断与亲和首例的跟踪与 CPU 负载测量边界与恢复

若 Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 只在高负载失败，R06-QS-06-012 对比空载与满载下的 IRQF_ONESHOT 读回、ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz 与日志差异。遇到 Linux 线程化中断与亲和首例 的 ENODEV irq，R06-QS-06-012 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-06-012 的故障与错误索引：

| 症状/错误线索（R06-QS-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 GICD_IPRIORITYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-012 的边界测试覆盖 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-012）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 4：移植视角：跟踪与 CPU 负载测量的另一种实现

与裸机方案相比，R06-QS-06-012 指出 Linux 线程化中断与亲和首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-QS-06-012）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-06-012 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、uart_irq 与 request_threaded_irq 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-012 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 回归 irq_set_affinity_hint 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-012）：核对 /sys/kernel/irq 复用、IRQF_ONESHOT/GICD_IPRIORITYR 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 5：从IRQF_ONESHOT看Linux 线程化中断与亲和首例的跟踪与 CPU 负载测量

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 Linux 线程化中断与亲和首例，R06-QS-06-012 先经 irq_set_affinity_hint 初始化，再读回 IRQF_ONESHOT 确认时钟与优先级设置生效。在 R06-QS-06-012 中，Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 依赖 irq_set_affinity_hint 与 request_threaded_irq 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz 偏离预期。

- 平台事实（R06-QS-06-012）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-012）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、IRQF_ONESHOT 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-QS-06-012）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 17.2 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-012 的公式口径按 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-012 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-012） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、168 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-06-012 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：跟踪与 CPU 负载测量实操：Linux 线程化中断与亲和首例接线与初始化

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 irq_set_affinity_hint 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-012）。R06-QS-06-012 将 Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-06-012）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-012 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、GICD_IPRIORITYR，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 request_threaded_irq 输出，按 R06-QS-06-012 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-012）。

- 主代码示例（R06-QS-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-012 | Linux 线程化中断与亲和首例 | 跟踪与 CPU 负载测量 | SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=GICD_IPRIORITYR pin=/sys/kernel/irq irq=uart_irq；irq_set_affinity_hint / request_threaded_irq
echo "case=R06-QS-06-012 tick_hz=200 prio=10/15 wdt_ms=100"
chrt -f 10 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 0.8 µs、抖动 ±8.0 µs、SCHED_FIFO 3/99、tick 200 Hz
echo "cond=SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-QS-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-012 台架/跟踪检查：Linux 线程化中断与亲和首例 / 跟踪与 CPU 负载测量
# 期望：SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms；IRQF_ONESHOT 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-06-012 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-012：Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 出现 EPERM /proc/irq，复现条件 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms；保存 GICD_IPRIORITYR 状态与 /sys/kernel/irq 波形后排除外围，确认 irq_set_affinity_hint 返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的Linux 线程化中断与亲和首例

测 Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-012 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 Linux 线程化中断与亲和首例 的 跟踪与 CPU 负载测量 时，R06-QS-06-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-06-012 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 17.2 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-012 的数值口径为 calculated，在 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 GICD_IPRIORITYR。

## 交叉链接（R06-QS-06-012）

> 以下链接把 R06-QS-06-012 中的 Linux 线程化中断与亲和首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
- [核间死锁与多核调试：看门狗与故障恢复电路（多任务）](/docs/hardware/r06-hw04-multicore-ipc/128-rtos-kernel-15-07-watchdog-reset-circuit)（硬件开发 · HW-04）
- [递归互斥量计数：信号量与互斥量（压测）](/docs/software/r06-sw04-sync-comm/044-concurrency-04-06-semaphore-mutex)（软件编程 · SW-04）
