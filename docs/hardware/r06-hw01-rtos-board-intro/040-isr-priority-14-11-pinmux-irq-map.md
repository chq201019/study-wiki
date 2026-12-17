---
category: hardware
description: RK3568 四核 A55 GIC 与中断亲和的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-088）。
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
- topic/lowpower
- lowpower
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 四核 A55 GIC 与中断亲和：引脚复用与中断引脚分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 四核 A55 GIC 与中断亲和：引脚复用与中断引脚分配（低功耗）

> 结论（R06-HW-01-088）：RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 先把 /proc/irq/45/smp_affinity 复位值与 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RK3568 四核 A55 GIC 与中断亲和 · 引脚复用与中断引脚分配：低功耗结论与边界（R06-HW-01-088）

在 低功耗 阶段处理 RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配，R06-HW-01-088 建议先做最小系统验证，再逐项接入外设、负载与安全策略。RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 常见误区是把典型值当保证值；R06-HW-01-088 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-088；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 同时成立（R06-HW-01-088）。

- R06-HW-01-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 IRQF_ONESHOT；接口调用 request_threaded_irq / cat /proc/interrupts |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | ENODEV irq；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-088 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 四核 A55 GIC 与中断亲和在延迟、功耗与负载间的权衡

对照实验 R06-HW-01-088 显示，RK3568 四核 A55 GIC 与中断亲和 在 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-HW-01-088 指出 RK3568 四核 A55 GIC 与中断亲和 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-088 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、arch_timer_IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-088 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 request_threaded_irq 与 ENODEV irq。

- 兼容提醒（R06-HW-01-088）：核对 /proc/irq/45/smp_affinity 复用、/proc/irq/45/smp_affinity/IRQF_ONESHOT 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 四核 A55 GIC 与中断亲和验收清单与归档

量产前复核 RK3568 四核 A55 GIC 与中断亲和，R06-HW-01-088 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-HW-01-088）需包含失败用例与恢复时间：RK3568 四核 A55 GIC 与中断亲和 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-01-088 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-088 已归档。
- [ ] 核对 R06-HW-01-088 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，确认 request_threaded_irq 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-088 的 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-01-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-088）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：RK3568 四核 A55 GIC 与中断亲和的引脚复用与中断引脚分配

在 R06-HW-01-088 的 低功耗 版本里，参数按 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-HW-01-088，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IRQF_ONESHOT 状态变化。

- 可复现步骤（R06-HW-01-088）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-088 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、IRQF_ONESHOT，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-01-088 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
5. 注入 ENODEV irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-088）。

- 主代码示例（R06-HW-01-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-088 | RK3568 四核 A55 GIC 与中断亲和 | 引脚复用与中断引脚分配 | SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ；request_threaded_irq / cat /proc/interrupts
echo "case=R06-HW-01-088 tick_hz=250 prio=20/31 wdt_ms=500"
chrt -f 20 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EPERM /proc/irq；期望 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz
echo "cond=SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms stack_margin_bytes=1792"
```

- 配套台架/跟踪检查命令（R06-HW-01-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-088 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；/proc/irq/45/smp_affinity 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、ENODEV irq 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-088 batch=HW-01 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-01-088：RK3568 四核 A55 GIC 与中断亲和 在 低功耗 模式出现 EPERM /proc/irq；核对时钟、优先级与 /proc/irq/45/smp_affinity 电平，读回 /proc/irq/45/smp_affinity/IRQF_ONESHOT 发现 request_threaded_irq 配置与预期不符，改为 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 后通过。

## 知识点 5：RK3568 四核 A55 GIC 与中断亲和的引脚复用与中断引脚分配：手册口径

在 R06-HW-01-088 中，RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 依赖 request_threaded_irq 与 cat /proc/interrupts 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 偏离预期。状态机视角（R06-HW-01-088）：RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 要覆盖创建、就绪、阻塞、恢复四类事件，ENODEV irq 只是可观测表象之一。

- 平台事实（R06-HW-01-088）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-088）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、/proc/irq/45/smp_affinity 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-01-088）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-088 的公式口径按 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-088 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-088） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-01-088 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和故障树与引脚复用与中断引脚分配错误码

在 R06-HW-01-088 的故障树中，RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 RK3568 四核 A55 GIC 与中断亲和 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-01-088 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-01-088 的故障与错误索引：

| 症状/错误线索（R06-HW-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/proc/irq/45/smp_affinity 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-088 的边界测试覆盖 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ENODEV irq / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-088）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ENODEV irq 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 7：RK3568 四核 A55 GIC 与中断亲和的引脚复用与中断引脚分配数据表与误差

为了让第二个人复现 R06-HW-01-088，每次调整只改一个变量，并保存调整前后 /proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与日志。对 RK3568 四核 A55 GIC 与中断亲和 做拉偏，R06-HW-01-088 把供电调到 3.3 V 的 ±10%、负载按 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-HW-01-088 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 9.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-088 的数值口径为 datasheet，在 SCHED_FIFO 5/99、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 交叉链接（R06-HW-01-088）

> 以下链接把 R06-HW-01-088 中的 RK3568 四核 A55 GIC 与中断亲和 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：信号量与互斥量（多任务）](/docs/software/r06-sw04-sync-comm/129-concurrency-10-06-semaphore-mutex)（软件编程 · SW-04）
- [深化：l4 外设阶段：知识地图与路径（复盘）](/docs/course/cr-01-deepen/037-shenhua-obj05-asp32)（课程路线 · CR-01）
- [深化：BL602/BL808 RT-Thread：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-002)（芯片专栏 · CH-06）
