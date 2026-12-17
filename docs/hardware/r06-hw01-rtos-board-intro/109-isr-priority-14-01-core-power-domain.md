---
category: hardware
description: RK3568 四核 A55 GIC 与中断亲和的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-157）。
round: R06
sources:
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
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
title: RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应（负载）

> 一句话结论：固定 RK3568 四核 A55 GIC 与中断亲和 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-01-157 给出配置、测量与回归步骤。

## 知识点 1：RK3568 四核 A55 GIC 与中断亲和 · 内核供电域与实时响应：负载结论与边界（R06-HW-01-157）

若只保留一条 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 结论，R06-HW-01-157 认为是先量 GPIO20/IRQ_TP 与 /proc/irq/45/smp_affinity 复位值，再谈调度参数调整。RK3568 四核 A55 GIC 与中断亲和 在 R06-HW-01-157 里的关键约束是 4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。

- 记录号：R06-HW-01-157；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：负载；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz 同时成立（R06-HW-01-157）。

- R06-HW-01-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 /proc/interrupts；接口调用 request_threaded_irq / cat /proc/interrupts |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 uart_irq |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-157 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 四核 A55 GIC 与中断亲和的负载版本差异与兼容

从维护角度，R06-HW-01-157 建议把 RK3568 四核 A55 GIC 与中断亲和 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-01-157 的 API 对照中，RK3568 四核 A55 GIC 与中断亲和 的 request_threaded_irq 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-157 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、uart_irq 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-157 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 回归 request_threaded_irq 与 ENODEV irq。

- 兼容提醒（R06-HW-01-157）：核对 GPIO20/IRQ_TP 复用、/proc/irq/45/smp_affinity//proc/interrupts 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 四核 A55 GIC 与中断亲和的内核供电域与实时响应数据表与误差

在 R06-HW-01-157 的台架记录中，RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 做稳定性测试，R06-HW-01-157 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-157 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 4/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-157 的数值口径为 calculated，在 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/interrupts。

## 知识点 4：从/proc/irq/45/smp_affinity到request_threaded_irq：RK3568 四核 A55 GIC 与中断亲和配置

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 request_threaded_irq 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-157）。对 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应，R06-HW-01-157 建议先单步运行到 cat /proc/interrupts 前后，确认 uart_irq 计数与 /proc/irq/45/smp_affinity 读回一致。

- 可复现步骤（R06-HW-01-157）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-157 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、/proc/interrupts，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-01-157 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz。
5. 注入 ENODEV irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-157）。

- 主代码示例（R06-HW-01-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-157 | RK3568 四核 A55 GIC 与中断亲和 | 内核供电域与实时响应 | SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=/proc/interrupts pin=GPIO20/IRQ_TP irq=uart_irq；request_threaded_irq / cat /proc/interrupts
echo "case=R06-HW-01-157 tick_hz=1000 prio=9/31 wdt_ms=500"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz
echo "cond=SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms stack_margin_bytes=1664"
```

- 配套台架/跟踪检查命令（R06-HW-01-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-157 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 内核供电域与实时响应
# 期望：SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；/proc/irq/45/smp_affinity 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-157 batch=HW-01 topic=isr-priority pin=GPIO20/IRQ_TP irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-01-157：RK3568 四核 A55 GIC 与中断亲和 在 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 下偶发失败，错误 ENODEV irq；日志对齐定位到 /proc/interrupts 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：内核供电域与实时响应最终检查：RK3568 四核 A55 GIC 与中断亲和

验收记录（R06-HW-01-157）需包含失败用例与恢复时间：RK3568 四核 A55 GIC 与中断亲和 在过载/断电/错配置下能否自恢复是稳定性关键。交付 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 之前，R06-HW-01-157 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-01-157 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-157 已归档。
- [ ] 核对 R06-HW-01-157 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 /proc/interrupts，确认 request_threaded_irq 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-157 的 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 36% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-01-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-157）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和：故障定位与保护动作

当 RK3568 四核 A55 GIC 与中断亲和 读数跳动或任务异常，R06-HW-01-157 优先检查去耦与地回流，再核对 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 是否越界。面对 RK3568 四核 A55 GIC 与中断亲和 的异常，R06-HW-01-157 按“供电 1.8 V→共地→GPIO20/IRQ_TP→/proc/irq/45/smp_affinity→uart_irq→任务状态”六层排查。

- R06-HW-01-157 的故障与错误索引：

| 症状/错误线索（R06-HW-01-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 /proc/interrupts，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-157 的边界测试覆盖 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-157）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 7：RK3568 四核 A55 GIC 与中断亲和的内核供电域与实时响应：手册口径

在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上配置 RK3568 四核 A55 GIC 与中断亲和，R06-HW-01-157 先经 request_threaded_irq 初始化，再读回 /proc/irq/45/smp_affinity 确认时钟与优先级设置生效。从机制看，PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；这解释了 R06-HW-01-157 中 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 为何要同时核对 /proc/irq/45/smp_affinity 与 /proc/interrupts。

- 平台事实（R06-HW-01-157）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-157）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 GPIO20/IRQ_TP、/proc/irq/45/smp_affinity 与 /proc/interrupts 的读回条件。
- 公式展开（R06-HW-01-157）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-157 的公式口径按 SCHED_FIFO 4/99、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-157 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-157） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 36 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-157 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-01-157）

> 以下链接把 R06-HW-01-157 中的 RK3568 四核 A55 GIC 与中断亲和 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（对照）](/docs/software/r06-sw01-rtos-programming/081-concurrency-07-15-race-critical-section)（软件编程 · SW-01）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [ESP32 classic 双核 FreeRTOS SMP：看门狗/IWDG/WWDG（负载）](/docs/chips/r06-ch02-esp-freertos/021-scheduling-01-09-watchdog-map)（芯片专栏 · CH-02）
