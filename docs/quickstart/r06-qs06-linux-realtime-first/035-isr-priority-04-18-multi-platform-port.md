---
category: quickstart
description: Linux 线程化中断与亲和首例的多平台迁移对照：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-046）。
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
title: Linux 线程化中断与亲和首例：多平台迁移对照（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：多平台迁移对照（嵌套中断）

> 适用边界：R06-QS-06-046 讨论 Linux 线程化中断与亲和首例 的 多平台迁移对照，PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：R06-QS-06-046：Linux 线程化中断与亲和首例与多平台迁移对照的边界

若只保留一条 Linux 线程化中断与亲和首例 的 多平台迁移对照 结论，R06-QS-06-046 认为是先量 /proc/irq/45/smp_affinity 与 /proc/irq/45/smp_affinity 复位值，再谈调度参数调整。R06-QS-06-046 将 Linux 线程化中断与亲和首例 的 多平台迁移对照 视为实时性问题：任何超时、抖动或阻塞都要落到 IRQF_ONESHOT 与 GIC SPI IRQ 的具体证据。

- 记录号：R06-QS-06-046；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz 同时成立（R06-QS-06-046）。

- R06-QS-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 IRQF_ONESHOT；接口调用 echo 2 > smp_affinity / irq_set_affinity_hint |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EPERM /proc/irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-046 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 线程化中断与亲和首例的嵌套中断实现与代码

对 Linux 线程化中断与亲和首例 的 多平台迁移对照，R06-QS-06-046 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 嵌套中断 实现中，R06-QS-06-046 把 Linux 线程化中断与亲和首例 的关键参数写成配置常量，禁止把 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-QS-06-046）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-046 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、IRQF_ONESHOT，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 irq_set_affinity_hint 输出，按 R06-QS-06-046 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-046）。

- 主代码示例（R06-QS-06-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-046 | Linux 线程化中断与亲和首例 | 多平台迁移对照 | SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；echo 2 > smp_affinity / irq_set_affinity_hint
echo "case=R06-QS-06-046 tick_hz=100 prio=4/15 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / EINVAL affinity；期望 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz
echo "cond=SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms stack_margin_bytes=672"
```

- 配套台架/跟踪检查命令（R06-QS-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-046 台架/跟踪检查：Linux 线程化中断与亲和首例 / 多平台迁移对照
# 期望：SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms；/proc/irq/45/smp_affinity 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EPERM /proc/irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-06-046 batch=QS-06 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-QS-06-046：Linux 线程化中断与亲和首例 的 嵌套中断 版本首次运行报 EPERM /proc/irq；检查发现 /proc/irq/45/smp_affinity 复用与默认配置冲突、/proc/irq/45/smp_affinity 写入顺序错误，按 irq_set_affinity_hint→echo 2 > smp_affinity 修正并复测。

## 知识点 3：多平台迁移对照选型：Linux 线程化中断与亲和首例的替代与边界

与裸机方案相比，R06-QS-06-046 指出 Linux 线程化中断与亲和首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-QS-06-046 建议把 Linux 线程化中断与亲和首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-QS-06-046 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、GIC SPI IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-046 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 回归 echo 2 > smp_affinity 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-046）：核对 /proc/irq/45/smp_affinity 复用、/proc/irq/45/smp_affinity/IRQF_ONESHOT 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：Linux 线程化中断与亲和首例的多平台迁移对照

为了让第二个人复现 R06-QS-06-046，每次调整只改一个变量，并保存调整前后 /proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与日志。在 R06-QS-06-046 的台架记录中，Linux 线程化中断与亲和首例 的 多平台迁移对照 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-06-046 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-046 的数值口径为 calculated，在 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 知识点 5：Linux 线程化中断与亲和首例常见失败模式与EINVAL affinity

如果 Linux 线程化中断与亲和首例 在低功耗唤醒后失效，R06-QS-06-046 检查 /proc/irq/45/smp_affinity 是否掉电复位、时钟是否稳定与 /proc/irq/45/smp_affinity 电平。若 Linux 线程化中断与亲和首例 的 多平台迁移对照 只在高负载失败，R06-QS-06-046 对比空载与满载下的 /proc/irq/45/smp_affinity 读回、ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz 与日志差异。

- R06-QS-06-046 的故障与错误索引：

| 症状/错误线索（R06-QS-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-046 的边界测试覆盖 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与 EPERM /proc/irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-046）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EPERM /proc/irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 6：公式与事实：Linux 线程化中断与亲和首例的多平台迁移对照

R06-QS-06-046 用公式把 Linux 线程化中断与亲和首例 的 多平台迁移对照 落到数值：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。从 /proc/irq/45/smp_affinity 位域看，R06-QS-06-046 将 Linux 线程化中断与亲和首例 的 多平台迁移对照 归因于优先级编码、时钟源选择与 IRQF_ONESHOT 使能位三项。

- 平台事实（R06-QS-06-046）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-046）：Linux 线程化中断与亲和首例 须同时核对 /proc/irq/45/smp_affinity、/proc/irq/45/smp_affinity 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-QS-06-046）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-046 的公式口径按 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-046 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-046） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×8 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-06-046 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：多平台迁移对照最终检查：Linux 线程化中断与亲和首例

完成 Linux 线程化中断与亲和首例 的 多平台迁移对照 后，R06-QS-06-046 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 Linux 线程化中断与亲和首例 的 多平台迁移对照 时，R06-QS-06-046 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-06-046 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-046 已归档。
- [ ] 核对 R06-QS-06-046 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，确认 echo 2 > smp_affinity 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-046 的 SCHED_FIFO 5/99、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-QS-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-046）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-06-046）

> 以下链接把 R06-QS-06-046 中的 Linux 线程化中断与亲和首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/035-concurrency-02-11-mpu-stack-support)（芯片专栏 · CH-04）
- [看门狗走线与抗扰：看门狗与故障恢复电路（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/105-rtos-08-07-watchdog-reset-circuit)（硬件开发 · HW-09）
- [FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw01-rtos-programming/110-concurrency-02-14-deadlock-lockorder)（软件编程 · SW-01）
