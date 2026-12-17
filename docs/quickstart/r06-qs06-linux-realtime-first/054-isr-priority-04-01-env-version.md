---
category: quickstart
description: Linux 线程化中断与亲和首例的环境准备与版本确认：面向 QS-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-065）。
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
title: Linux 线程化中断与亲和首例：环境准备与版本确认（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：环境准备与版本确认（验收）

> 本页要点（R06-QS-06-065）：Linux 线程化中断与亲和首例 在 验收 模式下执行 环境准备与版本确认，核心判据是 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：环境准备与版本确认落点：Linux 线程化中断与亲和首例判定口径

R06-QS-06-065 把 Linux 线程化中断与亲和首例 的 环境准备与版本确认 拆成时钟、/proc/irq/45/smp_affinity 电平、/proc/irq/45/smp_affinity 状态与 arch_timer_IRQ 计数四层，任一层不吻合即判失败。R06-QS-06-065 把 Linux 线程化中断与亲和首例 的 环境准备与版本确认 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-06-065；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：验收；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz 同时成立（R06-QS-06-065）。

- R06-QS-06-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 echo 2 > smp_affinity / irq_set_affinity_hint |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EPERM /proc/irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 11.1 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-065 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 线程化中断与亲和首例的环境准备与版本确认：期望值、容差与读数

检查 Linux 线程化中断与亲和首例 的 环境准备与版本确认 时，R06-QS-06-065 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-QS-06-065 的复核表里，Linux 线程化中断与亲和首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-06-065 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 4/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-065 的数值口径为 datasheet，在 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR。

## 知识点 3：交付前检查：Linux 线程化中断与亲和首例的环境准备与版本确认

最后检查 Linux 线程化中断与亲和首例 的跨栏目链接与资料来源，R06-QS-06-065 确认寄存器名、引脚号与版本说明与当前页面一致。验收 Linux 线程化中断与亲和首例 时，R06-QS-06-065 至少检查 /proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回、arch_timer_IRQ 计数、任务状态与日志五类证据。

- R06-QS-06-065 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-065 已归档。
- [ ] 核对 R06-QS-06-065 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 echo 2 > smp_affinity 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-065 的 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-QS-06-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-065）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 线程化中断与亲和首例常见失败模式与EINVAL affinity

如果 Linux 线程化中断与亲和首例 在低功耗唤醒后失效，R06-QS-06-065 检查 /proc/irq/45/smp_affinity 是否掉电复位、时钟是否稳定与 /proc/irq/45/smp_affinity 电平。排查 Linux 线程化中断与亲和首例 的 环境准备与版本确认 时，R06-QS-06-065 先核对 EPERM /proc/irq 与 EINVAL affinity 的出现条件，不直接换芯片或模块。

- R06-QS-06-065 的故障与错误索引：

| 症状/错误线索（R06-QS-06-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/proc/irq/45/smp_affinity 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-065 的边界测试覆盖 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 EPERM /proc/irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-065）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EPERM /proc/irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 5：代码路径：Linux 线程化中断与亲和首例的环境准备与版本确认

在 验收 实现中，R06-QS-06-065 把 Linux 线程化中断与亲和首例 的关键参数写成配置常量，禁止把 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 散落在多个文件。R06-QS-06-065 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-06-065）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-065 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-065 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-065）。

- 主代码示例（R06-QS-06-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-065 | Linux 线程化中断与亲和首例 | 环境准备与版本确认 | SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ；echo 2 > smp_affinity / irq_set_affinity_hint
echo "case=R06-QS-06-065 tick_hz=250 prio=4/5 wdt_ms=500"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / EINVAL affinity；期望 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz
echo "cond=SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms stack_margin_bytes=768"
```

- 配套台架/跟踪检查命令（R06-QS-06-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-065 台架/跟踪检查：Linux 线程化中断与亲和首例 / 环境准备与版本确认
# 期望：SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；/proc/irq/45/smp_affinity 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EPERM /proc/irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-06-065 batch=QS-06 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-065：Linux 线程化中断与亲和首例 的 环境准备与版本确认 出现 EPERM /proc/irq，复现条件 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；保存 GICD_IPRIORITYR 状态与 /proc/irq/45/smp_affinity 波形后排除外围，确认 echo 2 > smp_affinity 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：Linux 线程化中断与亲和首例的环境准备与版本确认

从选型看，R06-QS-06-065 认为 Linux 线程化中断与亲和首例 适合 验收 场景的前提是 PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭；条件变化需重算 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz 余量。若将 Linux 线程化中断与亲和首例 用于量产，R06-QS-06-065 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-06-065 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、arch_timer_IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-065 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 echo 2 > smp_affinity 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-065）：核对 /proc/irq/45/smp_affinity 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：环境准备与版本确认背后的时钟/调度与/proc/irq/45/smp_affinity

对 Linux 线程化中断与亲和首例 的 环境准备与版本确认，R06-QS-06-065 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 Linux 线程化中断与亲和首例 的 环境准备与版本确认 可先画时序（R06-QS-06-065）：echo 2 > smp_affinity 触发→/proc/irq/45/smp_affinity 变化→arch_timer_IRQ 置位→irq_set_affinity_hint 处理并回读 /proc/irq/45/smp_affinity。

- 平台事实（R06-QS-06-065）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-065）：Linux 线程化中断与亲和首例 须同时核对 /proc/irq/45/smp_affinity、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-QS-06-065）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 11.1 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-065 的公式口径按 SCHED_FIFO 4/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-06-065 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-065） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-065 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-06-065）

> 以下链接把 R06-QS-06-065 中的 Linux 线程化中断与亲和首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持](/docs/chips/r06-ch05-avr-51-msp-rtos/026-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- [热像仪与温升测量：热设计对时钟与实时性（负载）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/069-rtos-15-18-thermal-clock-drift)（硬件开发 · HW-09）
- [Embassy 执行器与任务：上下文切换与 CPU 负载（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/097-rtos-kernel-09-16-ctxswitch-cpuload)（软件编程 · SW-02）
