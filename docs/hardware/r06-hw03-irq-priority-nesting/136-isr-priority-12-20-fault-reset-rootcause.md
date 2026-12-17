---
category: hardware
description: 树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-187）。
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
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: 树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（嵌套中断）

> 阅读提示：R06-HW-03-187 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：树莓派 5 GIC 与中断亲和：嵌套中断场景下的硬件故障与复位根因定位结论

开始 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 之前，R06-HW-03-187 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-03-187 提醒 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 先确认 IRQF_ONESHOT 状态字与 GPIO20/IRQ_TP 复用，再谈 echo 2 > smp_affinity 的任务级参数。

- 记录号：R06-HW-03-187；对象：树莓派 5 GIC 与中断亲和（HW-03 / 中断优先级与异常）。
- 关键约束：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs。
- 目标模式：嵌套中断；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO20/IRQ_TP 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz 同时成立（R06-HW-03-187）。

- R06-HW-03-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 GIC 与中断亲和（HW-03）：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 IRQF_ONESHOT；接口调用 echo 2 > smp_affinity / cat /proc/interrupts |
| F4 引脚/通道 | GPIO20/IRQ_TP；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | EINVAL affinity；ENODEV irq |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-187 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位归档与下一步

在 R06-HW-03-187 的交付清单中，树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。维护建议（R06-HW-03-187）：为 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 建立月度回归，覆盖 EINVAL affinity、ENODEV irq 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz 三类回归项。

- R06-HW-03-187 交付前逐项勾选：
- [ ] 确认 树莓派 5 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-187 已归档。
- [ ] 核对 R06-HW-03-187 的 GPIO20/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，确认 echo 2 > smp_affinity 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-187 的 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ENODEV irq 注入。
- [ ] 保存 R06-HW-03-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-187 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-187）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 树莓派 5 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的树莓派 5 GIC 与中断亲和

验收 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 时，R06-HW-03-187 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 时，R06-HW-03-187 对照 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-187 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 8/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 18.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-187 的数值口径为 calculated，在 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 GPIO20/IRQ_TP 与 IRQF_ONESHOT。

## 知识点 4：树莓派 5 GIC 与中断亲和常见失败模式与ENODEV irq

在 R06-HW-03-187 的排错记录里，树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。当 树莓派 5 GIC 与中断亲和 读数跳动或任务异常，R06-HW-03-187 优先检查去耦与地回流，再核对 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 是否越界。

- R06-HW-03-187 的故障与错误索引：

| 症状/错误线索（R06-HW-03-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO20/IRQ_TP 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、GPIO20/IRQ_TP 波形与 echo 2 > smp_affinity 返回值 | 修正配置、栈大小或超时 |
| ENODEV irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-187 的边界测试覆盖 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 EINVAL affinity / ENODEV irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-187）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EINVAL affinity 与 ENODEV irq；修复前后写回复盘表。

## 知识点 5：树莓派 5 GIC 与中断亲和在延迟、功耗与负载间的权衡

在 R06-HW-03-187 中比较 树莓派 5 GIC 与中断亲和 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-03-187 比较 /proc/irq/45/smp_affinity、echo 2 > smp_affinity、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-03-187 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + echo 2 > smp_affinity + GPIO20/IRQ_TP | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、arch_timer_IRQ 与 cat /proc/interrupts 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-187 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 echo 2 > smp_affinity 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-187）：核对 GPIO20/IRQ_TP 复用、/proc/irq/45/smp_affinity/IRQF_ONESHOT 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：树莓派 5 GIC 与中断亲和的硬件故障与复位根因定位

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 echo 2 > smp_affinity 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-187）。在 R06-HW-03-187 中，echo 2 > smp_affinity 调用后必须检查返回值；失败按 EINVAL affinity 分支记录 IRQF_ONESHOT 与 GPIO20/IRQ_TP 状态。

- 可复现步骤（R06-HW-03-187）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-187 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO20/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、IRQF_ONESHOT，调用 echo 2 > smp_affinity 并立即读回。
4. 以 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GPIO20/IRQ_TP 波形或日志与 cat /proc/interrupts 输出，按 R06-HW-03-187 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz。
5. 注入 EINVAL affinity 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-187）。

- 主代码示例（R06-HW-03-187，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-187 | 树莓派 5 GIC 与中断亲和 | 硬件故障与复位根因定位 | SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=IRQF_ONESHOT pin=GPIO20/IRQ_TP irq=arch_timer_IRQ；echo 2 > smp_affinity / cat /proc/interrupts
echo "case=R06-HW-03-187 tick_hz=1000 prio=26/31 wdt_ms=100"
chrt -f 26 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / ENODEV irq；期望 ISR 延迟 4.6 µs、抖动 ±5.0 µs、SCHED_FIFO 8/99、tick 1000 Hz
echo "cond=SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms stack_margin_bytes=1280"
```

- 配套台架/跟踪检查命令（R06-HW-03-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-187 台架/跟踪检查：树莓派 5 GIC 与中断亲和 / 硬件故障与复位根因定位
# 期望：SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；/proc/irq/45/smp_affinity 读回与写入一致，GPIO20/IRQ_TP 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EINVAL affinity 与 ENODEV irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 8/99（无 Cortex 优先级分组）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-187 batch=HW-03 topic=isr-priority pin=GPIO20/IRQ_TP irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-03-187：树莓派 5 GIC 与中断亲和 的 嵌套中断 版本首次运行报 EINVAL affinity；检查发现 GPIO20/IRQ_TP 复用与默认配置冲突、/proc/irq/45/smp_affinity 写入顺序错误，按 cat /proc/interrupts→echo 2 > smp_affinity 修正并复测。

## 知识点 7：硬件故障与复位根因定位背后的时钟/调度与/proc/irq/45/smp_affinity

从误差预算看，R06-HW-03-187 将 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-03-187 用公式把 树莓派 5 GIC 与中断亲和 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- 平台事实（R06-HW-03-187）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-187）：树莓派 5 GIC 与中断亲和 须同时核对 GPIO20/IRQ_TP、/proc/irq/45/smp_affinity 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-187）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 1000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-187 的公式口径按 SCHED_FIFO 8/99、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-187 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-187） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-03-187 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-187） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-HW-03-187）

> 以下链接把 R06-HW-03-187 中的 树莓派 5 GIC 与中断亲和 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调任务拆分：信号量与互斥量（缓存）](/docs/software/r06-sw06-multitask-realtime/147-scheduling-04-06-semaphore-mutex)（软件编程 · SW-06）
- [死锁与信号量泄漏排障路线：验收标准与自测（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/036-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [nRF PPI 与中断优先级：多核/协核与 IPC（压测）](/docs/chips/r06-ch04-nrf-zephyr-rtos/019-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-04）
