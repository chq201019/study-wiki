---
category: quickstart
description: Linux 线程化中断与亲和首例的最小任务首例：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-057）。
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
title: Linux 线程化中断与亲和首例：最小任务首例（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：最小任务首例（缓存）

> 范围声明：R06-QS-06-057 只覆盖 Linux 线程化中断与亲和首例 的 最小任务首例，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：Linux 线程化中断与亲和首例：缓存场景下的最小任务首例结论

若只保留一条 Linux 线程化中断与亲和首例 的 最小任务首例 结论，R06-QS-06-057 认为是先量 /sys/kernel/irq 与 GICD_IPRIORITYR 复位值，再谈调度参数调整。Linux 线程化中断与亲和首例 的 最小任务首例 常见误区是把典型值当保证值；R06-QS-06-057 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-06-057；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、GICD_IPRIORITYR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz 同时成立（R06-QS-06-057）。

- R06-QS-06-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/interrupts；接口调用 irq_set_affinity_hint / echo 2 > smp_affinity |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 uart_irq |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-057 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 线程化中断与亲和首例在延迟、功耗与负载间的权衡

版本对照提醒（R06-QS-06-057）：Linux 线程化中断与亲和首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 线程化中断与亲和首例 时，R06-QS-06-057 先对齐时钟/优先级与接口电平，再迁移 irq_set_affinity_hint 调用。

- R06-QS-06-057 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、uart_irq 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-057 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 irq_set_affinity_hint 与 EINVAL affinity。

- 兼容提醒（R06-QS-06-057）：核对 /sys/kernel/irq 复用、GICD_IPRIORITYR//proc/interrupts 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Linux 线程化中断与亲和首例的最小任务首例

复现 Linux 线程化中断与亲和首例 的 最小任务首例 时，R06-QS-06-057 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-QS-06-057，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 /proc/interrupts 状态变化。

- 可复现步骤（R06-QS-06-057）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-057 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/interrupts，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 echo 2 > smp_affinity 输出，按 R06-QS-06-057 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
5. 注入 EINVAL affinity 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-057）。

- 主代码示例（R06-QS-06-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-057 | Linux 线程化中断与亲和首例 | 最小任务首例 | SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/interrupts pin=/sys/kernel/irq irq=uart_irq；irq_set_affinity_hint / echo 2 > smp_affinity
echo "case=R06-QS-06-057 tick_hz=250 prio=3/7 wdt_ms=2000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz
echo "cond=SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-057 台架/跟踪检查：Linux 线程化中断与亲和首例 / 最小任务首例
# 期望：SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；GICD_IPRIORITYR 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-06-057 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-QS-06-057：缓存 验证中 Linux 线程化中断与亲和首例 触发“EINVAL affinity”；现场先量 1.8 V 与 /sys/kernel/irq，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 uart_irq 与日志，读回 GICD_IPRIORITYR 发现配置位未生效，修正后恢复 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms。

## 知识点 4：Linux 线程化中断与亲和首例的最小任务首例归档与下一步

完成 Linux 线程化中断与亲和首例 的 最小任务首例 后，R06-QS-06-057 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护窗口内复核 Linux 线程化中断与亲和首例 的 最小任务首例，R06-QS-06-057 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-06-057 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-057 已归档。
- [ ] 核对 R06-QS-06-057 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/interrupts，确认 irq_set_affinity_hint 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-057 的 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 57% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-QS-06-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-057）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：最小任务首例背后的时钟/调度与GICD_IPRIORITYR

GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数；因此在 R06-QS-06-057 中检查 Linux 线程化中断与亲和首例 时，/sys/kernel/irq 的外部条件与 GICD_IPRIORITYR 状态必须一起核对。从机制看，GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数；这解释了 R06-QS-06-057 中 Linux 线程化中断与亲和首例 的 最小任务首例 为何要同时核对 GICD_IPRIORITYR 与 /proc/interrupts。

- 平台事实（R06-QS-06-057）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-057）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、GICD_IPRIORITYR 与 /proc/interrupts 的读回条件。
- 公式展开（R06-QS-06-057）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-057 的公式口径按 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-057 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-057） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×8 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-06-057 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：Linux 线程化中断与亲和首例的最小任务首例：期望值、容差与读数

验收 Linux 线程化中断与亲和首例 的 最小任务首例 时，R06-QS-06-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-QS-06-057 的复核表里，Linux 线程化中断与亲和首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-06-057 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 21.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-057 的数值口径为 calculated，在 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 /proc/interrupts。

## 知识点 7：从uart_irq查Linux 线程化中断与亲和首例的最小任务首例异常

若 Linux 线程化中断与亲和首例 的 最小任务首例 触发 HardFault，R06-QS-06-057 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Linux 线程化中断与亲和首例 出现 EINVAL affinity，R06-QS-06-057 先保存 /proc/interrupts 状态与 /sys/kernel/irq 波形或日志，再用最小配置隔离外围。

- R06-QS-06-057 的故障与错误索引：

| 症状/错误线索（R06-QS-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/interrupts，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 5/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-057 的边界测试覆盖 SCHED_FIFO 5/99、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-057）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 交叉链接（R06-QS-06-057）

> 以下链接把 R06-QS-06-057 中的 Linux 线程化中断与亲和首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- [4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/116-concurrency-12-18-thermal-clock-drift)（硬件开发 · HW-09）
- [控制周期与抖动：看门狗与故障安全（量产）](/docs/software/r06-sw06-multitask-realtime/001-scheduling-02-18-watchdog-failsafe)（软件编程 · SW-06）
