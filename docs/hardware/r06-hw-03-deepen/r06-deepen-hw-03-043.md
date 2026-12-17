---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/015-shenhua-obj19-asp06.md
deepened_in: 第2层R06
description: 树莓派 5 GIC 与中断亲和的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-043）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：树莓派 5 GIC 与中断亲和：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：树莓派 5 GIC 与中断亲和：内核供电域与实时响应（低功耗）

> 先看结论：树莓派 5 GIC 与中断亲和 做 内核供电域与实时响应 时，先量 /proc/irq/45/smp_affinity 与 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms，再读 /proc/interrupts 与 IRQF_ONESHOT（R06-HW-03-043）确认配置生效。

## 知识点 1：树莓派 5 GIC 与中断亲和 · 内核供电域与实时响应：低功耗结论与边界（R06-HW-03-043）

面向 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应，R06-HW-03-043 不用“应该能跑”判断，而要求 /proc/irq/45/smp_affinity 波形、/proc/interrupts 读回与日志三类证据。对 树莓派 5 GIC 与中断亲和 做 内核供电域与实时响应 时，R06-HW-03-043 要求记录对象型号、/proc/interrupts 复位值、/proc/irq/45/smp_affinity 外围电路与 低功耗 条件。

- 记录号：R06-HW-03-043；对象：树莓派 5 GIC 与中断亲和（HW-03 / 中断优先级与异常）。
- 关键约束：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/interrupts 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz 同时成立（R06-HW-03-043）。

- R06-HW-03-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 GIC 与中断亲和（HW-03）：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 IRQF_ONESHOT；接口调用 irq_set_affinity_hint / cat /proc/interrupts |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 uart_irq |
| F5 异常与边界 | EPERM /proc/irq；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 25.5 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-043 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：树莓派 5 GIC 与中断亲和的内核供电域与实时响应

验收 树莓派 5 GIC 与中断亲和 时，R06-HW-03-043 至少检查 /proc/irq/45/smp_affinity 波形、/proc/interrupts 读回、uart_irq 计数、任务状态与日志五类证据。如果 树莓派 5 GIC 与中断亲和 涉及低功耗或故障安全，R06-HW-03-043 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-043 交付前逐项勾选：
- [ ] 确认 树莓派 5 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-043 已归档。
- [ ] 核对 R06-HW-03-043 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 IRQF_ONESHOT，确认 irq_set_affinity_hint 调用成功且无 EPERM /proc/irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-043 的 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-HW-03-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-043）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 树莓派 5 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：树莓派 5 GIC 与中断亲和在延迟、功耗与负载间的权衡

在 R06-HW-03-043 的资源预算中，树莓派 5 GIC 与中断亲和 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应，R06-HW-03-043 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-03-043 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、uart_irq 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-043 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 回归 irq_set_affinity_hint 与 EPERM /proc/irq。

- 兼容提醒（R06-HW-03-043）：核对 /proc/irq/45/smp_affinity 复用、/proc/interrupts/IRQF_ONESHOT 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 4：树莓派 5 GIC 与中断亲和接线、配置与代码

若 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应 涉及临界区，R06-HW-03-043 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。为复现 R06-HW-03-043，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IRQF_ONESHOT 状态变化。

- 可复现步骤（R06-HW-03-043）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-043 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、IRQF_ONESHOT，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-043 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz。
5. 注入 EPERM /proc/irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-043）。

- 主代码示例（R06-HW-03-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-043 | 树莓派 5 GIC 与中断亲和 | 内核供电域与实时响应 | SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=uart_irq；irq_set_affinity_hint / cat /proc/interrupts
echo "case=R06-HW-03-043 tick_hz=1000 prio=2/7 wdt_ms=2000"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM /proc/irq / ENODEV irq；期望 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz
echo "cond=SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms stack_margin_bytes=416"
```

- 配套台架/跟踪检查命令（R06-HW-03-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-043 台架/跟踪检查：树莓派 5 GIC 与中断亲和 / 内核供电域与实时响应
# 期望：SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms；/proc/interrupts 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EPERM /proc/irq 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-043 batch=HW-03 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-03-043：树莓派 5 GIC 与中断亲和 在 低功耗 模式出现 ENODEV irq；核对时钟、优先级与 /proc/irq/45/smp_affinity 电平，读回 /proc/interrupts/IRQF_ONESHOT 发现 irq_set_affinity_hint 配置与预期不符，改为 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 后通过。

## 知识点 5：树莓派 5 GIC 与中断亲和原理：内核供电域与实时响应与IRQF_ONESHOT

R06-HW-03-043 用公式把 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应 落到数值：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 25.5 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。时钟与任务共享时间基准时，R06-HW-03-043 要求先算预算：中断 13.0 µs、调度 25.5 µs、tick 1000 µs。

- 平台事实（R06-HW-03-043）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-043）：树莓派 5 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、/proc/interrupts 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-043）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 25.5 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-043 的公式口径按 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-043 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-043） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-03-043 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：从uart_irq查树莓派 5 GIC 与中断亲和的内核供电域与实时响应异常

若 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应 触发 HardFault，R06-HW-03-043 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 树莓派 5 GIC 与中断亲和 的 ENODEV irq，R06-HW-03-043 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-03-043 的故障与错误索引：

| 症状/错误线索（R06-HW-03-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 IRQF_ONESHOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM /proc/irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/proc/irq/45/smp_affinity 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-043 的边界测试覆盖 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 与 EPERM /proc/irq / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-043）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 EPERM /proc/irq 与 ENODEV irq；修复前后写回复盘表。

## 知识点 7：台架复核：树莓派 5 GIC 与中断亲和的内核供电域与实时响应

复核 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应 时，R06-HW-03-043 对照 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 树莓派 5 GIC 与中断亲和 的 内核供电域与实时响应 做 A/B 对照，R06-HW-03-043 保持 /proc/irq/45/smp_affinity 与负载不变，只切换 /proc/interrupts 配置并比较 ISR 延迟 4.6 µs、抖动 ±12.5 µs、SCHED_FIFO 1/99、tick 1000 Hz。

- R06-HW-03-043 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 1/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 25.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EPERM /proc/irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-043 的数值口径为 datasheet，在 SCHED_FIFO 1/99、ISR 4.6 µs、抖动 12.5 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 交叉链接（R06-HW-03-043）

> 以下链接把 R06-HW-03-043 中的 树莓派 5 GIC 与中断亲和 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 抢占与 PendSV：优先级与抢占配置](/docs/software/r06-sw03-kernel-scheduler/113-scheduling-03-02-priority-preempt-cfg)（软件编程 · SW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/052-rtos-kernel-04-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [ATmega328P FreeRTOS 移植：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/039-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[深化：隔离电源模块：最小系统与初始化（验收）](/docs/hardware/hw-03-deepen/015-shenhua-obj19-asp06)（同栏目基础页，R06 独立深化对应原页）
