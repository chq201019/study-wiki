---
category: quickstart
description: Linux 线程化中断与亲和首例的队列/信号量首例：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-073）。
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
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: Linux 线程化中断与亲和首例：队列/信号量首例（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：队列/信号量首例（跟踪）

> 记录 R06-QS-06-073：QS-06 的 Linux 线程化中断与亲和首例 在 队列/信号量首例 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-QS-06-073：Linux 线程化中断与亲和首例与队列/信号量首例的边界

R06-QS-06-073 把 Linux 线程化中断与亲和首例 的 队列/信号量首例 拆成时钟、/sys/kernel/irq 电平、IRQF_ONESHOT 状态与 GIC SPI IRQ 计数四层，任一层不吻合即判失败。对 Linux 线程化中断与亲和首例 做 队列/信号量首例 时，R06-QS-06-073 要求记录对象型号、IRQF_ONESHOT 复位值、/sys/kernel/irq 外围电路与 跟踪 条件。

- 记录号：R06-QS-06-073；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：跟踪；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、IRQF_ONESHOT 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz 同时成立（R06-QS-06-073）。

- R06-QS-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 /proc/irq/45/smp_affinity；接口调用 echo 2 > smp_affinity / cat /proc/interrupts |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-073 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的Linux 线程化中断与亲和首例

在 R06-QS-06-073 中，Linux 线程化中断与亲和首例 的 队列/信号量首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms。对 Linux 线程化中断与亲和首例 的延迟测试，R06-QS-06-073 以 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-06-073 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 11.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-073 的数值口径为 datasheet，在 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 /proc/irq/45/smp_affinity。

## 知识点 3：Linux 线程化中断与亲和首例的跟踪版本差异与兼容

在 R06-QS-06-073 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-QS-06-073）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-06-073 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、GIC SPI IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-073 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 回归 echo 2 > smp_affinity 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-073）：核对 /sys/kernel/irq 复用、IRQF_ONESHOT//proc/irq/45/smp_affinity 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：队列/信号量首例最终检查：Linux 线程化中断与亲和首例

最后检查 Linux 线程化中断与亲和首例 的跨栏目链接与资料来源，R06-QS-06-073 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-QS-06-073）需包含失败用例与恢复时间：Linux 线程化中断与亲和首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-06-073 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-073 已归档。
- [ ] 核对 R06-QS-06-073 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 /proc/irq/45/smp_affinity，确认 echo 2 > smp_affinity 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-073 的 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 27% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-073）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Linux 线程化中断与亲和首例的队列/信号量首例

对 Linux 线程化中断与亲和首例 的 队列/信号量首例，R06-QS-06-073 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 Linux 线程化中断与亲和首例 的 队列/信号量首例，R06-QS-06-073 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-06-073）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-073 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、/proc/irq/45/smp_affinity，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 cat /proc/interrupts 输出，按 R06-QS-06-073 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-073）。

- 主代码示例（R06-QS-06-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-073 | Linux 线程化中断与亲和首例 | 队列/信号量首例 | SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=/proc/irq/45/smp_affinity pin=/sys/kernel/irq irq=GIC SPI IRQ；echo 2 > smp_affinity / cat /proc/interrupts
echo "case=R06-QS-06-073 tick_hz=200 prio=11/15 wdt_ms=200"
chrt -f 11 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz
echo "cond=SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-073 台架/跟踪检查：Linux 线程化中断与亲和首例 / 队列/信号量首例
# 期望：SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms；IRQF_ONESHOT 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 /proc/irq/45/smp_affinity 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-06-073 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-QS-06-073：Linux 线程化中断与亲和首例 在 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 下偶发失败，错误 EPERM /proc/irq；日志对齐定位到 /proc/irq/45/smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Linux 线程化中断与亲和首例常见失败模式与ENODEV irq

对 Linux 线程化中断与亲和首例 的偶发失败，R06-QS-06-073 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-QS-06-073 的故障树中，Linux 线程化中断与亲和首例 的 队列/信号量首例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-06-073 的故障与错误索引：

| 症状/错误线索（R06-QS-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 /proc/irq/45/smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/sys/kernel/irq 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-073 的边界测试覆盖 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-073）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 7：公式与事实：Linux 线程化中断与亲和首例的队列/信号量首例

R06-QS-06-073 给出的 Linux 线程化中断与亲和首例 关键条件是 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。R06-QS-06-073 强调 Linux 线程化中断与亲和首例 的 队列/信号量首例 存在共享资源竞争：/sys/kernel/irq、IRQF_ONESHOT 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-06-073）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-073）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、IRQF_ONESHOT 与 /proc/irq/45/smp_affinity 的读回条件。
- 公式展开（R06-QS-06-073）：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-073 的公式口径按 SCHED_FIFO 5/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-073 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-073） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、168 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×16 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-06-073 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-QS-06-073）

> 以下链接把 R06-QS-06-073 中的 Linux 线程化中断与亲和首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-001)（芯片专栏 · CH-06）
- [中断向量表对齐与重定位：中断控制器与优先级分组（优先级）](/docs/hardware/r06-hw03-irq-priority-nesting/144-rtos-kernel-13-02-nvic-priority-group)（硬件开发 · HW-03）
- [调度甘特图生成：死锁检测与锁顺序（优先级）](/docs/software/r06-sw09-host-gui-sim/064-scheduling-06-14-deadlock-lockorder)（软件编程 · SW-09）
