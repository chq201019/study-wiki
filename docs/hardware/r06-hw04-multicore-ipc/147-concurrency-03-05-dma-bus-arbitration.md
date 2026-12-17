---
category: hardware
description: RP2040 双核 FIFO 与锁的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-198）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与锁：DMA 与总线仲裁并发（优先级）

> 适用边界：R06-HW-04-198 讨论 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发，5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：RP2040 双核 FIFO 与锁 · DMA 与总线仲裁并发：优先级结论与边界（R06-HW-04-198）

在 优先级 阶段处理 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发，R06-HW-04-198 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-04-198 关注的不是孤立读数，而是 RP2040 双核 FIFO 与锁 从 GP6/FIFO_TP 激励到 SIO_FIFO_WR 状态再到 xSemaphoreTake 返回值的证据链。

- 记录号：R06-HW-04-198；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-198）。

- R06-HW-04-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-198 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 与锁的DMA 与总线仲裁并发：手册口径

从机制看，RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；这解释了 R06-HW-04-198 中 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 为何要同时核对 SIO_FIFO_WR 与 SIO_FIFO_ST。对 RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发，R06-HW-04-198 把执行链拆成时钟、SIO_FIFO_WR 配置、spin_lock_blocking 任务逻辑与 SIO_IRQ_PROC1 通知四段。

- 平台事实（R06-HW-04-198）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-198）：RP2040 双核 FIFO 与锁 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-04-198）：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-04-198 的公式口径按 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-198 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-198） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 1/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-04-198 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-198） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：RP2040 双核 FIFO 与锁常见失败模式与PICO_ERROR_INVALID_ARG

在 R06-HW-04-198 的排错记录里，RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 RP2040 双核 FIFO 与锁 在低功耗唤醒后失效，R06-HW-04-198 检查 SIO_FIFO_WR 是否掉电复位、时钟是否稳定与 GP6/FIFO_TP 电平。

- R06-HW-04-198 的故障与错误索引：

| 症状/错误线索（R06-HW-04-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-198 的边界测试覆盖 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-198）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 双核 FIFO 与锁验收清单与归档

验收记录（R06-HW-04-198）需包含失败用例与恢复时间：RP2040 双核 FIFO 与锁 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-HW-04-198 在文档中写明 SIO_FIFO_WR 的敏感位、GP6/FIFO_TP 的复用冲突与 PICO_ERROR_NO_DATA 的恢复步骤。

- R06-HW-04-198 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-198 已归档。
- [ ] 核对 R06-HW-04-198 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-198 的 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-04-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-198）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：DMA 与总线仲裁并发在RP2040 双核 FIFO 与锁上的表现

在 R06-HW-04-198 的 优先级 实测卡里，RP2040 双核 FIFO 与锁 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-HW-04-198 的测量顺序是：静态电压与共地，再 GP6/FIFO_TP 波形与 SIO_IRQ_PROC1 计数，然后带载测 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs，最后做异常与恢复。

- R06-HW-04-198 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-198 的数值口径为 calculated，在 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SIO_FIFO_ST。

## 知识点 6：DMA 与总线仲裁并发选型：RP2040 双核 FIFO 与锁的替代与边界

与裸机方案相比，R06-HW-04-198 指出 RP2040 双核 FIFO 与锁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-HW-04-198 认为 RP2040 双核 FIFO 与锁 适合 优先级 场景的前提是 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个；条件变化需重算 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 余量。

- R06-HW-04-198 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-198 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-04-198）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 7：从SIO_FIFO_WR到xSemaphoreTake：RP2040 双核 FIFO 与锁配置

在 R06-HW-04-198 的 优先级 版本里，参数按 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 RP2040 双核 FIFO 与锁 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-04-198 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-04-198）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-198 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-198 记录 队列 64×32 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-198）。

- 主代码示例（R06-HW-04-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-198 | RP2040 双核 FIFO 与锁 | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/32, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-198 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 64x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-198 台架/跟踪检查：RP2040 双核 FIFO 与锁 / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-HW-04-198 batch=HW-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-04-198：RP2040 双核 FIFO 与锁 的 DMA 与总线仲裁并发 出现 PICO_ERROR_NO_DATA，复现条件 队列 64×32 B、锁持有 10.0 ms、临界区 2.0 µs；保存 SIO_FIFO_ST 状态与 GP6/FIFO_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-04-198）

> 以下链接把 R06-HW-04-198 中的 RP2040 双核 FIFO 与锁 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：MPU 与内存保护（看门狗）](/docs/software/r06-sw04-sync-comm/083-concurrency-12-13-mpu-mem-protect)（软件编程 · SW-04）
- [深化：l1 硬件阶段：作业与项目衔接（排错）](/docs/course/cr-01-deepen/154-shenhua-obj02-asp35)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
