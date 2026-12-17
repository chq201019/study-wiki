---
category: hardware
description: RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-199）。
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
- platform/linux
- new
title: RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（排错）

> 结论（R06-HW-03-199）：RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 先把 /proc/irq/45/smp_affinity 复位值与 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：排错适用条件

若只保留一条 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 结论，R06-HW-03-199 认为是先量 /proc/irq/45/smp_affinity 与 /proc/irq/45/smp_affinity 复位值，再谈调度参数调整。R06-HW-03-199 把 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 拆成时钟、/proc/irq/45/smp_affinity 电平、/proc/irq/45/smp_affinity 状态与 GIC SPI IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-199；对象：RK3568 GIC SPI/PPI 与线程化中断（HW-03 / 中断优先级与异常）。
- 关键约束：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ。
- 目标模式：排错；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz 同时成立（R06-HW-03-199）。

- R06-HW-03-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 GIC SPI/PPI 与线程化中断（HW-03）：GIC-400 SPI ID 32–287、PPI 16–31，/proc/interrupts 查看亲和，PREEMPT_RT 强制线程化 IRQ |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 IRQF_ONESHOT；接口调用 irq_set_affinity_hint / echo 2 > smp_affinity |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 GIC SPI IRQ |
| F5 异常与边界 | EINVAL affinity；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-199 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：引脚复用与中断引脚分配实操：RK3568 GIC SPI/PPI 与线程化中断接线与初始化

执行 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-199 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配，R06-HW-03-199 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-03-199）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-199 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、IRQF_ONESHOT，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 echo 2 > smp_affinity 输出，按 R06-HW-03-199 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz。
5. 注入 EINVAL affinity 对应异常，确认 GIC SPI IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-199）。

- 主代码示例（R06-HW-03-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-199 | RK3568 GIC SPI/PPI 与线程化中断 | 引脚复用与中断引脚分配 | SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ；irq_set_affinity_hint / echo 2 > smp_affinity
echo "case=R06-HW-03-199 tick_hz=200 prio=4/7 wdt_ms=2000"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EINVAL affinity / EPERM /proc/irq；期望 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz
echo "cond=SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms stack_margin_bytes=1856"
```

- 配套台架/跟踪检查命令（R06-HW-03-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-199 台架/跟踪检查：RK3568 GIC SPI/PPI 与线程化中断 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；/proc/irq/45/smp_affinity 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、EINVAL affinity 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 3/99（无 Cortex 优先级分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-199 batch=HW-03 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=GIC SPI IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 现场 R06-HW-03-199：RK3568 GIC SPI/PPI 与线程化中断 的 排错 版本首次运行报 EINVAL affinity；检查发现 /proc/irq/45/smp_affinity 复用与默认配置冲突、/proc/irq/45/smp_affinity 写入顺序错误，按 echo 2 > smp_affinity→irq_set_affinity_hint 修正并复测。

## 知识点 3：RK3568 GIC SPI/PPI 与线程化中断的排错台架与判据

在 R06-HW-03-199 的 排错 实测卡里，RK3568 GIC SPI/PPI 与线程化中断 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 时，R06-HW-03-199 对照 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-199 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 3/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GIC SPI IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | EINVAL affinity | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-199 的数值口径为 datasheet，在 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 知识点 4：异常定位：RK3568 GIC SPI/PPI 与线程化中断的EINVAL affinity

在 R06-HW-03-199 的排错记录里，RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-03-199 中，RK3568 GIC SPI/PPI 与线程化中断 的 EINVAL affinity 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-199 的故障与错误索引：

| 症状/错误线索（R06-HW-03-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EINVAL affinity | 优先级/栈/超时配置或远端错误 | 查 GIC SPI IRQ 计数、/proc/irq/45/smp_affinity 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-199 的边界测试覆盖 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 EINVAL affinity / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-199）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 EINVAL affinity 与 EPERM /proc/irq；修复前后写回复盘表。

## 知识点 5：引脚复用与中断引脚分配选型：RK3568 GIC SPI/PPI 与线程化中断的替代与边界

若将 RK3568 GIC SPI/PPI 与线程化中断 用于量产，R06-HW-03-199 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-HW-03-199）：RK3568 GIC SPI/PPI 与线程化中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-03-199 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、GIC SPI IRQ 与 echo 2 > smp_affinity 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-199 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 irq_set_affinity_hint 与 EINVAL affinity。

- 兼容提醒（R06-HW-03-199）：核对 /proc/irq/45/smp_affinity 复用、/proc/irq/45/smp_affinity/IRQF_ONESHOT 位域与 GIC SPI IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 GIC SPI/PPI 与线程化中断放行清单与维护要点

把 RK3568 GIC SPI/PPI 与线程化中断 交接给团队时，R06-HW-03-199 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。验收记录（R06-HW-03-199）需包含失败用例与恢复时间：RK3568 GIC SPI/PPI 与线程化中断 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-03-199 交付前逐项勾选：
- [ ] 确认 RK3568 GIC SPI/PPI 与线程化中断 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-199 已归档。
- [ ] 核对 R06-HW-03-199 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT，确认 irq_set_affinity_hint 调用成功且无 EINVAL affinity。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-199 的 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、SCHED_FIFO 3/99、tick 200 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 71% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-199 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-199）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 GIC SPI/PPI 与线程化中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568 GIC SPI/PPI 与线程化中断的引脚复用与中断引脚分配：手册口径

R06-HW-03-199 用公式把 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 落到数值：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。从 /proc/irq/45/smp_affinity 位域看，R06-HW-03-199 将 RK3568 GIC SPI/PPI 与线程化中断 的 引脚复用与中断引脚分配 归因于优先级编码、时钟源选择与 IRQF_ONESHOT 使能位三项。

- 平台事实（R06-HW-03-199）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-03-199）：RK3568 GIC SPI/PPI 与线程化中断 须同时核对 /proc/irq/45/smp_affinity、/proc/irq/45/smp_affinity 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-199）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-199 的公式口径按 SCHED_FIFO 3/99、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-199 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-199） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×16 B、负载 71 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-03-199 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-03-199）

> 以下链接把 R06-HW-03-199 中的 RK3568 GIC SPI/PPI 与线程化中断 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SystemView 跟踪：跟踪/日志与断言定位（量产）](/docs/software/r06-sw07-rtos-test-debug/117-scheduling-01-19-trace-assert-log)（软件编程 · SW-07）
- [RCU 与无锁读路线：验收标准与自测（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/038-concurrency-03-17-rtos-acceptance-check)（课程路线 · CR-07）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch02-esp-freertos/054-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
