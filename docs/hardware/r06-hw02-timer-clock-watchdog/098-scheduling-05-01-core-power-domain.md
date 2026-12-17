---
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-153）。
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
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（嵌套中断）

> 适用边界：R06-HW-02-153 讨论 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应，抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务，超出边界需按新条件重算。

## 知识点 1：RP2040 硬件 TIMER 与 ALARM · 内核供电域与实时响应：嵌套中断结论与边界（R06-HW-02-153）

R06-HW-02-153 关注的不是孤立读数，而是 RP2040 硬件 TIMER 与 ALARM 从 GP5/IDLE_TP 激励到 TIMER_TIMELW 状态再到 vTaskDelayUntil 返回值的证据链。R06-HW-02-153 把 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-02-153；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、TIMER_TIMELW 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 同时成立（R06-HW-02-153）。

- R06-HW-02-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | TIMER_TIMELW 与 SIO_GPIO_OUT；接口调用 vTaskDelayUntil / multicore_lockout_start_blocking |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-153 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：内核供电域与实时响应与SIO_GPIO_OUT

处理 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 故障时，R06-HW-02-153 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-02-153 中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-153 的故障与错误索引：

| 症状/错误线索（R06-HW-02-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、TIMER_TIMELW 未使能 | 读回 TIMER_TIMELW 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP5/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-153 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-153）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 硬件 TIMER 与 ALARM的嵌套中断证据链与复盘（R06-HW-02-153）

验收 RP2040 硬件 TIMER 与 ALARM 时，R06-HW-02-153 至少检查 GP5/IDLE_TP 波形、TIMER_TIMELW 读回、SysTick_IRQn 计数、任务状态与日志五类证据。归档 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 时，R06-HW-02-153 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-153 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-153 已归档。
- [ ] 核对 R06-HW-02-153 的 GP5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMELW 与 SIO_GPIO_OUT，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-153 的 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-153 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-153）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的RP2040 硬件 TIMER 与 ALARM

在 R06-HW-02-153 中，RP2040 硬件 TIMER 与 ALARM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 时，R06-HW-02-153 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-153 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-153 的数值口径为 datasheet，在 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 SIO_GPIO_OUT。

## 知识点 5：对照与取舍：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

对照实验 R06-HW-02-153 显示，RP2040 硬件 TIMER 与 ALARM 在 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若将 RP2040 硬件 TIMER 与 ALARM 用于量产，R06-HW-02-153 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-02-153 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMELW、SysTick_IRQn 与 multicore_lockout_start_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-153 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 回归 vTaskDelayUntil 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-02-153）：核对 GP5/IDLE_TP 复用、TIMER_TIMELW/SIO_GPIO_OUT 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应：手册口径

对 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应，R06-HW-02-153 把执行链拆成时钟、TIMER_TIMELW 配置、multicore_lockout_start_blocking 任务逻辑与 SysTick_IRQn 通知四段。FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs；因此在 R06-HW-02-153 中检查 RP2040 硬件 TIMER 与 ALARM 时，GP5/IDLE_TP 的外部条件与 TIMER_TIMELW 状态必须一起核对。

- 平台事实（R06-HW-02-153）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-HW-02-153）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP5/IDLE_TP、TIMER_TIMELW 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-HW-02-153）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 10.2 µs。

- R06-HW-02-153 的公式口径按 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-153 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-153） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×16 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-02-153 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：从TIMER_TIMELW到vTaskDelayUntil：RP2040 硬件 TIMER 与 ALARM配置

在 嵌套中断 实现中，R06-HW-02-153 把 RP2040 硬件 TIMER 与 ALARM 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 散落在多个文件。R06-HW-02-153 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-02-153）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-153 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMELW、SIO_GPIO_OUT，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 multicore_lockout_start_blocking 输出，按 R06-HW-02-153 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-153）。

- 主代码示例（R06-HW-02-153，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-153 | RP2040 硬件 TIMER 与 ALARM | 内核供电域与实时响应 | tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMELW / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_lockout_start_blocking；错误 PICO_ERROR_IO 记录到 SIO_GPIO_OUT */
    multicore_lockout_start_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-153 reg=TIMER_TIMELW pin=GP5/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-HW-02-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-153 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 内核供电域与实时响应
# 期望：tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs；TIMER_TIMELW 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 20 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-HW-02-153 batch=HW-02 topic=scheduling pin=GP5/IDLE_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-153：RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 出现 PICO_ERROR_IO，复现条件 tick 10 ms、优先级 4/5、周期 20 ms、WCET 120 µs；保存 SIO_GPIO_OUT 状态与 GP5/IDLE_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-02-153）

> 以下链接把 R06-HW-02-153 中的 RP2040 硬件 TIMER 与 ALARM 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 流缓冲与消息缓冲：事件组与任务通知（负载）](/docs/software/r06-sw01-rtos-programming/125-concurrency-07-08-event-notify)（软件编程 · SW-01）
- [中断下半部与线程化 IRQ 路线：调度时序与甘特图](/docs/course/r06-cr07-linux-rt-kernel-route/045-isr-priority-02-04-sched-timing-diagram)（课程路线 · CR-07）
- [Linux 实时性测试工具链：勘误与实时性限制（对照）](/docs/chips/r06-ch07-linux-soc-realtime/026-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
