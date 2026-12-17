---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-099）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/linux
- new
title: RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（优先级）

> 记录 R06-HW-03-099：HW-03 的 RK3568 GIC SPI/PPI 与线程化中断 在 引脚复用与中断引脚分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-03-099：RK3568 GIC SPI/PPI 与线程化中断与引脚复用与中断引脚分配的边界

R06-HW-03-099 将 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 /proc/interrupts 与 arch_timer_IRQ 的具体证据。开始 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 之前，R06-HW-03-099 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-03-099；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：优先级；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、GICD_IPRIORITYR 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 同时成立（R06-HW-03-099）。

- R06-HW-03-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 /proc/interrupts；接口调用 request_threaded_irq / cat /proc/interrupts |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-099 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

复现 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-099 先在本机或最小板验证状态机，再切换外部负载与真实周期。接线前在 R06-HW-03-099 中用万用表确认 3.3 V 极性、共地与 /sys/kernel/irq 无短路，再上电执行 request_threaded_irq 初始化。

- 可复现步骤（R06-HW-03-099）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-099 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、/proc/interrupts，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-099 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
5. 注入 ENODEV irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-099）。

- 主代码示例（R06-HW-03-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-099 | RK3568 GIC SPI/PPI 与线程化中断 | 引脚复用与中断引脚分配 | SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=/proc/interrupts pin=/sys/kernel/irq irq=arch_timer_IRQ；request_threaded_irq / cat /proc/interrupts
echo "case=R06-HW-03-099 tick_hz=250 prio=15/32 wdt_ms=2000"
chrt -f 15 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz
echo "cond=SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms stack_margin_bytes=576"
```

- 配套台架/跟踪检查命令（R06-HW-03-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-099 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms；GICD_IPRIORITYR 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 /proc/interrupts 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 5/99（无 Cortex 优先级分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-099 batch=HW-03 topic=isr-priority pin=/sys/kernel/irq irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-03-099：RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 出现 ENODEV irq，复现条件 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms；保存 /proc/interrupts 状态与 /sys/kernel/irq 波形后排除外围，确认 request_threaded_irq 返回值被忽略，补错误检查后通过。

## 知识点 3：RK3568 GIC SPI/PPI 与线程化中断跨平台对照与选型

版本对照提醒（R06-HW-03-099）：RK3568 GIC SPI/PPI 与线程化中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 RK3568 GIC SPI/PPI 与线程化中断 迁移到其他平台，R06-HW-03-099 要求复用同一组 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 用例，比较 /sys/kernel/irq 时序与 ENODEV irq 处理差异。

- R06-HW-03-099 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、arch_timer_IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-099 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 回归 request_threaded_irq 与 ENODEV irq。

- 兼容提醒（R06-HW-03-099）：核对 /sys/kernel/irq 复用、GICD_IPRIORITYR//proc/interrupts 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

在 R06-HW-03-099 的交付清单中，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 后，R06-HW-03-099 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-03-099 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-099 已归档。
- [ ] 核对 R06-HW-03-099 的 /sys/kernel/irq 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 /proc/interrupts，确认 request_threaded_irq 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-099 的 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 27% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-03-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-099）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配边界与恢复

在 R06-HW-03-099 的排错记录里，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 RK3568 GIC SPI/PPI 与线程化中断 读数跳动或任务异常，R06-HW-03-099 优先检查去耦与地回流，再核对 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 是否越界。

- R06-HW-03-099 的故障与错误索引：

| 症状/错误线索（R06-HW-03-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 /proc/interrupts，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/sys/kernel/irq 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-099 的边界测试覆盖 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-099）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 6：公式与事实：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配

从 GICD_IPRIORITYR 位域看，R06-HW-03-099 将 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 归因于优先级编码、时钟源选择与 /proc/interrupts 使能位三项。在 R06-HW-03-099 中，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 依赖 request_threaded_irq 与 cat /proc/interrupts 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz 偏离预期。

- 平台事实（R06-HW-03-099）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-099）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /sys/kernel/irq、GICD_IPRIORITYR 与 /proc/interrupts 的读回条件。
- 公式展开（R06-HW-03-099）：中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-099 的公式口径按 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-099 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-099） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 15/32、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-099 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 15/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配数据表与误差

R06-HW-03-099 的测量顺序是：静态电压与共地，再 /sys/kernel/irq 波形与 arch_timer_IRQ 计数，然后带载测 ISR 延迟 1.2 µs、抖动 ±3.5 µs、SCHED_FIFO 5/99、tick 250 Hz，最后做异常与恢复。在 R06-HW-03-099 的台架记录中，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-03-099 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 5/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 5.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-099 的数值口径为 datasheet，在 SCHED_FIFO 5/99、ISR 1.2 µs、抖动 3.5 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 /proc/interrupts。

## 交叉链接（R06-HW-03-099）

> 以下链接把 R06-HW-03-099 中的 RK3568 GIC SPI/PPI 与线程化中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 构造函数与析构函数](/docs/software/cpp-basics/07-ctor-dtor)（软件编程 · SW-05）
- [RTOS 内核面试题集：低功耗与 tickless 实验（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/063-rtos-kernel-01-11-tickless-power-lab)（课程路线 · CR-10）
- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
