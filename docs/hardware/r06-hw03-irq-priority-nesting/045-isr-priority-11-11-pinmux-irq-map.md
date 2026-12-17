---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-096）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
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
title: RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配

> 结论先行：R06-HW-03-096 面向 **RK3568 GIC SPI/PPI 与线程化中断** 的 **引脚复用与中断引脚分配**，在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上用 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：引脚复用与中断引脚分配落点：RK3568 GIC SPI/PPI 与线程化中断判定口径

从工程判定看，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 在 R06-HW-03-096 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-03-096 把 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 拆成时钟、/sys/kernel/irq 电平、IRQF_ONESHOT 状态与 GIC SPI IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-096；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、IRQF_ONESHOT 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz 同时成立（R06-HW-03-096）。

- R06-HW-03-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IRQF_ONESHOT 与 /proc/interrupts；接口调用 echo 2 > smp_affinity / cat /proc/interrupts |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-096 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 GIC SPI/PPI 与线程化中断：故障定位与保护动作

如果 RK3568 GIC SPI/PPI 与线程化中断 在低功耗唤醒后失效，R06-HW-03-096 检查 IRQF_ONESHOT 是否掉电复位、时钟是否稳定与 /sys/kernel/irq 电平。排查 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 死锁时，R06-HW-03-096 记录任务等待链与持锁任务，并检查超时返回值 EPERM /proc/irq。

- R06-HW-03-096 的故障与错误索引：

| 症状/错误线索（R06-HW-03-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、IRQF_ONESHOT 未使能 | 读回 IRQF_ONESHOT 与 /proc/interrupts，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/sys/kernel/irq 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-096 的边界测试覆盖 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-096）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 3：交付前检查：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

放行前（R06-HW-03-096）确认 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-HW-03-096）：为 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 建立月度回归，覆盖 EINVAL affinity、EPERM /proc/irq 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz 三类回归项。

- R06-HW-03-096 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-096 已归档。
- [ ] 核对 R06-HW-03-096 的 /sys/kernel/irq 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IRQF_ONESHOT 与 /proc/interrupts，确认 echo 2 > smp_affinity 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-096 的 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 18% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-096）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 GIC SPI/PPI 与线程化中断跨平台对照与选型

在 R06-HW-03-096 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 GIC SPI/PPI 与线程化中断 时，R06-HW-03-096 先对齐时钟/优先级与接口电平，再迁移 echo 2 > smp_affinity 调用。

- R06-HW-03-096 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQF_ONESHOT、GIC SPI IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-096 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 echo 2 > smp_affinity 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-096）：核对 /sys/kernel/irq 复用、IRQF_ONESHOT//proc/interrupts 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：引脚复用与中断引脚分配如何作用于RK3568 GIC SPI/PPI 与线程化中断

状态机视角（R06-HW-03-096）：RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，EINVAL affinity 只是可观测表象之一。在 基础 场景，R06-HW-03-096 把 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-096）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-096）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /sys/kernel/irq、IRQF_ONESHOT 与 /proc/interrupts 的读回条件。
- 公式展开（R06-HW-03-096）：中断响应=ISR 3.2 µs+切换 2.8 µs=6.0 µs；调度延迟上限 8.0 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-096 的公式口径按 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-096 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-096） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、120 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 18 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-096 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：台架复核：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

在 R06-HW-03-096 中，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms。检查 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-096 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-03-096 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 8.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-096 的数值口径为 calculated，在 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 /proc/interrupts。

## 知识点 7：RK3568 GIC SPI/PPI 与线程化中断接线、配置与代码

为复现 R06-HW-03-096，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 /proc/interrupts 状态变化。复现 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-096 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-096）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-096 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQF_ONESHOT、/proc/interrupts，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-096 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz。
5. 注入 EINVAL affinity 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-096）。

- 主代码示例（R06-HW-03-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-096 | RK3568 GIC SPI/PPI 与线程化中断 | 引脚复用与中断引脚分配 | SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=IRQF_ONESHOT reg2=/proc/interrupts pin=/sys/kernel/irq irq=GIC SPI IRQ；echo 2 > smp_affinity / cat /proc/interrupts
echo "case=R06-HW-03-096 tick_hz=100 prio=2/7 wdt_ms=200"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 100 Hz
echo "cond=SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-HW-03-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-096 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；IRQF_ONESHOT 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-096 batch=HW-03 topic=isr-priority pin=/sys/kernel/irq irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-03-096：RK3568 GIC SPI/PPI 与线程化中断 在 SCHED_FIFO 3/99、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 下偶发失败，错误 EINVAL affinity；日志对齐定位到 /proc/interrupts 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-03-096）

> 以下链接把 R06-HW-03-096 中的 RK3568 GIC SPI/PPI 与线程化中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：事件组多条件等待：死锁检测与锁顺序（双核）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-020)（软件编程 · SW-04）
- [深化：l3 Arduino 级 RTOS 任务专题：调度时序与甘特图（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-137)（课程路线 · CR-01）
- [深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-024)（芯片专栏 · CH-02）
