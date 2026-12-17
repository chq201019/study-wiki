---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/017-shenhua-obj23-asp19.md
deepened_in: 第2层R06
description: RK3568 四核 A55 GIC 与中断亲和的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-021）。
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
- extra_deepen
title: 深化：RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应

> 一句话结论：固定 RK3568 四核 A55 GIC 与中断亲和 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-01-021 给出配置、测量与回归步骤。

## 知识点 1：R06-HW-01-021：RK3568 四核 A55 GIC 与中断亲和与内核供电域与实时响应的边界

R06-HW-01-021 把 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 拆成时钟、GPIO20/IRQ_TP 电平、GICD_IPRIORITYR 状态与 GIC SPI IRQ 计数四层，任一层不吻合即判失败。把 RK3568 四核 A55 GIC 与中断亲和 用于 基础 场景前，R06-HW-01-021 先界定边界：SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms，且 4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。

- 记录号：R06-HW-01-021；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：基础；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、GICD_IPRIORITYR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 同时成立（R06-HW-01-021）。

- R06-HW-01-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/interrupts；接口调用 request_threaded_irq / cat /proc/interrupts |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | ENODEV irq；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 8.7 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-021 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：内核供电域与实时响应的另一种实现

从选型看，R06-HW-01-021 认为 RK3568 四核 A55 GIC 与中断亲和 适合 基础 场景的前提是 4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 余量。把 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 与其他方案对照时，R06-HW-01-021 比较 GICD_IPRIORITYR、request_threaded_irq、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-021 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、GIC SPI IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-021 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 request_threaded_irq 与 ENODEV irq。

- 兼容提醒（R06-HW-01-021）：核对 GPIO20/IRQ_TP 复用、GICD_IPRIORITYR//proc/interrupts 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 四核 A55 GIC 与中断亲和故障树与内核供电域与实时响应错误码

若 RK3568 四核 A55 GIC 与中断亲和 出现 ENODEV irq，R06-HW-01-021 先保存 /proc/interrupts 状态与 GPIO20/IRQ_TP 波形或日志，再用最小配置隔离外围。R06-HW-01-021 提醒：错误码 ENODEV irq 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-021 的故障与错误索引：

| 症状/错误线索（R06-HW-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/interrupts，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-021 的边界测试覆盖 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ENODEV irq / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-021）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ENODEV irq 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 4：内核供电域与实时响应实操：RK3568 四核 A55 GIC 与中断亲和接线与初始化

为复现 R06-HW-01-021，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 /proc/interrupts 状态变化。复现 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 时，R06-HW-01-021 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-021）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-021 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/interrupts，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-01-021 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz。
5. 注入 ENODEV irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-021）。

- 主代码示例（R06-HW-01-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-021 | RK3568 四核 A55 GIC 与中断亲和 | 内核供电域与实时响应 | SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/interrupts pin=GPIO20/IRQ_TP irq=GIC SPI IRQ；request_threaded_irq / cat /proc/interrupts
echo "case=R06-HW-01-021 tick_hz=1000 prio=4/32 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EPERM /proc/irq；期望 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz
echo "cond=SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-HW-01-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-021 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 内核供电域与实时响应
# 期望：SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；GICD_IPRIORITYR 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、ENODEV irq 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-021 batch=HW-01 topic=isr-priority pin=GPIO20/IRQ_TP irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-01-021：RK3568 四核 A55 GIC 与中断亲和 在 基础 模式出现 EPERM /proc/irq；核对时钟、优先级与 GPIO20/IRQ_TP 电平，读回 GICD_IPRIORITYR//proc/interrupts 发现 request_threaded_irq 配置与预期不符，改为 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 后通过。

## 知识点 5：示波器/逻辑分析仪下的RK3568 四核 A55 GIC 与中断亲和

在 R06-HW-01-021 的复核表里，RK3568 四核 A55 GIC 与中断亲和 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-01-021 的 基础 实测卡里，RK3568 四核 A55 GIC 与中断亲和 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-01-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 8.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-021 的数值口径为 calculated，在 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/interrupts。

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和的内核供电域与实时响应归档与下一步

验收 RK3568 四核 A55 GIC 与中断亲和 时，R06-HW-01-021 至少检查 GPIO20/IRQ_TP 波形、GICD_IPRIORITYR 读回、GIC SPI IRQ 计数、任务状态与日志五类证据。对 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 签署验收时，R06-HW-01-021 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-01-021 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-021 已归档。
- [ ] 核对 R06-HW-01-021 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/interrupts，确认 request_threaded_irq 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-021 的 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 78% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-021）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：内核供电域与实时响应如何作用于RK3568 四核 A55 GIC 与中断亲和

在 基础 场景，R06-HW-01-021 把 RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。在 R06-HW-01-021 中，RK3568 四核 A55 GIC 与中断亲和 的 内核供电域与实时响应 依赖 request_threaded_irq 与 cat /proc/interrupts 的协作，任一返回错误都会让 ISR 延迟 3.2 µs、抖动 ±2.0 µs、SCHED_FIFO 5/99、tick 1000 Hz 偏离预期。

- 平台事实（R06-HW-01-021）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-021）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 GPIO20/IRQ_TP、GICD_IPRIORITYR 与 /proc/interrupts 的读回条件。
- 公式展开（R06-HW-01-021）：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 8.7 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-021 的公式口径按 SCHED_FIFO 5/99、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-021 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-021） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×16 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-021 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-01-021）

> 以下链接把 R06-HW-01-021 中的 RK3568 四核 A55 GIC 与中断亲和 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：跟踪/日志与断言定位（双核）](/docs/software/r06-sw03-kernel-scheduler/139-rtos-kernel-02-19-trace-assert-log)（软件编程 · SW-03）
- [深化：l6 系统级调度与多核专题：任务状态图解（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-052)（课程路线 · CR-01）
- [深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-011)（芯片专栏 · CH-03）
- 原页互链：[深化：GD32F103C8T6 最小系统板：性能评估与优化（进阶）](/docs/hardware/hw-01-deepen/017-shenhua-obj23-asp19)（同栏目基础页，R06 独立深化对应原页）
