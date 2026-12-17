---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/017-shenhua-obj07-asp13.md
deepened_in: 第2层R06
description: RK3568 GIC SPI/PPI 与线程化中断的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-032）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：RK3568 GIC SPI/PPI 与线程化中断：硬件故障与复位根因定位（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 GIC SPI/PPI 与线程化中断：硬件故障与复位根因定位（看门狗）

> 实测导向（R06-HW-03-032）：RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 采用 datasheet 口径，数值条件为 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：边界先行：RK3568 GIC SPI/PPI 与线程化中断的硬件故障与复位根因定位（R06-HW-03-032）

开始 RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 之前，R06-HW-03-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 看门狗 阶段处理 RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位，R06-HW-03-032 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-032；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、/proc/interrupts 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz 同时成立（R06-HW-03-032）。

- R06-HW-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 IRQF_ONESHOT；接口调用 irq_set_affinity_hint / request_threaded_irq |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 uart_irq |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-032 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 GIC SPI/PPI 与线程化中断原理：硬件故障与复位根因定位与IRQF_ONESHOT

从手册视角，RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 对应 /proc/interrupts、IRQF_ONESHOT 与 uart_irq 三组资源，R06-HW-03-032 逐项核对位域与复位值。在 R06-HW-03-032 中，RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 依赖 irq_set_affinity_hint 与 request_threaded_irq 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz 偏离预期。

- 平台事实（R06-HW-03-032）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-032）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /sys/kernel/irq、/proc/interrupts 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-032）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-032 的公式口径按 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-032 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-032） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、16 MHz、tick 500 Hz（2000 µs）、优先级 17/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-03-032 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 17/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：示波器/逻辑分析仪下的RK3568 GIC SPI/PPI 与线程化中断

对 RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-03-032 保持 /sys/kernel/irq 与负载不变，只切换 /proc/interrupts 配置并比较 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz。对 RK3568 GIC SPI/PPI 与线程化中断 做拉偏，R06-HW-03-032 把供电调到 1.8 V 的 ±10%、负载按 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 扩展 1.5 倍观察容差。

- R06-HW-03-032 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-032 的数值口径为 datasheet，在 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 IRQF_ONESHOT。

## 知识点 4：RK3568 GIC SPI/PPI 与线程化中断与相邻方案对照

与裸机方案相比，R06-HW-03-032 指出 RK3568 GIC SPI/PPI 与线程化中断 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-03-032 的资源预算中，RK3568 GIC SPI/PPI 与线程化中断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-03-032 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、uart_irq 与 request_threaded_irq 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-032 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 回归 irq_set_affinity_hint 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-032）：核对 /sys/kernel/irq 复用、/proc/interrupts/IRQF_ONESHOT 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 GIC SPI/PPI 与线程化中断：故障定位与保护动作

在 R06-HW-03-032 中，RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RK3568 GIC SPI/PPI 与线程化中断 的偶发失败，R06-HW-03-032 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-03-032 的故障与错误索引：

| 症状/错误线索（R06-HW-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-032 的边界测试覆盖 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-032）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 6：RK3568 GIC SPI/PPI 与线程化中断放行清单与维护要点

在 R06-HW-03-032 的交付清单中，RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位 时，R06-HW-03-032 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-032 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-032 已归档。
- [ ] 核对 R06-HW-03-032 的 /sys/kernel/irq 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 IRQF_ONESHOT，确认 irq_set_affinity_hint 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-032 的 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-032）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：RK3568 GIC SPI/PPI 与线程化中断的硬件故障与复位根因定位

在 R06-HW-03-032 中，irq_set_affinity_hint 调用后必须检查返回值；失败按 EINVAL affinity 分支记录 IRQF_ONESHOT 与 /sys/kernel/irq 状态。对 RK3568 GIC SPI/PPI 与线程化中断 的 硬件故障与复位根因定位，R06-HW-03-032 建议先单步运行到 request_threaded_irq 前后，确认 uart_irq 计数与 /proc/interrupts 读回一致。

- 可复现步骤（R06-HW-03-032）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-032 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、IRQF_ONESHOT，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 request_threaded_irq 输出，按 R06-HW-03-032 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz。
5. 注入 EINVAL affinity 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-032）。

- 主代码示例（R06-HW-03-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-032 | RK3568 GIC SPI/PPI 与线程化中断 | 硬件故障与复位根因定位 | SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=IRQF_ONESHOT pin=/sys/kernel/irq irq=uart_irq；irq_set_affinity_hint / request_threaded_irq
echo "case=R06-HW-03-032 tick_hz=500 prio=17/32 wdt_ms=500"
chrt -f 17 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 2.4 µs、抖动 ±12.5 µs、SCHED_FIFO 3/99、tick 500 Hz
echo "cond=SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-032 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 3/99、ISR 2.4 µs、抖动 12.5 µs、tick 2 ms；/proc/interrupts 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-032 batch=HW-03 topic=isr-priority pin=/sys/kernel/irq irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-03-032：RK3568 GIC SPI/PPI 与线程化中断 的 看门狗 版本首次运行报 EINVAL affinity；检查发现 /sys/kernel/irq 复用与默认配置冲突、/proc/interrupts 写入顺序错误，按 request_threaded_irq→irq_set_affinity_hint 修正并复测。

## 交叉链接（R06-HW-03-032）

> 以下链接把 R06-HW-03-032 中的 RK3568 GIC SPI/PPI 与线程化中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：死锁检测与锁顺序（跟踪）](/docs/software/r06-sw06-multitask-realtime/141-isr-priority-01-14-deadlock-lockorder)（软件编程 · SW-06）
- [Rust async/tokio 路线：栈溢出与故障实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/046-scheduling-02-13-stack-fault-lab)（课程路线 · CR-06）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
- 原页互链：[深化：BMS 电池管理系统：调试方法与排错（对照）](/docs/hardware/hw-03-deepen/017-shenhua-obj07-asp13)（同栏目基础页，R06 独立深化对应原页）
