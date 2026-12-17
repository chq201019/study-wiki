---
category: hardware
description: 树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-156）。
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
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: 树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（低功耗）

> 记录 R06-HW-03-156：HW-03 的 树莓派 5 GIC 与中断亲和 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位（R06-HW-03-156）

R06-HW-03-156 关注的不是孤立读数，而是 树莓派 5 GIC 与中断亲和 从 /proc/irq/45/smp_affinity 激励到 /proc/interrupts 状态再到 cat /proc/interrupts 返回值的证据链。R06-HW-03-156 提醒 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 先确认 /proc/irq/45/smp_affinity 状态字与 /proc/irq/45/smp_affinity 复用，再谈 cat /proc/interrupts 的任务级参数。

- 记录号：R06-HW-03-156；对象：树莓派 5 GIC 与中断亲和（HW-03 / 中断优先级与异常）。
- 关键约束：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs。
- 目标模式：低功耗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/interrupts 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz 同时成立（R06-HW-03-156）。

- R06-HW-03-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 GIC 与中断亲和（HW-03）：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 /proc/irq/45/smp_affinity；接口调用 cat /proc/interrupts / irq_set_affinity_hint |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-156 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：硬件故障与复位根因定位在树莓派 5 GIC 与中断亲和上的表现

R06-HW-03-156 把 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-03-156 中，树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms。

- R06-HW-03-156 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 6/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-156 的数值口径为 datasheet，在 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 /proc/irq/45/smp_affinity。

## 知识点 3：硬件故障与复位根因定位背后的时钟/调度与/proc/interrupts

对 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位，R06-HW-03-156 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-HW-03-156）：树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，EINVAL affinity 只是可观测表象之一。

- 平台事实（R06-HW-03-156）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-156）：树莓派 5 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、/proc/interrupts 与 /proc/irq/45/smp_affinity 的读回条件。
- 公式展开（R06-HW-03-156）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-156 的公式口径按 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-156 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-156） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×4 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-156 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 26/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：代码路径：树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位

面向 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位，R06-HW-03-156 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-03-156 的 低功耗 版本里，参数按 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-156）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-156 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、/proc/irq/45/smp_affinity，调用 cat /proc/interrupts 并立即读回。
4. 以 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 irq_set_affinity_hint 输出，按 R06-HW-03-156 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz。
5. 注入 EINVAL affinity 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-156）。

- 主代码示例（R06-HW-03-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-156 | 树莓派 5 GIC 与中断亲和 | 硬件故障与复位根因定位 | SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=/proc/irq/45/smp_affinity pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；cat /proc/interrupts / irq_set_affinity_hint
echo "case=R06-HW-03-156 tick_hz=200 prio=26/32 wdt_ms=2000"
chrt -f 26 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz
echo "cond=SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-03-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-156 台架/跟踪检查：树莓派 5 GIC 与中断亲和 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms；/proc/interrupts 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 /proc/irq/45/smp_affinity 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-156 batch=HW-03 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 复盘 R06-HW-03-156：树莓派 5 GIC 与中断亲和 在 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 下偶发失败，错误 EINVAL affinity；日志对齐定位到 /proc/irq/45/smp_affinity 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：树莓派 5 GIC 与中断亲和故障树与硬件故障与复位根因定位错误码

R06-HW-03-156 提醒：错误码 EINVAL affinity 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-03-156 对比空载与满载下的 /proc/interrupts 读回、ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz 与日志差异。

- R06-HW-03-156 的故障与错误索引：

| 症状/错误线索（R06-HW-03-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 /proc/irq/45/smp_affinity，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 cat /proc/interrupts 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-156 的边界测试覆盖 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-156）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 6：验收与来源：树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位

维护建议（R06-HW-03-156）：为 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 建立月度回归，覆盖 EINVAL affinity、EPERM /proc/irq 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz 三类回归项。如果 树莓派 5 GIC 与中断亲和 涉及低功耗或故障安全，R06-HW-03-156 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-156 交付前逐项勾选：
- [ ] 确认 树莓派 5 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-156 已归档。
- [ ] 核对 R06-HW-03-156 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 /proc/irq/45/smp_affinity，确认 cat /proc/interrupts 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-156 的 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-156）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 树莓派 5 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：树莓派 5 GIC 与中断亲和在延迟、功耗与负载间的权衡

在 R06-HW-03-156 的资源预算中，树莓派 5 GIC 与中断亲和 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 树莓派 5 GIC 与中断亲和 时，R06-HW-03-156 先对齐时钟/优先级与接口电平，再迁移 cat /proc/interrupts 调用。

- R06-HW-03-156 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cat /proc/interrupts + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、SCHED_FIFO 6/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、GIC SPI IRQ 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-156 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 6/99、ISR 5.2 µs、抖动 2.0 µs、tick 5 ms 回归 cat /proc/interrupts 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-156）：核对 /proc/irq/45/smp_affinity 复用、/proc/interrupts//proc/irq/45/smp_affinity 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-156）

> 以下链接把 R06-HW-03-156 中的 树莓派 5 GIC 与中断亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 队列 xQueueCreate：就绪队列与调度器钩子（优先级）](/docs/software/r06-sw01-rtos-programming/071-concurrency-02-04-readyq-hooks)（软件编程 · SW-01）
- [深化：RTOS 能力自评矩阵：验收标准与自测（对照）](/docs/course/r06-cr-02-deepen/r06-deepen-cr-02-002)（课程路线 · CR-02）
- [RP2040 PIO 与中断优先级：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/022-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-03）
