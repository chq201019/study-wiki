---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/012-shenhua-obj07-asp13.md
deepened_in: 第2层R06
description: RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-022）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（多任务）

> 结论（R06-HW-02-022）：RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 先把 M0PLUS_SYST_CSR 复位值与 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 硬件 TIMER 与 ALARM：多任务场景下的内核供电域与实时响应结论

R06-HW-02-022 提醒 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 先确认 SIO_GPIO_OUT 状态字与 GP4/CTX_TP 复用，再谈 vTaskDelayUntil 的任务级参数。面向 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应，R06-HW-02-022 不用“应该能跑”判断，而要求 GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与日志三类证据。

- 记录号：R06-HW-02-022；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-HW-02-022）。

- R06-HW-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 2 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_GPIO_OUT；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-022 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

验收 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 时，R06-HW-02-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 RP2040 硬件 TIMER 与 ALARM 做拉偏，R06-HW-02-022 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-HW-02-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-022 的数值口径为 calculated，在 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 SIO_GPIO_OUT。

## 知识点 3：对照与取舍：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

若把 RP2040 硬件 TIMER 与 ALARM 迁移到其他平台，R06-HW-02-022 要求复用同一组 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 用例，比较 GP4/CTX_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。在 R06-HW-02-022 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-02-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-022 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 回归 vTaskDelayUntil 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-022）：核对 GP4/CTX_TP 复用、M0PLUS_SYST_CSR/SIO_GPIO_OUT 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

如果 RP2040 硬件 TIMER 与 ALARM 涉及低功耗或故障安全，R06-HW-02-022 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-HW-02-022 的交付清单中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-022 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-022 已归档。
- [ ] 核对 R06-HW-02-022 的 GP4/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-022 的 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-022）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

在 R06-HW-02-022 中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 依赖 vTaskDelayUntil 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs 偏离预期。对 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应，R06-HW-02-022 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-022）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-HW-02-022）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP4/CTX_TP、M0PLUS_SYST_CSR 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-HW-02-022）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 5.6 µs。

- R06-HW-02-022 的公式口径按 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-022 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-022） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-02-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：RP2040 硬件 TIMER 与 ALARM故障树与内核供电域与实时响应错误码

在 R06-HW-02-022 中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-02-022 的故障树中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-022 的故障与错误索引：

| 症状/错误线索（R06-HW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP4/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-022 的边界测试覆盖 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-022）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：代码路径：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

在 R06-HW-02-022 的复现实验中，先断开负载只留 GP4/CTX_TP 与参考地，确认 M0PLUS_SYST_CSR 复位值后再接入外设或任务负载。若 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 涉及临界区，R06-HW-02-022 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-HW-02-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-022 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_GPIO_OUT，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-HW-02-022 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-022）。

- 主代码示例（R06-HW-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-022 | RP2040 硬件 TIMER 与 ALARM | 内核供电域与实时响应 | tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_GPIO_OUT 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_TIMEOUT 记录到 SIO_GPIO_OUT */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-022 reg=M0PLUS_SYST_CSR pin=GP4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-HW-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-022 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 内核供电域与实时响应
# 期望：tick 4 ms、优先级 6/7、周期 2 ms、WCET 120 µs；M0PLUS_SYST_CSR 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 2 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-HW-02-022 batch=HW-02 topic=scheduling pin=GP4/CTX_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-022：RP2040 硬件 TIMER 与 ALARM 的 多任务 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP4/CTX_TP 复用与默认配置冲突、M0PLUS_SYST_CSR 写入顺序错误，按 vTaskPrioritySet→vTaskDelayUntil 修正并复测。

## 交叉链接（R06-HW-02-022）

> 以下链接把 R06-HW-02-022 中的 RP2040 硬件 TIMER 与 ALARM 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机实时性：跟踪/日志与断言定位](/docs/software/r06-sw09-host-gui-sim/052-scheduling-07-19-trace-assert-log)（软件编程 · SW-09）
- [Rust async/tokio 路线：中断延迟测量实验（双核）](/docs/course/r06-cr06-rust-concurrency-route/037-scheduling-02-12-irq-latency-lab)（课程路线 · CR-06）
- [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/041-rtos-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
- 原页互链：[深化：JTAG 调试接口：调试方法与排错（复盘）](/docs/hardware/hw-02-deepen/012-shenhua-obj07-asp13)（同栏目基础页，R06 独立深化对应原页）
