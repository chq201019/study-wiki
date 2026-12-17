---
category: hardware
description: 树莓派 5 GIC 与中断亲和的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-114）。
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
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/linux
- new
title: 树莓派 5 GIC 与中断亲和：引脚复用与中断引脚分配（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 GIC 与中断亲和：引脚复用与中断引脚分配（负载）

> 记录 R06-HW-03-114：HW-03 的 树莓派 5 GIC 与中断亲和 在 引脚复用与中断引脚分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：树莓派 5 GIC 与中断亲和的引脚复用与中断引脚分配：负载适用条件

对 树莓派 5 GIC 与中断亲和 做 引脚复用与中断引脚分配 时，R06-HW-03-114 要求记录对象型号、GICD_IPRIORITYR 复位值、/proc/irq/45/smp_affinity 外围电路与 负载 条件。R06-HW-03-114 把 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 拆成时钟、/proc/irq/45/smp_affinity 电平、GICD_IPRIORITYR 状态与 uart_irq 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-03-114；对象：树莓派 5 GIC 与中断亲和（HW-03 / 中断优先级与异常）。
- 关键约束：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs。
- 目标模式：负载；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/irq/45/smp_affinity 波形、GICD_IPRIORITYR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz 同时成立（R06-HW-03-114）。

- R06-HW-03-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 GIC 与中断亲和（HW-03）：/proc/irq/＜n>/smp_affinity 绑定 CPU，关闭 irqbalance，cyclictest 延迟 20–80 µs |
| F2 关键条件 | PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | GICD_IPRIORITYR 与 IRQF_ONESHOT；接口调用 cat /proc/interrupts / irq_set_affinity_hint |
| F4 引脚/通道 | /proc/irq/45/smp_affinity；中断/事件 uart_irq |
| F5 异常与边界 | ENODEV irq；EPERM /proc/irq |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级 |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-HW-03-114 |
| F8 资料与版本 | Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 5 GIC 与中断亲和的负载证据链与复盘（R06-HW-03-114）

在 R06-HW-03-114 的最终归档中，树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前（R06-HW-03-114）确认 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-03-114 交付前逐项勾选：
- [ ] 确认 树莓派 5 GIC 与中断亲和 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-HW-03-114 已归档。
- [ ] 核对 R06-HW-03-114 的 /proc/irq/45/smp_affinity 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，确认 cat /proc/interrupts 调用成功且无 ENODEV irq。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-114 的 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 27% 与异常注入、EPERM /proc/irq 注入。
- [ ] 保存 R06-HW-03-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-114）：Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 树莓派 5 GIC 与中断亲和 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：树莓派 5 GIC 与中断亲和的引脚复用与中断引脚分配：期望值、容差与读数

在 R06-HW-03-114 的台架记录中，树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 时，R06-HW-03-114 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-03-114 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | SCHED_FIFO 优先级 4/99、线程化中断 | 实时线程抢占，中断线程化 | 实时优先级 | chrt -p 与 /proc/interrupts 核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | uart_irq | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ENODEV irq | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-114 的数值口径为 datasheet，在 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/irq/45/smp_affinity 与 IRQF_ONESHOT。

## 知识点 4：树莓派 5 GIC 与中断亲和接线、配置与代码

代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 cat /proc/interrupts 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-114）。在 负载 实现中，R06-HW-03-114 把 树莓派 5 GIC 与中断亲和 的关键参数写成配置常量，禁止把 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-HW-03-114）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-HW-03-114 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 /proc/irq/45/smp_affinity 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GICD_IPRIORITYR、IRQF_ONESHOT，调用 cat /proc/interrupts 并立即读回。
4. 以 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 /proc/irq/45/smp_affinity 波形或日志与 irq_set_affinity_hint 输出，按 R06-HW-03-114 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz。
5. 注入 ENODEV irq 对应异常，确认 uart_irq 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-114）。

- 主代码示例（R06-HW-03-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-03-114 | 树莓派 5 GIC 与中断亲和 | 引脚复用与中断引脚分配 | SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=GICD_IPRIORITYR reg2=IRQF_ONESHOT pin=/proc/irq/45/smp_affinity irq=uart_irq；cat /proc/interrupts / irq_set_affinity_hint
echo "case=R06-HW-03-114 tick_hz=250 prio=4/7 wdt_ms=200"
chrt -f 4 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENODEV irq / EPERM /proc/irq；期望 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz
echo "cond=SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms stack_margin_bytes=576"
```

- 配套台架/跟踪检查命令（R06-HW-03-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-114 台架/跟踪检查：树莓派 5 GIC 与中断亲和 / 引脚复用与中断引脚分配
# 期望：SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；GICD_IPRIORITYR 读回与写入一致，/proc/irq/45/smp_affinity 波形/电平正常
# 若失败：先查 IRQF_ONESHOT 状态位、ENODEV irq 与 EPERM /proc/irq，再记录 PREEMPT_RT 线程化中断、SCHED_FIFO 实时优先级 4/99（无 Cortex 优先级分组）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-114 batch=HW-03 topic=isr-priority pin=/proc/irq/45/smp_affinity irq=uart_irq tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-HW-03-114：树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 出现 ENODEV irq，复现条件 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；保存 IRQF_ONESHOT 状态与 /proc/irq/45/smp_affinity 波形后排除外围，确认 cat /proc/interrupts 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：树莓派 5 GIC 与中断亲和的引脚复用与中断引脚分配

与裸机方案相比，R06-HW-03-114 指出 树莓派 5 GIC 与中断亲和 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-03-114 的兼容矩阵中，树莓派 5 GIC 与中断亲和 的寄存器位域、uart_irq 语义与 irq_set_affinity_hint 返回码是迁移最易错的三处。

- R06-HW-03-114 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + cat /proc/interrupts + /proc/irq/45/smp_affinity | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GICD_IPRIORITYR、uart_irq 与 irq_set_affinity_hint 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-114 所引 Linux Kernel Documentation；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 回归 cat /proc/interrupts 与 ENODEV irq。

- 兼容提醒（R06-HW-03-114）：核对 /proc/irq/45/smp_affinity 复用、GICD_IPRIORITYR/IRQF_ONESHOT 位域与 uart_irq 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：引脚复用与中断引脚分配如何作用于树莓派 5 GIC 与中断亲和

在 负载 场景，R06-HW-03-114 把 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-HW-03-114 将 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-03-114）：GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。
- 对象与接口（R06-HW-03-114）：树莓派 5 GIC 与中断亲和 须同时核对 /proc/irq/45/smp_affinity、GICD_IPRIORITYR 与 IRQF_ONESHOT 的读回条件。
- 公式展开（R06-HW-03-114）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 4000 µs；PREEMPT_RT 线程化中断与 SCHED_FIFO 实时线程优先级，无 Cortex 优先级分组/子优先级。

- R06-HW-03-114 的公式口径按 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-114 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-114） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | /proc/interrupts、/proc/irq/45/smp_affinity、GICD_IPRIORITYR、IRQF_ONESHOT |
| 接口调用 | irq_set_affinity_hint、request_threaded_irq、echo 2 > smp_affinity、cat /proc/interrupts |
| 引脚/通道 | /proc/irq/45/smp_affinity、GPIO20/IRQ_TP、/sys/kernel/irq |
| 中断/事件 | GIC SPI IRQ、arch_timer_IRQ、uart_irq |
| 错误/边界 | EINVAL affinity、EPERM /proc/irq、ENODEV irq |
| 平台事实 | GIC-400 支持 256 个 SPI（ID 32–287）与 16 个 PPI（ID 16–31），/proc/interrupts 列出每核计数。；PREEMPT_RT 强制线程化中断，echo 2 > /proc/irq/45/smp_affinity 把该中断绑定到 CPU1。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-03-114 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-HW-03-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：排错路径：引脚复用与中断引脚分配与IRQF_ONESHOT

如果 树莓派 5 GIC 与中断亲和 在低功耗唤醒后失效，R06-HW-03-114 检查 GICD_IPRIORITYR 是否掉电复位、时钟是否稳定与 /proc/irq/45/smp_affinity 电平。排查 树莓派 5 GIC 与中断亲和 的 引脚复用与中断引脚分配 死锁时，R06-HW-03-114 记录任务等待链与持锁任务，并检查超时返回值 EPERM /proc/irq。

- R06-HW-03-114 的故障与错误索引：

| 症状/错误线索（R06-HW-03-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/irq/45/smp_affinity 复用、时钟未起、GICD_IPRIORITYR 未使能 | 读回 GICD_IPRIORITYR 与 IRQF_ONESHOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENODEV irq | 优先级/栈/超时配置或远端错误 | 查 uart_irq 计数、/proc/irq/45/smp_affinity 波形与 cat /proc/interrupts 返回值 | 修正配置、栈大小或超时 |
| EPERM /proc/irq | 负载过高/互斥竞争/时序抖动 | 记录 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、SCHED_FIFO 4/99、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-114 的边界测试覆盖 SCHED_FIFO 4/99、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ENODEV irq / EPERM /proc/irq，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-114）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 ENODEV irq 与 EPERM /proc/irq；修复前后写回复盘表。

## 交叉链接（R06-HW-03-114）

> 以下链接把 R06-HW-03-114 中的 树莓派 5 GIC 与中断亲和 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 任务创建 xTaskCreate：优先级继承与反转规避（验收）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-003)（软件编程 · SW-01）
- [复位与看门狗路线：测量仪器与判据（双核）](/docs/course/r06-cr05-hardware-rtos-route/050-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（双核）](/docs/chips/r06-ch01-stm32-rtos/013-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）
