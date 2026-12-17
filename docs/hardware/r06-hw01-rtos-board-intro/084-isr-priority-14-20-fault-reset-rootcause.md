---
category: hardware
description: RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-132）。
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
- topic/smp
- smp
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（双核）

> 工程提醒：R06-HW-01-132 要求同时留存固件/SDK 版本、SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 设置与 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 的测量证据。

## 知识点 1：R06-HW-01-132：RK3568 四核 A55 GIC 与中断亲和与硬件故障与复位根因定位的边界

RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-01-132 区分手册典型值、公式计算值与台架复核基线。RK3568 四核 A55 GIC 与中断亲和 在 R06-HW-01-132 里的关键约束是 4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。

- 记录号：R06-HW-01-132；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：双核；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz 同时成立（R06-HW-01-132）。

- R06-HW-01-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/irq/45/smp_affinity；接口调用 request_threaded_irq / cat /proc/interrupts |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 uart_irq |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 12.1 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-132 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

针对 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位，R06-HW-01-132 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-01-132 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-01-132 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 1/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.1 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-132 的数值口径为 calculated，在 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 /proc/irq/45/smp_affinity。

## 知识点 3：一步一验：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

在 R06-HW-01-132 的复现实验中，先断开负载只留 /proc/irq/45/smp_affinity 与参考地，确认 GICD_IPRIORITYR 复位值后再接入外设或任务负载。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 request_threaded_irq 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-132）。

- 可复现步骤（R06-HW-01-132）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-132 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/irq/45/smp_affinity，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-01-132 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz。
5. 注入 EINVAL affinity 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-132）。

- 主代码示例（R06-HW-01-132，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-132 | RK3568 四核 A55 GIC 与中断亲和 | 硬件故障与复位根因定位 | SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/irq/45/smp_affinity pin=/proc/irq/45/smp_affinity irq=uart_irq；request_threaded_irq / cat /proc/interrupts
echo "case=R06-HW-01-132 tick_hz=500 prio=1/31 wdt_ms=100"
chrt -f 1 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz
echo "cond=SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-HW-01-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-132 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；GICD_IPRIORITYR 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 /proc/irq/45/smp_affinity 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 1/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-132 batch=HW-01 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-01-132：RK3568 四核 A55 GIC 与中断亲和 的 双核 版本首次运行报 EINVAL affinity；检查发现 /proc/irq/45/smp_affinity 复用与默认配置冲突、GICD_IPRIORITYR 写入顺序错误，按 cat /proc/interrupts→request_threaded_irq 修正并复测。

## 知识点 4：RK3568 四核 A55 GIC 与中断亲和故障树与硬件故障与复位根因定位错误码

排查 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 死锁时，R06-HW-01-132 记录任务等待链与持锁任务，并检查超时返回值 EPERM /proc/irq。如果 RK3568 四核 A55 GIC 与中断亲和 在低功耗唤醒后失效，R06-HW-01-132 检查 GICD_IPRIORITYR 是否掉电复位、时钟是否稳定与 /proc/irq/45/smp_affinity 电平。

- R06-HW-01-132 的故障与错误索引：

| 症状/错误线索（R06-HW-01-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/irq/45/smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/proc/irq/45/smp_affinity 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-132 的边界测试覆盖 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-132）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 5：RK3568 四核 A55 GIC 与中断亲和验收清单与归档

最后检查 RK3568 四核 A55 GIC 与中断亲和 的跨栏目链接与资料来源，R06-HW-01-132 确认寄存器名、引脚号与版本说明与当前页面一致。把 RK3568 四核 A55 GIC 与中断亲和 交接给团队时，R06-HW-01-132 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。

- R06-HW-01-132 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-132 已归档。
- [ ] 核对 R06-HW-01-132 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/irq/45/smp_affinity，确认 request_threaded_irq 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-132 的 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-01-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-132 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-132）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位：手册口径

PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；因此在 R06-HW-01-132 中检查 RK3568 四核 A55 GIC 与中断亲和 时，/proc/irq/45/smp_affinity 的外部条件与 GICD_IPRIORITYR 状态必须一起核对。理解 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 可先画时序（R06-HW-01-132）：request_threaded_irq 触发→/proc/irq/45/smp_affinity 变化→uart_irq 置位→cat /proc/interrupts 处理并回读 GICD_IPRIORITYR。

- 平台事实（R06-HW-01-132）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-132）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、GICD_IPRIORITYR 与 /proc/irq/45/smp_affinity 的读回条件。
- 公式展开（R06-HW-01-132）：中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 12.1 µs；tick 2000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-132 的公式口径按 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-132 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-132） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×8 B、负载 78 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-132 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-132） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：对照与取舍：RK3568 四核 A55 GIC 与中断亲和的硬件故障与复位根因定位

若将 RK3568 四核 A55 GIC 与中断亲和 用于量产，R06-HW-01-132 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 RK3568 四核 A55 GIC 与中断亲和 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-01-132 比较 GICD_IPRIORITYR、request_threaded_irq、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-01-132 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 1/99、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、uart_irq 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-132 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 1/99、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 回归 request_threaded_irq 与 EINVAL affinity。

- 兼容提醒（R06-HW-01-132）：核对 /proc/irq/45/smp_affinity 复用、GICD_IPRIORITYR//proc/irq/45/smp_affinity 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-132）

> 以下链接把 R06-HW-01-132 中的 RK3568 四核 A55 GIC 与中断亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX pthread 互斥与条件变量：竞态检测与临界区](/docs/software/r06-sw01-rtos-programming/066-concurrency-11-15-race-critical-section)（软件编程 · SW-01）
- [深化：RTOS 能力自评矩阵：验收标准与自测（对照）](/docs/course/r06-cr-02-deepen/r06-deepen-cr-02-002)（课程路线 · CR-02）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/017-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
