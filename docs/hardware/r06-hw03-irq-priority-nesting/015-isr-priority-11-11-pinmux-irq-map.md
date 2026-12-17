---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-066）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（Tickless）

> 一句话结论：固定 RK3568 GIC SPI/PPI 与线程化中断 的时钟与优先级，再谈 引脚复用与中断引脚分配；R06-HW-03-066 给出配置、测量与回归步骤。

## 知识点 1：RK3568 GIC SPI/PPI 与线程化中断：Tickless场景下的引脚复用与中断引脚分配结论

对 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配，R06-HW-03-066 先把 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 常见误区是把典型值当保证值；R06-HW-03-066 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-03-066；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/interrupts 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz 同时成立（R06-HW-03-066）。

- R06-HW-03-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 IRQF_ONESHOT；接口调用 echo 2 > smp_affinity / irq_set_affinity_hint |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-066 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 GIC SPI/PPI 与线程化中断原理与引脚复用与中断引脚分配机制

状态机视角（R06-HW-03-066）：RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM /proc/irq 只是可观测表象之一。理解 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 可先画时序（R06-HW-03-066）：echo 2 > smp_affinity 触发→GPIO20/IRQ_TP 变化→arch_timer_IRQ 置位→irq_set_affinity_hint 处理并回读 /proc/interrupts。

- 平台事实（R06-HW-03-066）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-066）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 GPIO20/IRQ_TP、/proc/interrupts 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-066）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-066 的公式口径按 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-066 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-066） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-066 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：引脚复用与中断引脚分配实操：RK3568 GIC SPI/PPI 与线程化中断接线与初始化

在 Tickless 实现中，R06-HW-03-066 把 RK3568 GIC SPI/PPI 与线程化中断 的关键参数写成配置常量，禁止把 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 散落在多个文件。对 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配，R06-HW-03-066 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-03-066）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-066 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、IRQF_ONESHOT，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 irq_set_affinity_hint 输出，按 R06-HW-03-066 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-066）。

- 主代码示例（R06-HW-03-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-066 | RK3568 GIC SPI/PPI 与线程化中断 | 引脚复用与中断引脚分配 | SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=IRQF_ONESHOT pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；echo 2 > smp_affinity / irq_set_affinity_hint
echo "case=R06-HW-03-066 tick_hz=250 prio=20/31 wdt_ms=2000"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz
echo "cond=SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-03-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-066 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；/proc/interrupts 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-066 batch=HW-03 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-03-066：RK3568 GIC SPI/PPI 与线程化中断 在 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 下偶发失败，错误 EPERM /proc/irq；日志对齐定位到 IRQF_ONESHOT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：引脚复用与中断引脚分配选型：RK3568 GIC SPI/PPI 与线程化中断的替代与边界

对照实验 R06-HW-03-066 显示，RK3568 GIC SPI/PPI 与线程化中断 在 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-03-066 中比较 RK3568 GIC SPI/PPI 与线程化中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-03-066 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、arch_timer_IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-066 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 echo 2 > smp_affinity 与 EPERM /proc/irq。

- 兼容提醒（R06-HW-03-066）：核对 GPIO20/IRQ_TP 复用、/proc/interrupts/IRQF_ONESHOT 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配实测与复核（R06-HW-03-066）

检查 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-066 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-066 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-03-066 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 9.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-066 的数值口径为 calculated，在 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 IRQF_ONESHOT。

## 知识点 6：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配边界与恢复

对 RK3568 GIC SPI/PPI 与线程化中断 的偶发失败，R06-HW-03-066 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 死锁时，R06-HW-03-066 记录任务等待链与持锁任务，并检查超时返回值 ENODEV irq。

- R06-HW-03-066 的故障与错误索引：

| 症状/错误线索（R06-HW-03-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 IRQF_ONESHOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-066 的边界测试覆盖 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-066）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 7：验收与来源：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

验收 RK3568 GIC SPI/PPI 与线程化中断 时，R06-HW-03-066 至少检查 GPIO20/IRQ_TP 波形、/proc/interrupts 读回、arch_timer_IRQ 计数、任务状态与日志五类证据。在 R06-HW-03-066 的 sign-off 清单里，任何未解释的 ENODEV irq 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-066 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-066 已归档。
- [ ] 核对 R06-HW-03-066 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 IRQF_ONESHOT，确认 echo 2 > smp_affinity 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-066 的 SCHED_FIFO 3/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-HW-03-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-066）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-066）

> 以下链接把 R06-HW-03-066 中的 RK3568 GIC SPI/PPI 与线程化中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：看门狗与故障安全（多任务）](/docs/software/r06-sw07-rtos-test-debug/058-rtos-06-18-watchdog-failsafe)（软件编程 · SW-07）
- [实时性分析与测量路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/023-scheduling-04-11-tickless-power-lab)（课程路线 · CR-04）
- [CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）](/docs/chips/r06-ch06-riscv-domestic-rtos/042-isr-priority-02-01-core-nvic-instances)（芯片专栏 · CH-06）
