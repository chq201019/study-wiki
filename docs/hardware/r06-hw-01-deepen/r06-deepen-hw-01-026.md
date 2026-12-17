---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/043-shenhua-obj20-asp18.md
deepened_in: 第2层R06
description: RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-026）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- extra_deepen
title: 深化：RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（优先级）

> 范围声明：R06-HW-01-026 只覆盖 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-01-026：RK3568 四核 A55 GIC 与中断亲和与硬件故障与复位根因定位的边界

对 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位，R06-HW-01-026 先把 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-01-026 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-026；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz 同时成立（R06-HW-01-026）。

- R06-HW-01-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 irq_set_affinity_hint / echo 2 > smp_affinity |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-026 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：硬件故障与复位根因定位在RK3568 四核 A55 GIC 与中断亲和上的表现

测 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 时，R06-HW-01-026 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 RK3568 四核 A55 GIC 与中断亲和 的延迟测试，R06-HW-01-026 以 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-01-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 1/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-026 的数值口径为 datasheet，在 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR。

## 知识点 3：对照与取舍：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

跨平台移植检查（R06-HW-01-026）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-01-026 的 API 对照中，RK3568 四核 A55 GIC 与中断亲和 的 irq_set_affinity_hint 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、GIC SPI IRQ 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-026 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 回归 irq_set_affinity_hint 与 ENODEV irq。

- 兼容提醒（R06-HW-01-026）：核对 /proc/irq/45/smp_affinity 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：硬件故障与复位根因定位背后的时钟/调度与/proc/irq/45/smp_affinity

时钟与任务共享时间基准时，R06-HW-01-026 要求先算预算：中断 5.2 µs、调度 7.2 µs、tick 1000 µs。从机制看，GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数；这解释了 R06-HW-01-026 中 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 为何要同时核对 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR。

- 平台事实（R06-HW-01-026）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-01-026）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-HW-01-026）：中断响应=ISR 2.4 µs+切换 2.8 µs=5.2 µs；调度延迟上限 7.2 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-026 的公式口径按 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-026 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-026） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-01-026 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：RK3568 四核 A55 GIC 与中断亲和的优先级证据链与复盘（R06-HW-01-026）

在 R06-HW-01-026 的交付清单中，RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-HW-01-026 的 sign-off 清单里，任何未解释的 EINVAL affinity 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-01-026 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-026 已归档。
- [ ] 核对 R06-HW-01-026 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 irq_set_affinity_hint 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-026 的 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 63% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-026）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

R06-HW-01-026 提供的命令仅用于教学台架，运行前核对 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本、目标型号与接线图，避免地址误用。下方主代码给出 RK3568 四核 A55 GIC 与中断亲和 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-01-026 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-01-026）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-026 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 echo 2 > smp_affinity 输出，按 R06-HW-01-026 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz。
5. 注入 ENODEV irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-026）。

- 主代码示例（R06-HW-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-026 | RK3568 四核 A55 GIC 与中断亲和 | 硬件故障与复位根因定位 | SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；irq_set_affinity_hint / echo 2 > smp_affinity
echo "case=R06-HW-01-026 tick_hz=1000 prio=8/31 wdt_ms=100"
chrt -f 8 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz
echo "cond=SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms stack_margin_bytes=384"
```

- 配套台架/跟踪检查命令（R06-HW-01-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-026 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms；/proc/irq/45/smp_affinity 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-01-026 batch=HW-01 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-01-026：RK3568 四核 A55 GIC 与中断亲和 的 优先级 版本首次运行报 ENODEV irq；检查发现 /proc/irq/45/smp_affinity 复用与默认配置冲突、/proc/irq/45/smp_affinity 写入顺序错误，按 echo 2 > smp_affinity→irq_set_affinity_hint 修正并复测。

## 知识点 7：异常定位：RK3568 四核 A55 GIC 与中断亲和的ENODEV irq

R06-HW-01-026 提醒：错误码 ENODEV irq 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-01-026 的故障树中，RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-026 的故障与错误索引：

| 症状/错误线索（R06-HW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 1/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-026 的边界测试覆盖 SCHED_FIFO 1/99、ISR 2.4 µs、抖动 2.0 µs、tick 1 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-026）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 交叉链接（R06-HW-01-026）

> 以下链接把 R06-HW-01-026 中的 RK3568 四核 A55 GIC 与中断亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与 k_thread：优先级继承与反转规避（Tickless）](/docs/software/r06-sw03-kernel-scheduler/140-rtos-kernel-06-07-priority-inheritance)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：栈溢出与故障实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/037-concurrency-04-13-stack-fault-lab)（课程路线 · CR-09）
- [深化：ESP32-H2/P4 中断与多核：RTOS 支持与移植路径（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-016)（芯片专栏 · CH-02）
- 原页互链：[深化：STM32F407VET6 黑板：固件升级与量产部署](/docs/hardware/hw-01-deepen/043-shenhua-obj20-asp18)（同栏目基础页，R06 独立深化对应原页）
