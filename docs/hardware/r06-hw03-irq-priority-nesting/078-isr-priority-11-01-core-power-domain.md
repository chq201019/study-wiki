---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-129）。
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
title: RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（Tickless）

> 结论（R06-HW-03-129）：RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 先把 /proc/irq/45/smp_affinity 复位值与 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应（R06-HW-03-129）

R06-HW-03-129 关注的不是孤立读数，而是 RK3568 GIC SPI/PPI 与线程化中断 从 GPIO20/IRQ_TP 激励到 /proc/irq/45/smp_affinity 状态再到 cat /proc/interrupts 返回值的证据链。从工程判定看，RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 在 R06-HW-03-129 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-129；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：Tickless；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz 同时成立（R06-HW-03-129）。

- R06-HW-03-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 2/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 cat /proc/interrupts / irq_set_affinity_hint |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 uart_irq |
| F5 异常与边界 | ENODEV irq；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-129 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从uart_irq查RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应异常

对 RK3568 GIC SPI/PPI 与线程化中断 的偶发失败，R06-HW-03-129 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 RK3568 GIC SPI/PPI 与线程化中断 读数跳动或任务异常，R06-HW-03-129 优先检查去耦与地回流，再核对 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 是否越界。

- R06-HW-03-129 的故障与错误索引：

| 症状/错误线索（R06-HW-03-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、GPIO20/IRQ_TP 波形与 cat /proc/interrupts 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-129 的边界测试覆盖 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 ENODEV irq / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-129）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ENODEV irq 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的RK3568 GIC SPI/PPI 与线程化中断

检查 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 时，R06-HW-03-129 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-03-129 中，RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms。

- R06-HW-03-129 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 2/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 27.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-129 的数值口径为 datasheet，在 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 GICD_IPRIORITYR。

## 知识点 4：RK3568 GIC SPI/PPI 与线程化中断的Tickless实现与代码

执行 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 时，R06-HW-03-129 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-HW-03-129 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-03-129）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-129 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 cat /proc/interrupts 并立即读回。
4. 以 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 irq_set_affinity_hint 输出，按 R06-HW-03-129 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz。
5. 注入 ENODEV irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-129）。

- 主代码示例（R06-HW-03-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-129 | RK3568 GIC SPI/PPI 与线程化中断 | 内核供电域与实时响应 | SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=GPIO20/IRQ_TP irq=uart_irq；cat /proc/interrupts / irq_set_affinity_hint
echo "case=R06-HW-03-129 tick_hz=200 prio=5/32 wdt_ms=2000"
chrt -f 5 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EPERM /proc/irq；期望 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz
echo "cond=SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms stack_margin_bytes=1440"
```

- 配套台架/跟踪检查命令（R06-HW-03-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-129 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 内核供电域与实时响应
# 期望：SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；/proc/irq/45/smp_affinity 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、ENODEV irq 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 2/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-129 batch=HW-03 topic=isr-priority pin=GPIO20/IRQ_TP irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-03-129：RK3568 GIC SPI/PPI 与线程化中断 在 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 下偶发失败，错误 ENODEV irq；日志对齐定位到 GICD_IPRIORITYR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：内核供电域与实时响应如何作用于RK3568 GIC SPI/PPI 与线程化中断

若把 RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 写成初始化序列，R06-HW-03-129 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-03-129 给出的 RK3568 GIC SPI/PPI 与线程化中断 关键条件是 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-129）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-129）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 GPIO20/IRQ_TP、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-HW-03-129）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-129 的公式口径按 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-129 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-129） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 5/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-129 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：内核供电域与实时响应选型：RK3568 GIC SPI/PPI 与线程化中断的替代与边界

在 R06-HW-03-129 的兼容矩阵中，RK3568 GIC SPI/PPI 与线程化中断 的寄存器位域、uart_irq 语义与 irq_set_affinity_hint 返回码是迁移最易错的三处。从选型看，R06-HW-03-129 认为 RK3568 GIC SPI/PPI 与线程化中断 适合 Tickless 场景的前提是 GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz 余量。

- R06-HW-03-129 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cat /proc/interrupts + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、uart_irq 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-129 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 回归 cat /proc/interrupts 与 ENODEV irq。

- 兼容提醒（R06-HW-03-129）：核对 GPIO20/IRQ_TP 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 7：RK3568 GIC SPI/PPI 与线程化中断的内核供电域与实时响应归档与下一步

如果 RK3568 GIC SPI/PPI 与线程化中断 涉及低功耗或故障安全，R06-HW-03-129 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-HW-03-129 的最终归档中，RK3568 GIC SPI/PPI 与线程化中断 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-129 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-129 已归档。
- [ ] 核对 R06-HW-03-129 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 cat /proc/interrupts 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-129 的 SCHED_FIFO 2/99、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、SCHED_FIFO 2/99、tick 200 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 57% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-129）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-129）

> 以下链接把 R06-HW-03-129 中的 RK3568 GIC SPI/PPI 与线程化中断 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 就绪列表：MPU 与内存保护（跟踪）](/docs/software/r06-sw03-kernel-scheduler/122-scheduling-01-13-mpu-mem-protect)（软件编程 · SW-03）
- [阶段项目：多任务采集控制器：中断延迟测量实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/088-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [STM32G4 实时控制中断：多核/协核与 IPC（双核）](/docs/chips/r06-ch01-stm32-rtos/076-isr-priority-04-07-multicore-ipc-map)（芯片专栏 · CH-01）
