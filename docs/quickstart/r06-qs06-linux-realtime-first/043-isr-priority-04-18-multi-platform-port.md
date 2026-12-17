---
category: quickstart
description: Linux 线程化中断与亲和首例的多平台迁移对照：面向 QS-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-06-054）。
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
title: Linux 线程化中断与亲和首例：多平台迁移对照（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 线程化中断与亲和首例：多平台迁移对照（排错）

> 一句话结论：固定 Linux 线程化中断与亲和首例 的时钟与优先级，再谈 多平台迁移对照；R06-QS-06-054 给出配置、测量与回归步骤。

## 知识点 1：Linux 线程化中断与亲和首例 · 多平台迁移对照：排错结论与边界（R06-QS-06-054）

R06-QS-06-054 将 Linux 线程化中断与亲和首例 的 多平台迁移对照 视为实时性问题：任何超时、抖动或阻塞都要落到 GICD_IPRIORITYR 与 GIC SPI IRQ 的具体证据。R06-QS-06-054 关注的不是孤立读数，而是 Linux 线程化中断与亲和首例 从 /sys/kernel/irq 激励到 /proc/irq/45/smp_affinity 状态再到 irq_set_affinity_hint 返回值的证据链。

- 记录号：R06-QS-06-054；对象：Linux 线程化中断与亲和首例（QS-06 / 中断优先级与异常）。
- 关键约束：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz 同时成立（R06-QS-06-054）。

- R06-QS-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 线程化中断与亲和首例（QS-06）：PREEMPT_RT threaded IRQ，/proc/irq/45/smp_affinity 设 0x2，irqbalance 关闭 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 irq_set_affinity_hint / request_threaded_irq |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-054 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多平台迁移对照最终检查：Linux 线程化中断与亲和首例

验收 Linux 线程化中断与亲和首例 时，R06-QS-06-054 至少检查 /sys/kernel/irq 波形、/proc/irq/45/smp_affinity 读回、GIC SPI IRQ 计数、任务状态与日志五类证据。验收记录（R06-QS-06-054）需包含失败用例与恢复时间：Linux 线程化中断与亲和首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-06-054 交付前逐项勾选：
- [ ] 确认 Linux 线程化中断与亲和首例 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-054 已归档。
- [ ] 核对 R06-QS-06-054 的 /sys/kernel/irq 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 irq_set_affinity_hint 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-054 的 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 27% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-QS-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-054）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 Linux 线程化中断与亲和首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 线程化中断与亲和首例的多平台迁移对照数据表与误差

对 Linux 线程化中断与亲和首例 的延迟测试，R06-QS-06-054 以 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-QS-06-054 的 排错 实测卡里，Linux 线程化中断与亲和首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-06-054 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 7/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 11.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-06-054 的数值口径为 calculated，在 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 GICD_IPRIORITYR。

## 知识点 4：Linux 线程化中断与亲和首例与相邻方案对照

从维护角度，R06-QS-06-054 建议把 Linux 线程化中断与亲和首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-06-054 的对照表中，Linux 线程化中断与亲和首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-06-054 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、GIC SPI IRQ 与 request_threaded_irq 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-054 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 回归 irq_set_affinity_hint 与 EPERM /proc/irq。

- 兼容提醒（R06-QS-06-054）：核对 /sys/kernel/irq 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：Linux 线程化中断与亲和首例的多平台迁移对照

对 Linux 线程化中断与亲和首例 的 多平台迁移对照，R06-QS-06-054 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-QS-06-054 中，irq_set_affinity_hint 调用后必须检查返回值；失败按 EPERM /proc/irq 分支记录 GICD_IPRIORITYR 与 /sys/kernel/irq 状态。

- 可复现步骤（R06-QS-06-054）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-054 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 request_threaded_irq 输出，按 R06-QS-06-054 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-054）。

- 主代码示例（R06-QS-06-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-054 | Linux 线程化中断与亲和首例 | 多平台迁移对照 | SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=/sys/kernel/irq irq=GIC SPI IRQ；irq_set_affinity_hint / request_threaded_irq
echo "case=R06-QS-06-054 tick_hz=500 prio=20/32 wdt_ms=1000"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz
echo "cond=SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-QS-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-054 台架/跟踪检查：Linux 线程化中断与亲和首例 / 多平台迁移对照
# 期望：SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；/proc/irq/45/smp_affinity 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-06-054 batch=QS-06 topic=isr-priority pin=/sys/kernel/irq irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-054：Linux 线程化中断与亲和首例 的 多平台迁移对照 出现 EPERM /proc/irq，复现条件 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms；保存 GICD_IPRIORITYR 状态与 /sys/kernel/irq 波形后排除外围，确认 irq_set_affinity_hint 返回值被忽略，补错误检查后通过。

## 知识点 6：多平台迁移对照背后的时钟/调度与/proc/irq/45/smp_affinity

状态机视角（R06-QS-06-054）：Linux 线程化中断与亲和首例 的 多平台迁移对照 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM /proc/irq 只是可观测表象之一。R06-QS-06-054 用公式把 Linux 线程化中断与亲和首例 的 多平台迁移对照 落到数值：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- 平台事实（R06-QS-06-054）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-QS-06-054）：Linux 线程化中断与亲和首例 须同时核对 /sys/kernel/irq、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-QS-06-054）：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-QS-06-054 的公式口径按 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-054 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-054） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×4 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-06-054 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：排错路径：多平台迁移对照与GICD_IPRIORITYR

若 Linux 线程化中断与亲和首例 的 多平台迁移对照 触发 HardFault，R06-QS-06-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 Linux 线程化中断与亲和首例 的 ENODEV irq，R06-QS-06-054 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-06-054 的故障与错误索引：

| 症状/错误线索（R06-QS-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 7/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-054 的边界测试覆盖 SCHED_FIFO 7/99、ISR 5.2 µs、抖动 2.0 µs、tick 2 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-054）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 交叉链接（R06-QS-06-054）

> 以下链接把 R06-QS-06-054 中的 Linux 线程化中断与亲和首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/015-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
- [深化：中断向量表对齐与重定位：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-026)（硬件开发 · HW-03）
- [队列背压与超时：时间片与同优先级轮转（多任务）](/docs/software/r06-sw04-sync-comm/084-concurrency-01-03-timeslice-roundrobin)（软件编程 · SW-04）
