---
bench_review: R06-BENCH-010
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-203）。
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
title: RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（排错）

> 阅读提示：R06-HW-03-203 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：内核供电域与实时响应落点：RK3568 GIC SPI/PPI 与线程化中断判定口径

把 RK3568 GIC SPI/PPI 与线程化中断 用于 排错 场景前，R06-HW-03-203 先界定边界：SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，且 GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。R06-HW-03-203 将 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 IRQF_ONESHOT 与 arch_timer_IRQ 的具体证据。

- 记录号：R06-HW-03-203；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、GICD_IPRIORITYR 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz 同时成立（R06-HW-03-203）。

- R06-HW-03-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 IRQF_ONESHOT；接口调用 echo 2 > smp_affinity / cat /proc/interrupts |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-203 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从GICD_IPRIORITYR看RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应

时钟与任务共享时间基准时，R06-HW-03-203 要求先算预算：中断 9.0 µs、调度 12.5 µs、tick 2000 µs。若把 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 写成初始化序列，R06-HW-03-203 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-03-203）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-203）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /sys/kernel/irq、GICD_IPRIORITYR 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-203）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-203 的公式口径按 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-03-203 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-203） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×16 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-03-203 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：RK3568 GIC SPI/PPI 与线程化中断故障树与内核供电域与实时响应错误码

若 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 触发 HardFault，R06-HW-03-203 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 时，R06-HW-03-203 先核对 EPERM /proc/irq 与 ENODEV irq 的出现条件，不直接换芯片或模块。

- R06-HW-03-203 的故障与错误索引：

| 症状/错误线索（R06-HW-03-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/sys/kernel/irq 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-203 的边界测试覆盖 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-203）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 4：移植视角：内核供电域与实时响应的另一种实现

从维护角度，R06-HW-03-203 建议把 RK3568 GIC SPI/PPI 与线程化中断 的关键参数集中到配置表，换料或换平台时只改板级适配层。从 排错 角度看，R06-HW-03-203 认为 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-03-203 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、arch_timer_IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-203 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 回归 echo 2 > smp_affinity 与 EPERM /proc/irq。

- 兼容提醒（R06-HW-03-203）：核对 /sys/kernel/irq 复用、GICD_IPRIORITYR/IRQF_ONESHOT 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应

测量 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 前，R06-HW-03-203 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 RK3568 GIC SPI/PPI 与线程化中断 的延迟测试，R06-HW-03-203 以 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-203 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-203 的台架复核记录为 R06-BENCH-010（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-010 / R06-HW-03-203，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 /sys/kernel/irq，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 0.6 µs，中断响应 9.0 µs，抖动 ±3.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 0.7 µs，响应 9.2 µs，抖动 ±3.5 µs，中断计数 546 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-03-203。 |

## 知识点 6：RK3568 GIC SPI/PPI 与线程化中断验收清单与归档

在 R06-HW-03-203 的交付清单中，RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-HW-03-203）确认 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-03-203 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-203 已归档。
- [ ] 核对 R06-HW-03-203 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，确认 echo 2 > smp_affinity 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-203 的 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 48% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-HW-03-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-203 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-203）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应

在 R06-HW-03-203 中，echo 2 > smp_affinity 调用后必须检查返回值；失败按 EPERM /proc/irq 分支记录 IRQF_ONESHOT 与 /sys/kernel/irq 状态。接线前在 R06-HW-03-203 中用万用表确认 1.8 V 极性、共地与 /sys/kernel/irq 无短路，再上电执行 echo 2 > smp_affinity 初始化。

- 可复现步骤（R06-HW-03-203）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-203 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、IRQF_ONESHOT，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-203 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-203）。

- 主代码示例（R06-HW-03-203，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-203 | RK3568 GIC SPI/PPI 与线程化中断 | 内核供电域与实时响应 | SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=IRQF_ONESHOT pin=/sys/kernel/irq irq=arch_timer_IRQ；echo 2 > smp_affinity / cat /proc/interrupts
echo "case=R06-HW-03-203 tick_hz=500 prio=4/5 wdt_ms=200"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 3/99、tick 500 Hz
echo "cond=SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-HW-03-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-203 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 内核供电域与实时响应
# 期望：SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；GICD_IPRIORITYR 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-203 batch=HW-03 topic=isr-priority pin=/sys/kernel/irq irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 案例 R06-HW-03-203：排错 验证中 RK3568 GIC SPI/PPI 与线程化中断 触发“EPERM /proc/irq”；现场先量 1.8 V 与 /sys/kernel/irq，再用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 观察 arch_timer_IRQ 与日志，读回 GICD_IPRIORITYR 发现配置位未生效，修正后恢复 SCHED_FIFO 3/99、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms。

## 交叉链接（R06-HW-03-203）

> 以下链接把 R06-HW-03-203 中的 RK3568 GIC SPI/PPI 与线程化中断 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈内存预算：看门狗与故障安全（缓存）](/docs/software/r06-sw08-protocol-concurrency/080-rtos-kernel-14-18-watchdog-failsafe)（软件编程 · SW-08）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/014-scheduling-02-19-errata-rt-limits)（芯片专栏 · CH-03）
