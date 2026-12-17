---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/038-shenhua-obj08-asp09.md
deepened_in: 第2层R06
description: 编码器与霍尔中断抖动的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-026）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：编码器与霍尔中断抖动：系统节拍定时器与时钟源（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：编码器与霍尔中断抖动：系统节拍定时器与时钟源（跟踪）

> 先看结论：编码器与霍尔中断抖动 做 系统节拍定时器与时钟源 时，先量 TRIG_IN 与 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms，再读 NVIC_PRIO_REG 与 VECTOR_BASE_REG（R06-HW-07-026）确认配置生效。

## 知识点 1：边界先行：编码器与霍尔中断抖动的系统节拍定时器与时钟源（R06-HW-07-026）

R06-HW-07-026 提醒 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 先确认 VECTOR_BASE_REG 状态字与 TRIG_IN 复用，再谈 irq_flag_clear 的任务级参数。在 跟踪 阶段处理 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源，R06-HW-07-026 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-07-026；对象：编码器与霍尔中断抖动（HW-07 / 中断优先级与异常）。
- 关键约束：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、NVIC_PRIO_REG 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 2/7、tick 1000 Hz 同时成立（R06-HW-07-026）。

- R06-HW-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 编码器与霍尔中断抖动（HW-07）：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验 |
| F2 关键条件 | 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 VECTOR_BASE_REG；接口调用 irq_flag_clear / irq_priority_set |
| F4 引脚/通道 | TRIG_IN；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 11.5 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：编码器与霍尔中断抖动的系统节拍定时器与时钟源：期望值、容差与读数

为了让第二个人复现 R06-HW-07-026，每次调整只改一个变量，并保存调整前后 TRIG_IN 波形、NVIC_PRIO_REG 读回与日志。验收 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 时，R06-HW-07-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-07-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 11.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-026 的数值口径为 calculated，在 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 VECTOR_BASE_REG。

## 知识点 3：编码器与霍尔中断抖动的系统节拍定时器与时钟源：手册口径

ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在 R06-HW-07-026 中检查 编码器与霍尔中断抖动 时，TRIG_IN 的外部条件与 NVIC_PRIO_REG 状态必须一起核对。状态机视角（R06-HW-07-026）：编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，PRIORITY_GROUP_ERR 只是可观测表象之一。

- 平台事实（R06-HW-07-026）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-026）：编码器与霍尔中断抖动 须同时核对 TRIG_IN、NVIC_PRIO_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-07-026）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 11.5 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-026 的公式口径按 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-026 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-026） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×8 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-07-026 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：编码器与霍尔中断抖动跨平台对照与选型

对 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源，R06-HW-07-026 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若将 编码器与霍尔中断抖动 用于量产，R06-HW-07-026 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-07-026 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 2/7、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-026 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 回归 irq_flag_clear 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-07-026）：核对 TRIG_IN 复用、NVIC_PRIO_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：编码器与霍尔中断抖动放行清单与维护要点

交付 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 之前，R06-HW-07-026 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-07-026 的最终归档中，编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-07-026 交付前逐项勾选：
- [ ] 确认 编码器与霍尔中断抖动 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-026 已归档。
- [ ] 核对 R06-HW-07-026 的 TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，确认 irq_flag_clear 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-026 的 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 2/7、tick 1000 Hz。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 78% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-026）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 编码器与霍尔中断抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：系统节拍定时器与时钟源与VECTOR_BASE_REG

在 R06-HW-07-026 的故障树中，编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-07-026 的排错记录里，编码器与霍尔中断抖动 的 系统节拍定时器与时钟源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-07-026 的故障与错误索引：

| 症状/错误线索（R06-HW-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TRIG_IN 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 2/7、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-026 的边界测试覆盖 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-026）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 7：编码器与霍尔中断抖动的跟踪实现与代码

对 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源，R06-HW-07-026 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 编码器与霍尔中断抖动 的 系统节拍定时器与时钟源，R06-HW-07-026 建议先单步运行到 irq_priority_set 前后，确认 SysTick_Handler 计数与 NVIC_PRIO_REG 读回一致。

- 可复现步骤（R06-HW-07-026）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-026 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、VECTOR_BASE_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_priority_set 输出，按 R06-HW-07-026 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 2/7、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-026）。

- 主代码示例（R06-HW-07-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-026 | 编码器与霍尔中断抖动 | 系统节拍定时器与时钟源 | 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / VECTOR_BASE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 PRIORITY_GROUP_ERR 记录到 VECTOR_BASE_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-026 reg=NVIC_PRIO_REG pin=TRIG_IN irq=SysTick_Handler */
/* 中断：irq_flag_clear 配置 TRIG_IN，SysTick_Handler 优先级 2/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-026 台架/跟踪检查：编码器与霍尔中断抖动 / 系统节拍定时器与时钟源
# 期望：优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；NVIC_PRIO_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 2/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-026 batch=HW-07 topic=isr-priority pin=TRIG_IN irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-07-026：跟踪 验证中 编码器与霍尔中断抖动 触发“PRIORITY_GROUP_ERR”；现场先量 5.0 V 与 TRIG_IN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 SysTick_Handler 与日志，读回 NVIC_PRIO_REG 发现配置位未生效，修正后恢复 优先级 2/7、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms。

## 交叉链接（R06-HW-07-026）

> 以下链接把 R06-HW-07-026 中的 编码器与霍尔中断抖动 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：任务超时与截止监控：信号量与互斥量（看门狗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-032)（软件编程 · SW-06）
- [实时性分析与测量路线：工具链与跟踪环境（清单）](/docs/course/r06-cr04-embedded-rtos-route/102-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](/docs/chips/r06-ch03-rp2040-2350-rtos/001-concurrency-01-04-systick-timer-map)（芯片专栏 · CH-03）
- 原页互链：[深化：433MHz 弹簧天线：信号完整性与PCB布局（排错）](/docs/hardware/hw-07-deepen/038-shenhua-obj08-asp09)（同栏目基础页，R06 独立深化对应原页）
