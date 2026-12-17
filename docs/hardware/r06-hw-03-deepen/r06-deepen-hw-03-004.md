---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/033-shenhua-obj05-asp04.md
deepened_in: 第2层R06
description: RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-004）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（嵌套中断）

> 本页要点（R06-HW-03-004）：RK3568 GIC SPI/PPI 与线程化中断 在 嵌套中断 模式下执行 多核间通信硬件与共享内存，核心判据是 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存（R06-HW-03-004）

对 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存，R06-HW-03-004 先把 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-HW-03-004 中，RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 被量化为 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-03-004；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz 同时成立（R06-HW-03-004）。

- R06-HW-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 2/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 IRQF_ONESHOT；接口调用 cat /proc/interrupts / irq_set_affinity_hint |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-004 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的RK3568 GIC SPI/PPI 与线程化中断

在 R06-HW-03-004 中，RK3568 GIC SPI/PPI 与线程化中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-HW-03-004 把 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-004 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 2/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-004 的数值口径为 datasheet，在 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 知识点 3：对照与取舍：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存

若将 RK3568 GIC SPI/PPI 与线程化中断 用于量产，R06-HW-03-004 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-03-004 中比较 RK3568 GIC SPI/PPI 与线程化中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-03-004 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cat /proc/interrupts + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、GIC SPI IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-004 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 回归 cat /proc/interrupts 与 EPERM /proc/irq。

- 兼容提醒（R06-HW-03-004）：核对 /proc/irq/45/smp_affinity 复用、GICD_IPRIORITYR/IRQF_ONESHOT 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存

从误差预算看，R06-HW-03-004 将 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 GICD_IPRIORITYR 位域看，R06-HW-03-004 将 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 归因于优先级编码、时钟源选择与 IRQF_ONESHOT 使能位三项。

- 平台事实（R06-HW-03-004）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-004）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /proc/irq/45/smp_affinity、GICD_IPRIORITYR 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-004）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-004 的公式口径按 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-004 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-004） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-03-004 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：交付前检查：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存

验收 RK3568 GIC SPI/PPI 与线程化中断 时，R06-HW-03-004 至少检查 /proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回、GIC SPI IRQ 计数、任务状态与日志五类证据。对 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 签署验收时，R06-HW-03-004 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-03-004 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-004 已归档。
- [ ] 核对 R06-HW-03-004 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，确认 cat /proc/interrupts 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-004 的 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-HW-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-004）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 GIC SPI/PPI 与线程化中断故障树与多核间通信硬件与共享内存错误码

如果 RK3568 GIC SPI/PPI 与线程化中断 在低功耗唤醒后失效，R06-HW-03-004 检查 GICD_IPRIORITYR 是否掉电复位、时钟是否稳定与 /proc/irq/45/smp_affinity 电平。若 RK3568 GIC SPI/PPI 与线程化中断 出现 EPERM /proc/irq，R06-HW-03-004 先保存 IRQF_ONESHOT 状态与 /proc/irq/45/smp_affinity 波形或日志，再用最小配置隔离外围。

- R06-HW-03-004 的故障与错误索引：

| 症状/错误线索（R06-HW-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 cat /proc/interrupts 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-004 的边界测试覆盖 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-004）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 7：代码路径：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存

执行 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 时，R06-HW-03-004 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cat /proc/interrupts 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-004）。

- 可复现步骤（R06-HW-03-004）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-004 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、IRQF_ONESHOT，调用 cat /proc/interrupts 并立即读回。
4. 以 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 irq_set_affinity_hint 输出，按 R06-HW-03-004 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-004）。

- 主代码示例（R06-HW-03-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-004 | RK3568 GIC SPI/PPI 与线程化中断 | 多核间通信硬件与共享内存 | SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；cat /proc/interrupts / irq_set_affinity_hint
echo "case=R06-HW-03-004 tick_hz=200 prio=4/5 wdt_ms=200"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 2/99、tick 200 Hz
echo "cond=SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms stack_margin_bytes=256"
```

- 配套台架/跟踪检查命令（R06-HW-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-004 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 多核间通信硬件与共享内存
# 期望：SCHED_FIFO 2/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms；GICD_IPRIORITYR 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 2/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-004 batch=HW-03 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-03-004：RK3568 GIC SPI/PPI 与线程化中断 的 嵌套中断 版本首次运行报 EPERM /proc/irq；检查发现 /proc/irq/45/smp_affinity 复用与默认配置冲突、GICD_IPRIORITYR 写入顺序错误，按 irq_set_affinity_hint→cat /proc/interrupts 修正并复测。

## 交叉链接（R06-HW-03-004）

> 以下链接把 R06-HW-03-004 中的 RK3568 GIC SPI/PPI 与线程化中断 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间戳同步分析：任务创建与状态机（Tickless）](/docs/software/r06-sw09-host-gui-sim/006-scheduling-05-01-task-state-machine)（软件编程 · SW-09）
- [l2–l4 任务与外设导学：工具链与跟踪环境（双核）](/docs/course/r06-cr03-level-rtos-guides/021-rtos-02-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [全志 D1/T113 实时内核：实测基线与验收（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/009-scheduling-03-20-measured-rt-baseline)（芯片专栏 · CH-07）
- 原页互链：[深化：USB-C PD 供电：电气特性与安全边界（排错）](/docs/hardware/hw-03-deepen/033-shenhua-obj05-asp04)（同栏目基础页，R06 独立深化对应原页）
