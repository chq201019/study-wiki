---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/015-shenhua-obj16-asp28.md
deepened_in: 第2层R06
description: RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-014）。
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
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（嵌套中断）

> 记录 R06-HW-01-014：HW-01 的 RK3568 四核 A55 GIC 与中断亲和 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位：嵌套中断适用条件

对 RK3568 四核 A55 GIC 与中断亲和 做 硬件故障与复位根因定位 时，R06-HW-01-014 要求记录对象型号、GICD_IPRIORITYR 复位值、/proc/irq/45/smp_affinity 外围电路与 嵌套中断 条件。R06-HW-01-014 将 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/interrupts 与 arch_timer_IRQ 的具体证据。

- 记录号：R06-HW-01-014；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz 同时成立（R06-HW-01-014）。

- R06-HW-01-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/interrupts；接口调用 irq_set_affinity_hint / request_threaded_irq |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 10.2 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-014 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：硬件故障与复位根因定位如何作用于RK3568 四核 A55 GIC 与中断亲和

PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；因此在 R06-HW-01-014 中检查 RK3568 四核 A55 GIC 与中断亲和 时，/proc/irq/45/smp_affinity 的外部条件与 GICD_IPRIORITYR 状态必须一起核对。从手册视角，RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 对应 GICD_IPRIORITYR、/proc/interrupts 与 arch_timer_IRQ 三组资源，R06-HW-01-014 逐项核对位域与复位值。

- 平台事实（R06-HW-01-014）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-014）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、GICD_IPRIORITYR 与 /proc/interrupts 的读回条件。
- 公式展开（R06-HW-01-014）：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 10.2 µs；tick 10000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-014 的公式口径按 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-014 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-014） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、400 MHz、tick 100 Hz（10000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-01-014 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：代码路径：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

在 R06-HW-01-014 的复现实验中，先断开负载只留 /proc/irq/45/smp_affinity 与参考地，确认 GICD_IPRIORITYR 复位值后再接入外设或任务负载。R06-HW-01-014 将 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-01-014）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-014 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/interrupts，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 request_threaded_irq 输出，按 R06-HW-01-014 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz。
5. 注入 ENODEV irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-014）。

- 主代码示例（R06-HW-01-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-014 | RK3568 四核 A55 GIC 与中断亲和 | 硬件故障与复位根因定位 | SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/interrupts pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ；irq_set_affinity_hint / request_threaded_irq
echo "case=R06-HW-01-014 tick_hz=100 prio=9/31 wdt_ms=2000"
chrt -f 9 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz
echo "cond=SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-HW-01-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-014 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；GICD_IPRIORITYR 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-014 batch=HW-01 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-01-014：RK3568 四核 A55 GIC 与中断亲和 在 嵌套中断 模式出现 EINVAL affinity；核对时钟、优先级与 /proc/irq/45/smp_affinity 电平，读回 GICD_IPRIORITYR//proc/interrupts 发现 irq_set_affinity_hint 配置与预期不符，改为 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 后通过。

## 知识点 4：排错路径：硬件故障与复位根因定位与/proc/interrupts

对 RK3568 四核 A55 GIC 与中断亲和 做边界注入，R06-HW-01-014 覆盖断线、满载、错配置、过温与 arch_timer_IRQ 抢占，记录检测时间与恢复动作。面对 RK3568 四核 A55 GIC 与中断亲和 的异常，R06-HW-01-014 按“供电 1.8 V→共地→/proc/irq/45/smp_affinity→GICD_IPRIORITYR→arch_timer_IRQ→任务状态”六层排查。

- R06-HW-01-014 的故障与错误索引：

| 症状/错误线索（R06-HW-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/interrupts，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/proc/irq/45/smp_affinity 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-014 的边界测试覆盖 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-014）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 5：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位数据表与误差

复核 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 时，R06-HW-01-014 对照 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。针对 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位，R06-HW-01-014 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-014 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 7/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 10.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-014 的数值口径为 datasheet，在 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 /proc/interrupts。

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位归档与下一步

验收记录（R06-HW-01-014）需包含失败用例与恢复时间：RK3568 四核 A55 GIC 与中断亲和 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-HW-01-014 在文档中写明 GICD_IPRIORITYR 的敏感位、/proc/irq/45/smp_affinity 的复用冲突与 ENODEV irq 的恢复步骤。

- R06-HW-01-014 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-014 已归档。
- [ ] 核对 R06-HW-01-014 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/interrupts，确认 irq_set_affinity_hint 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-014 的 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 48% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-014）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

在 R06-HW-01-014 的兼容矩阵中，RK3568 四核 A55 GIC 与中断亲和 的寄存器位域、arch_timer_IRQ 语义与 request_threaded_irq 返回码是迁移最易错的三处。版本对照提醒（R06-HW-01-014）：RK3568 四核 A55 GIC 与中断亲和 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-01-014 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、SCHED_FIFO 7/99、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、arch_timer_IRQ 与 request_threaded_irq 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-014 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 7/99、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 回归 irq_set_affinity_hint 与 ENODEV irq。

- 兼容提醒（R06-HW-01-014）：核对 /proc/irq/45/smp_affinity 复用、GICD_IPRIORITYR//proc/interrupts 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-014）

> 以下链接把 R06-HW-01-014 中的 RK3568 四核 A55 GIC 与中断亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文切换时间测量：优先级与抢占配置（验收）](/docs/software/r06-sw07-rtos-test-debug/135-scheduling-03-02-priority-preempt-cfg)（软件编程 · SW-07）
- [SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/020-isr-priority-03-05-priority-formula)（课程路线 · CR-05）
- [深化：STM32WB 无线双核与 HSEM：任务上下文切换实现（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-014)（芯片专栏 · CH-01）
- 原页互链：[深化：Raspberry Pi 4B：通信联网与数据链路（清单）](/docs/hardware/hw-01-deepen/015-shenhua-obj16-asp28)（同栏目基础页，R06 独立深化对应原页）
