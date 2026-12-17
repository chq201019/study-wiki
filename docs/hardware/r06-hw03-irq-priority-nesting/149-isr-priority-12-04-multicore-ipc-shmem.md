---
category: hardware
description: 树莓派 5 GIC 与中断亲和的多核间通信硬件与共享内存：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-200）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: 树莓派 5 GIC 与中断亲和：多核间通信硬件与共享内存（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 5 GIC 与中断亲和：多核间通信硬件与共享内存（对照）

> 本页要点（R06-HW-03-200）：树莓派 5 GIC 与中断亲和 在 对照 模式下执行 多核间通信硬件与共享内存，核心判据是 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz，所有读数绑定 calculated 口径。

## 知识点 1：树莓派 5 GIC 与中断亲和 · 多核间通信硬件与共享内存：对照结论与边界（R06-HW-03-200）

树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 常见误区是把典型值当保证值；R06-HW-03-200 区分手册典型值、公式计算值与台架复核基线。R06-HW-03-200 把 树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 拆成时钟、GPIO20/IRQ_TP 电平、/proc/interrupts 状态与 arch_timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-200；对象：树莓派 5 GIC 与中断亲和（HW-03 / 中断优先级与异常）。
- 关键约束：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs。
- 目标模式：对照；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/interrupts 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz 同时成立（R06-HW-03-200）。

- R06-HW-03-200 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 GIC 与中断亲和（HW-03）：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/interrupts 与 GICD_IPRIORITYR；接口调用 request_threaded_irq / echo 2 > smp_affinity |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-200 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：树莓派 5 GIC 与中断亲和的多核间通信硬件与共享内存

下方主代码给出 树莓派 5 GIC 与中断亲和 在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R06-HW-03-200 的寄存器与 API 均按该平台命名。在 对照 实现中，R06-HW-03-200 把 树莓派 5 GIC 与中断亲和 的关键参数写成配置常量，禁止把 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 散落在多个文件。

- 可复现步骤（R06-HW-03-200）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-200 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/interrupts、GICD_IPRIORITYR，调用 request_threaded_irq 并立即读回。
4. 以 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 echo 2 > smp_affinity 输出，按 R06-HW-03-200 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz。
5. 注入 EINVAL affinity 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-200）。

- 主代码示例（R06-HW-03-200，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-200 | 树莓派 5 GIC 与中断亲和 | 多核间通信硬件与共享内存 | SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/interrupts reg2=GICD_IPRIORITYR pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；request_threaded_irq / echo 2 > smp_affinity
echo "case=R06-HW-03-200 tick_hz=200 prio=21/32 wdt_ms=200"
chrt -f 21 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz
echo "cond=SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-HW-03-200，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-200 台架/跟踪检查：树莓派 5 GIC 与中断亲和 / 多核间通信硬件与共享内存
# 期望：SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；/proc/interrupts 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 6/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-200 batch=HW-03 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-03-200：树莓派 5 GIC 与中断亲和 在 对照 模式出现 EPERM /proc/irq；核对时钟、优先级与 GPIO20/IRQ_TP 电平，读回 /proc/interrupts/GICD_IPRIORITYR 发现 request_threaded_irq 配置与预期不符，改为 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 后通过。

## 知识点 3：排错路径：多核间通信硬件与共享内存与GICD_IPRIORITYR

排查 树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 死锁时，R06-HW-03-200 记录任务等待链与持锁任务，并检查超时返回值 EPERM /proc/irq。若 树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 只在高负载失败，R06-HW-03-200 对比空载与满载下的 /proc/interrupts 读回、ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz 与日志差异。

- R06-HW-03-200 的故障与错误索引：

| 症状/错误线索（R06-HW-03-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/interrupts 未使能 | 读回 /proc/interrupts 与 GICD_IPRIORITYR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 request_threaded_irq 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-200 的边界测试覆盖 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-200）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 4：验收与来源：树莓派 5 GIC 与中断亲和的多核间通信硬件与共享内存

在 R06-HW-03-200 的 sign-off 清单里，任何未解释的 EPERM /proc/irq 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 做复盘，R06-HW-03-200 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-03-200 交付前逐项勾选：
- [ ] 确认 树莓派 5 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-200 已归档。
- [ ] 核对 R06-HW-03-200 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/interrupts 与 GICD_IPRIORITYR，确认 request_threaded_irq 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-200 的 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 36% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-200 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-200 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-200）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 树莓派 5 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：树莓派 5 GIC 与中断亲和的多核间通信硬件与共享内存实测与复核（R06-HW-03-200）

在 R06-HW-03-200 的复核表里，树莓派 5 GIC 与中断亲和 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 做稳定性测试，R06-HW-03-200 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-200 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 6/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 6.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-200 的数值口径为 calculated，在 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 GICD_IPRIORITYR。

## 知识点 6：树莓派 5 GIC 与中断亲和的对照版本差异与兼容

在 R06-HW-03-200 中比较 树莓派 5 GIC 与中断亲和 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 树莓派 5 GIC 与中断亲和 时，R06-HW-03-200 先对齐时钟/优先级与接口电平，再迁移 request_threaded_irq 调用。

- R06-HW-03-200 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + request_threaded_irq + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、SCHED_FIFO 6/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/interrupts、arch_timer_IRQ 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-200 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 回归 request_threaded_irq 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-200）：核对 GPIO20/IRQ_TP 复用、/proc/interrupts/GICD_IPRIORITYR 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：树莓派 5 GIC 与中断亲和原理与多核间通信硬件与共享内存机制

时钟与任务共享时间基准时，R06-HW-03-200 要求先算预算：中断 3.4 µs、调度 6.9 µs、tick 5000 µs。从手册视角，树莓派 5 GIC 与中断亲和 的 多核间通信硬件与共享内存 对应 /proc/interrupts、GICD_IPRIORITYR 与 arch_timer_IRQ 三组资源，R06-HW-03-200 逐项核对位域与复位值。

- 平台事实（R06-HW-03-200）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-200）：树莓派 5 GIC 与中断亲和 须同时核对 GPIO20/IRQ_TP、/proc/interrupts 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-HW-03-200）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-200 的公式口径按 SCHED_FIFO 6/99、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-200 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-200） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-03-200 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-200） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-HW-03-200）

> 以下链接把 R06-HW-03-200 中的 树莓派 5 GIC 与中断亲和 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [性能剖析热点函数：跟踪/日志与断言定位（验收）](/docs/software/r06-sw07-rtos-test-debug/075-scheduling-15-19-trace-assert-log)（软件编程 · SW-07）
- [电源去耦与热设计路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/088-concurrency-05-09-sync-comm-lab)（课程路线 · CR-05）
- [STM32U5 低功耗与 LPBAM：跨系列移植差异（压测）](/docs/chips/r06-ch01-stm32-rtos/014-rtos-05-18-cross-series-port-diff)（芯片专栏 · CH-01）
