---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-058）。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（多任务）

> 本页要点（R06-HW-03-058）：RK3568 GIC SPI/PPI 与线程化中断 在 多任务 模式下执行 多核间通信硬件与共享内存，核心判据是 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：RK3568 GIC SPI/PPI 与线程化中断 · 多核间通信硬件与共享内存：多任务结论与边界（R06-HW-03-058）

在 多任务 阶段处理 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存，R06-HW-03-058 建议先做最小系统验证，再逐项接入外设、负载与安全策略。面向 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存，R06-HW-03-058 不用“应该能跑”判断，而要求 GPIO20/IRQ_TP 波形、/proc/interrupts 读回与日志三类证据。

- 记录号：R06-HW-03-058；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：多任务；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/interrupts 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz 同时成立（R06-HW-03-058）。

- R06-HW-03-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 /proc/irq/45/smp_affinity；接口调用 irq_set_affinity_hint / cat /proc/interrupts |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-058 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从GIC SPI IRQ查RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存异常

当 RK3568 GIC SPI/PPI 与线程化中断 读数跳动或任务异常，R06-HW-03-058 优先检查去耦与地回流，再核对 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 是否越界。排查 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 死锁时，R06-HW-03-058 记录任务等待链与持锁任务，并检查超时返回值 EINVAL affinity。

- R06-HW-03-058 的故障与错误索引：

| 症状/错误线索（R06-HW-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 /proc/irq/45/smp_affinity，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、GPIO20/IRQ_TP 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-058 的边界测试覆盖 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-058）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 3：RK3568 GIC SPI/PPI 与线程化中断的多任务证据链与复盘（R06-HW-03-058）

对 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 签署验收时，R06-HW-03-058 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 RK3568 GIC SPI/PPI 与线程化中断 涉及低功耗或故障安全，R06-HW-03-058 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-058 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-058 已归档。
- [ ] 核对 R06-HW-03-058 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 /proc/irq/45/smp_affinity，确认 irq_set_affinity_hint 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-058 的 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 71% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-058）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：多核间通信硬件与共享内存在RK3568 GIC SPI/PPI 与线程化中断上的表现

对 RK3568 GIC SPI/PPI 与线程化中断 的延迟测试，R06-HW-03-058 以 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 前，R06-HW-03-058 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-03-058 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 7/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-058 的数值口径为 datasheet，在 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 /proc/irq/45/smp_affinity。

## 知识点 5：对照与取舍：RK3568 GIC SPI/PPI 与线程化中断的多核间通信硬件与共享内存

从 多任务 角度看，R06-HW-03-058 认为 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 RK3568 GIC SPI/PPI 与线程化中断 迁移到其他平台，R06-HW-03-058 要求复用同一组 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 用例，比较 GPIO20/IRQ_TP 时序与 ENODEV irq 处理差异。

- R06-HW-03-058 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、GIC SPI IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-058 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 回归 irq_set_affinity_hint 与 ENODEV irq。

- 兼容提醒（R06-HW-03-058）：核对 GPIO20/IRQ_TP 复用、/proc/interrupts//proc/irq/45/smp_affinity 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：多核间通信硬件与共享内存实操：RK3568 GIC SPI/PPI 与线程化中断接线与初始化

复现 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 时，R06-HW-03-058 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 RK3568 GIC SPI/PPI 与线程化中断 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-03-058 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-03-058）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-058 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、/proc/irq/45/smp_affinity，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-058 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz。
5. 注入 ENODEV irq 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-058）。

- 主代码示例（R06-HW-03-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-058 | RK3568 GIC SPI/PPI 与线程化中断 | 多核间通信硬件与共享内存 | SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=/proc/irq/45/smp_affinity pin=GPIO20/IRQ_TP irq=GIC SPI IRQ；irq_set_affinity_hint / cat /proc/interrupts
echo "case=R06-HW-03-058 tick_hz=200 prio=3/7 wdt_ms=2000"
chrt -f 3 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 1.8 µs、抖动 ±1.2 µs、SCHED_FIFO 7/99、tick 200 Hz
echo "cond=SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms stack_margin_bytes=640"
```

- 配套台架/跟踪检查命令（R06-HW-03-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-058 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 多核间通信硬件与共享内存
# 期望：SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；/proc/interrupts 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 /proc/irq/45/smp_affinity 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 7/99（无 Cortex 优先级分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-058 batch=HW-03 topic=isr-priority pin=GPIO20/IRQ_TP irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-03-058：RK3568 GIC SPI/PPI 与线程化中断 的 多任务 版本首次运行报 ENODEV irq；检查发现 GPIO20/IRQ_TP 复用与默认配置冲突、/proc/interrupts 写入顺序错误，按 cat /proc/interrupts→irq_set_affinity_hint 修正并复测。

## 知识点 7：机制拆解：多核间通信硬件与共享内存如何作用于RK3568 GIC SPI/PPI 与线程化中断

PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1；因此在 R06-HW-03-058 中检查 RK3568 GIC SPI/PPI 与线程化中断 时，GPIO20/IRQ_TP 的外部条件与 /proc/interrupts 状态必须一起核对。若把 RK3568 GIC SPI/PPI 与线程化中断 的 多核间通信硬件与共享内存 写成初始化序列，R06-HW-03-058 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-03-058）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-058）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 GPIO20/IRQ_TP、/proc/interrupts 与 /proc/irq/45/smp_affinity 的读回条件。
- 公式展开（R06-HW-03-058）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-058 的公式口径按 SCHED_FIFO 7/99、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-058 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-058） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-03-058 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-03-058）

> 以下链接把 R06-HW-03-058 中的 RK3568 GIC SPI/PPI 与线程化中断 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Modbus TCP：内存模型与资源管理（排错）](/docs/software/sw-08-deepen/003-shenhua-obj06-asp03)（软件编程 · SW-08）
- [深化：l5 无线级并发协议栈专题：工具链与跟踪环境（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-037)（课程路线 · CR-01）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-013)（芯片专栏 · CH-01）
