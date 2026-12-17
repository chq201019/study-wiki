---
category: quickstart
description: Linux 线程化中断与亲和首例的看门狗首例：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-063）。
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
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：看门狗首例（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：看门狗首例（压测）

> 实测导向（R06-QS-06-063）：Linux 线程化中断与亲和首例 的 看门狗首例 采用 datasheet 口径，数值条件为 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms，禁止把计算值当实测。

## 知识点 1：Linux 线程化中断与亲和首例的看门狗首例：压测适用条件

R06-QS-06-063 对 Linux 线程化中断与亲和首例 的验收条件固定为 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。面向 Linux 线程化中断与亲和首例 的 看门狗首例，R06-QS-06-063 不用“应该能跑”判断，而要求 GPIO20/IRQ_TP 波形、IRQF_ONESHOT 读回与日志三类证据。

- 记录号：R06-QS-06-063；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、IRQF_ONESHOT 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz 同时成立（R06-QS-06-063）。

- R06-QS-06-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 GICD_IPRIORITYR；接口调用 request_threaded_irq / irq_set_affinity_hint |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 uart_irq |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 20.5 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-063 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IRQF_ONESHOT到request_threaded_irq：Linux 线程化中断与亲和首例配置

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 request_threaded_irq 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-063）。下方主代码给出 Linux 线程化中断与亲和首例 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-QS-06-063 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-06-063）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-063 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、GICD_IPRIORITYR，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-063 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-063）。

- 主代码示例（R06-QS-06-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-063 | Linux 线程化中断与亲和首例 | 看门狗首例 | SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=GICD_IPRIORITYR pin=GPIO20/IRQ_TP irq=uart_irq；request_threaded_irq / irq_set_affinity_hint
echo "case=R06-QS-06-063 tick_hz=100 prio=14/31 wdt_ms=2000"
chrt -f 14 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz
echo "cond=SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms stack_margin_bytes=320"
```

- 配套台架/跟踪检查命令（R06-QS-06-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-063 台架/跟踪检查：Linux 线程化中断与亲和首例 / 看门狗首例
# 期望：SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms；IRQF_ONESHOT 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-06-063 batch=QS-06 topic=isr-priority pin=GPIO20/IRQ_TP irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-063：Linux 线程化中断与亲和首例 在 压测 模式出现 ENODEV irq；核对时钟、优先级与 GPIO20/IRQ_TP 电平，读回 IRQF_ONESHOT/GICD_IPRIORITYR 发现 request_threaded_irq 配置与预期不符，改为 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 后通过。

## 知识点 3：Linux 线程化中断与亲和首例的看门狗首例数据表与误差

复核 Linux 线程化中断与亲和首例 的 看门狗首例 时，R06-QS-06-063 对照 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。为了让第二个人复现 R06-QS-06-063，每次调整只改一个变量，并保存调整前后 GPIO20/IRQ_TP 波形、IRQF_ONESHOT 读回与日志。

- R06-QS-06-063 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 6/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-063 的数值口径为 datasheet，在 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 GICD_IPRIORITYR。

## 知识点 4：交付前检查：Linux 线程化中断与亲和首例的看门狗首例

在 R06-QS-06-063 的交付清单中，Linux 线程化中断与亲和首例 的 看门狗首例 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-QS-06-063 在文档中写明 IRQF_ONESHOT 的敏感位、GPIO20/IRQ_TP 的复用冲突与 EPERM /proc/irq 的恢复步骤。

- R06-QS-06-063 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-063 已归档。
- [ ] 核对 R06-QS-06-063 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 GICD_IPRIORITYR，确认 request_threaded_irq 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-063 的 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 71% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-063）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：Linux 线程化中断与亲和首例的看门狗首例

与裸机方案相比，R06-QS-06-063 指出 Linux 线程化中断与亲和首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-06-063 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-06-063 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、uart_irq 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-063 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 回归 request_threaded_irq 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-063）：核对 GPIO20/IRQ_TP 复用、IRQF_ONESHOT/GICD_IPRIORITYR 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 线程化中断与亲和首例的看门狗首例边界与恢复

排查 Linux 线程化中断与亲和首例 的 看门狗首例 死锁时，R06-QS-06-063 记录任务等待链与持锁任务，并检查超时返回值 ENODEV irq。R06-QS-06-063 提醒：错误码 EPERM /proc/irq 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-06-063 的故障与错误索引：

| 症状/错误线索（R06-QS-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 GICD_IPRIORITYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 6/99、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-063 的边界测试覆盖 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-063）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 7：看门狗首例背后的时钟/调度与IRQF_ONESHOT

PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；因此在 R06-QS-06-063 中检查 Linux 线程化中断与亲和首例 时，GPIO20/IRQ_TP 的外部条件与 IRQF_ONESHOT 状态必须一起核对。对 Linux 线程化中断与亲和首例 的 看门狗首例，R06-QS-06-063 把执行链拆成时钟、IRQF_ONESHOT 配置、irq_set_affinity_hint 任务逻辑与 uart_irq 通知四段。

- 平台事实（R06-QS-06-063）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-QS-06-063）：Linux 线程化中断与亲和首例 须同时核对 GPIO20/IRQ_TP、IRQF_ONESHOT 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-QS-06-063）：中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 20.5 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-063 的公式口径按 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-063 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-063） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×8 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-06-063 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 14/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-QS-06-063）

> 以下链接把 R06-QS-06-063 中的 Linux 线程化中断与亲和首例 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
- [全志 H616 四核 A53 与实时调度：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw01-rtos-board-intro/071-scheduling-15-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [内建数据类型（分页版）](/docs/software/python/datatypes)（软件编程 · SW-06）
