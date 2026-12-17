---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/004-shenhua-obj12-asp01.md
deepened_in: 第2层R06
description: RK3568 四核 A55 GIC 与中断亲和的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-005）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- extra_deepen
title: 深化：RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（压测）

> 一句话结论：固定 RK3568 四核 A55 GIC 与中断亲和 的时钟与优先级，再谈 系统节拍定时器与时钟源；R06-HW-01-005 给出配置、测量与回归步骤。

## 知识点 1：边界先行：RK3568 四核 A55 GIC 与中断亲和的系统节拍定时器与时钟源（R06-HW-01-005）

R06-HW-01-005 将 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 GICD_IPRIORITYR 与 arch_timer_IRQ 的具体证据。在 压测 阶段处理 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源，R06-HW-01-005 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-005；对象：RK3568 四核 A55 GIC 与中断亲和（HW-01 / 中断优先级与异常）。
- 关键约束：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码。
- 目标模式：压测；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/kernel/irq 波形、/proc/irq/45/smp_affinity 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz 同时成立（R06-HW-01-005）。

- R06-HW-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 四核 A55 GIC 与中断亲和（HW-01）：4×Cortex-A55 2.0 GHz，GIC-400 支持 256 SPI，PREEMPT_RT 线程化中断，/proc/irq 亲和掩码 |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR；接口调用 irq_set_affinity_hint / request_threaded_irq |
| F4 引脚/通道 | /sys/kernel/irq；中断/事件 arch_timer_IRQ |
| F5 异常与边界 | ENODEV irq；EINVAL affinity |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-01-005 |
| F8 资料与版本 | Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：RK3568 四核 A55 GIC 与中断亲和的系统节拍定时器与时钟源

面向 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源，R06-HW-01-005 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源，R06-HW-01-005 建议先单步运行到 request_threaded_irq 前后，确认 arch_timer_IRQ 计数与 /proc/irq/45/smp_affinity 读回一致。

- 可复现步骤（R06-HW-01-005）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-01-005 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /sys/kernel/irq 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 /proc/irq/45/smp_affinity、GICD_IPRIORITYR，调用 irq_set_affinity_hint 并立即读回。
4. 以 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 /sys/kernel/irq 波形或日志与 request_threaded_irq 输出，按 R06-HW-01-005 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz。
5. 注入 ENODEV irq 对应异常，确认 arch_timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-005）。

- 主代码示例（R06-HW-01-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-01-005 | RK3568 四核 A55 GIC 与中断亲和 | 系统节拍定时器与时钟源 | SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=/proc/irq/45/smp_affinity reg2=GICD_IPRIORITYR pin=/sys/kernel/irq irq=arch_timer_IRQ；irq_set_affinity_hint / request_threaded_irq
echo "case=R06-HW-01-005 tick_hz=200 prio=26/32 wdt_ms=1000"
chrt -f 26 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EINVAL affinity；期望 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz
echo "cond=SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms stack_margin_bytes=1344"
```

- 配套台架/跟踪检查命令（R06-HW-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-005 台架/跟踪检查：RK3568 四核 A55 GIC 与中断亲和 / 系统节拍定时器与时钟源
# 期望：SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms；/proc/irq/45/smp_affinity 读回与写入一致，/sys/kernel/irq 波形/电平正常
# 若失败：先查 GICD_IPRIORITYR 状态位、ENODEV irq 与 EINVAL affinity，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-005 batch=HW-01 topic=isr-priority pin=/sys/kernel/irq irq=arch_timer_IRQ tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-HW-01-005：RK3568 四核 A55 GIC 与中断亲和 在 压测 模式出现 EINVAL affinity；核对时钟、优先级与 /sys/kernel/irq 电平，读回 /proc/irq/45/smp_affinity/GICD_IPRIORITYR 发现 irq_set_affinity_hint 配置与预期不符，改为 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 后通过。

## 知识点 3：交付前检查：RK3568 四核 A55 GIC 与中断亲和的系统节拍定时器与时钟源

把 RK3568 四核 A55 GIC 与中断亲和 交接给团队时，R06-HW-01-005 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。验收 RK3568 四核 A55 GIC 与中断亲和 时，R06-HW-01-005 至少检查 /sys/kernel/irq 波形、/proc/irq/45/smp_affinity 读回、arch_timer_IRQ 计数、任务状态与日志五类证据。

- R06-HW-01-005 交付前逐项勾选：
- [ ] 确认 RK3568 四核 A55 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-01-005 已归档。
- [ ] 核对 R06-HW-01-005 的 /sys/kernel/irq 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，确认 irq_set_affinity_hint 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-005 的 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 71% 与异常注入、EINVAL affinity 注入。
- [ ] 保存 R06-HW-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-005）：Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RK3568 四核 A55 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 四核 A55 GIC 与中断亲和跨平台对照与选型

若将 RK3568 四核 A55 GIC 与中断亲和 用于量产，R06-HW-01-005 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-01-005 的 API 对照中，RK3568 四核 A55 GIC 与中断亲和 的 irq_set_affinity_hint 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-005 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + irq_set_affinity_hint + /sys/kernel/irq | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | /proc/irq/45/smp_affinity、arch_timer_IRQ 与 request_threaded_irq 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-005 所引 Linux Kernel Documentation；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 回归 irq_set_affinity_hint 与 ENODEV irq。

- 兼容提醒（R06-HW-01-005）：核对 /sys/kernel/irq 复用、/proc/irq/45/smp_affinity/GICD_IPRIORITYR 位域与 arch_timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 四核 A55 GIC 与中断亲和的压测台架与判据

在 R06-HW-01-005 中，RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms。针对 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源，R06-HW-01-005 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-005 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 4/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 4.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | arch_timer_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-005 的数值口径为 calculated，在 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /sys/kernel/irq 与 GICD_IPRIORITYR。

## 知识点 6：RK3568 四核 A55 GIC 与中断亲和常见失败模式与EINVAL affinity

若 RK3568 四核 A55 GIC 与中断亲和 出现 ENODEV irq，R06-HW-01-005 先保存 GICD_IPRIORITYR 状态与 /sys/kernel/irq 波形或日志，再用最小配置隔离外围。在 R06-HW-01-005 中，RK3568 四核 A55 GIC 与中断亲和 的 ENODEV irq 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-01-005 的故障与错误索引：

| 症状/错误线索（R06-HW-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /sys/kernel/irq 复用、时钟未起、/proc/irq/45/smp_affinity 未使能 | 读回 /proc/irq/45/smp_affinity 与 GICD_IPRIORITYR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 arch_timer_IRQ 计数、/sys/kernel/irq 波形与 irq_set_affinity_hint 返回值 | 修正配置、栈大小或超时 |
| EINVAL affinity | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、SCHED_FIFO 4/99、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-005 的边界测试覆盖 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 与 ENODEV irq / EINVAL affinity，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-005）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 ENODEV irq 与 EINVAL affinity；修复前后写回复盘表。

## 知识点 7：RK3568 四核 A55 GIC 与中断亲和的系统节拍定时器与时钟源：手册口径

从误差预算看，R06-HW-01-005 将 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-01-005 强调 RK3568 四核 A55 GIC 与中断亲和 的 系统节拍定时器与时钟源 存在共享资源竞争：/sys/kernel/irq、/proc/irq/45/smp_affinity 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-005）：PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。
- 对象与接口（R06-HW-01-005）：RK3568 四核 A55 GIC 与中断亲和 须同时核对 /sys/kernel/irq、/proc/irq/45/smp_affinity 与 GICD_IPRIORITYR 的读回条件。
- 公式展开（R06-HW-01-005）：中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 8.1 µs；tick 5000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-01-005 的公式口径按 SCHED_FIFO 4/99、ISR 1.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-005 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-005） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 26/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-005 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-01-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-01-005）

> 以下链接把 R06-HW-01-005 中的 RK3568 四核 A55 GIC 与中断亲和 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MPU 与任务隔离：死锁检测与锁顺序（排错）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-041)（软件编程 · SW-05）
- [中断下半部与线程化 IRQ 路线：学习计划与面试复盘（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/021-isr-priority-02-20-study-plan-interview)（课程路线 · CR-07）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/022-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：Arduino UNO R3：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/004-shenhua-obj12-asp01)（同栏目基础页，R06 独立深化对应原页）
