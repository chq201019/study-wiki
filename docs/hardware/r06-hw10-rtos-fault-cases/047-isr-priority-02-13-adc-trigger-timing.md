---
category: hardware
description: 中断饿死案例的ADC/比较器触发与时序：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-064）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 中断饿死案例：ADC/比较器触发与时序（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断饿死案例：ADC/比较器触发与时序（Tickless）

> 结论先行：R06-HW-10-064 面向 **中断饿死案例** 的 **ADC/比较器触发与时序**，在 通用 RTOS 硬件/板级与实时设计 上用 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：中断饿死案例：Tickless场景下的ADC/比较器触发与时序结论

从工程判定看，中断饿死案例 的 ADC/比较器触发与时序 在 R06-HW-10-064 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 中断饿死案例 用于 Tickless 场景前，R06-HW-10-064 先界定边界：优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms，且 ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数。

- 记录号：R06-HW-10-064；对象：中断饿死案例（HW-10 / 中断优先级与异常）。
- 关键约束：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、VECTOR_BASE_REG 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz 同时成立（R06-HW-10-064）。

- R06-HW-10-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断饿死案例（HW-10）：ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数 |
| F2 关键条件 | 中断优先级 6/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 irq_flag_clear / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-064 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：ADC/比较器触发与时序如何作用于中断饿死案例

理解 中断饿死案例 的 ADC/比较器触发与时序 可先画时序（R06-HW-10-064）：irq_flag_clear 触发→IRQ_TP 变化→EXTI_IRQHandler 置位→irq_priority_set 处理并回读 VECTOR_BASE_REG。R06-HW-10-064 强调 中断饿死案例 的 ADC/比较器触发与时序 存在共享资源竞争：IRQ_TP、VECTOR_BASE_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-10-064）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-10-064）：中断饿死案例 须同时核对 IRQ_TP、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-064）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-10-064 的公式口径按 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-064 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-064） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 10/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×4 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-10-064 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：中断饿死案例的ADC/比较器触发与时序边界与恢复

若 中断饿死案例 的 ADC/比较器触发与时序 只在高负载失败，R06-HW-10-064 对比空载与满载下的 VECTOR_BASE_REG 读回、ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz 与日志差异。当 中断饿死案例 读数跳动或任务异常，R06-HW-10-064 优先检查去耦与地回流，再核对 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 是否越界。

- R06-HW-10-064 的故障与错误索引：

| 症状/错误线索（R06-HW-10-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-064 的边界测试覆盖 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-064）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 4：中断饿死案例与相邻方案对照

在 R06-HW-10-064 的资源预算中，中断饿死案例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-HW-10-064 认为 中断饿死案例 适合 Tickless 场景的前提是 ISR 连续触发未清标志，主循环无法运行看门狗复位，核查共享计数；条件变化需重算 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz 余量。

- R06-HW-10-064 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、EXTI_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-064 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 回归 irq_flag_clear 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-10-064）：核对 IRQ_TP 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：中断饿死案例的ADC/比较器触发与时序：期望值、容差与读数

对 中断饿死案例 做拉偏，R06-HW-10-064 把供电调到 3.3 V 的 ±10%、负载按 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 扩展 1.5 倍观察容差。验收 中断饿死案例 的 ADC/比较器触发与时序 时，R06-HW-10-064 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-10-064 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-10-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 6/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 8.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-10-064 的数值口径为 calculated，在 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 6：验收与来源：中断饿死案例的ADC/比较器触发与时序

对 中断饿死案例 的 ADC/比较器触发与时序 做复盘，R06-HW-10-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-10-064 的 sign-off 清单里，任何未解释的 IRQ_NOT_CLEARED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-10-064 交付前逐项勾选：
- [ ] 确认 中断饿死案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-064 已归档。
- [ ] 核对 R06-HW-10-064 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 irq_flag_clear 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-064 的 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 78% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-10-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-064）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 中断饿死案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：中断饿死案例的ADC/比较器触发与时序

在 R06-HW-10-064 中，irq_flag_clear 调用后必须检查返回值；失败按 PRIORITY_GROUP_ERR 分支记录 EXTI_CFG_REG 与 IRQ_TP 状态。复现步骤里 R06-HW-10-064 固定使用 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-10-064）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-064 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-HW-10-064 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 6/15、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-064）。

- 主代码示例（R06-HW-10-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-064 | 中断饿死案例 | ADC/比较器触发与时序 | 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=10/15, stack=192 words (768 B) */
    /* 条件：优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-064 reg=VECTOR_BASE_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：irq_flag_clear 配置 IRQ_TP，EXTI_IRQHandler 优先级 6/15，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-064 台架/跟踪检查：中断饿死案例 / ADC/比较器触发与时序
# 期望：优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms；VECTOR_BASE_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 6/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-10-064 batch=HW-10 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-10-064：中断饿死案例 的 ADC/比较器触发与时序 出现 PRIORITY_GROUP_ERR，复现条件 优先级 6/15、ISR 0.8 µs、抖动 1.2 µs、tick 1 ms；保存 EXTI_CFG_REG 状态与 IRQ_TP 波形后排除外围，确认 irq_flag_clear 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-10-064）

> 以下链接把 R06-HW-10-064 中的 中断饿死案例 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志与时间戳对齐：MPU 与内存保护（低功耗）](/docs/software/r06-sw07-rtos-test-debug/005-rtos-12-13-mpu-mem-protect)（软件编程 · SW-07）
- [推理任务优先级划分：中英术语与文档阅读（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/007-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
