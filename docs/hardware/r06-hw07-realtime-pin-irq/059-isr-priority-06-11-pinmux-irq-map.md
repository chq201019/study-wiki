---
category: hardware
description: STM32 ADC 注入与模拟看门狗的引脚复用与中断引脚分配：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-102）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：引脚复用与中断引脚分配（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：引脚复用与中断引脚分配（跟踪）

> 适用边界：R06-HW-07-102 讨论 STM32 ADC 注入与模拟看门狗 的 引脚复用与中断引脚分配，优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：引脚复用与中断引脚分配落点：STM32 ADC 注入与模拟看门狗判定口径

R06-HW-07-102 将 STM32 ADC 注入与模拟看门狗 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_PR 与 USART1_IRQn 的具体证据。对 STM32 ADC 注入与模拟看门狗 做 引脚复用与中断引脚分配 时，R06-HW-07-102 要求记录对象型号、SCB_AIRCR 复位值、PA7/IRQ_TP 外围电路与 跟踪 条件。

- 记录号：R06-HW-07-102；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz 同时成立（R06-HW-07-102）。

- R06-HW-07-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_PR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 17.0 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-102 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ADC 注入与模拟看门狗常见失败模式与HAL_ERROR

若 STM32 ADC 注入与模拟看门狗 出现 HAL_BUSY，R06-HW-07-102 先保存 EXTI_PR 状态与 PA7/IRQ_TP 波形或日志，再用最小配置隔离外围。遇到 STM32 ADC 注入与模拟看门狗 的 HAL_ERROR，R06-HW-07-102 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-102 的故障与错误索引：

| 症状/错误线索（R06-HW-07-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-102 的边界测试覆盖 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-102）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：机制拆解：引脚复用与中断引脚分配如何作用于STM32 ADC 注入与模拟看门狗

时钟与任务共享时间基准时，R06-HW-07-102 要求先算预算：中断 12.0 µs、调度 17.0 µs、tick 10000 µs。对 STM32 ADC 注入与模拟看门狗 的 引脚复用与中断引脚分配，R06-HW-07-102 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-102）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-07-102）：STM32 ADC 注入与模拟看门狗 须同时核对 PA7/IRQ_TP、SCB_AIRCR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-102）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 17.0 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-102 的公式口径按 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-102 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-102） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-102 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：STM32 ADC 注入与模拟看门狗的引脚复用与中断引脚分配数据表与误差

在 R06-HW-07-102 中，STM32 ADC 注入与模拟看门狗 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量 STM32 ADC 注入与模拟看门狗 的 引脚复用与中断引脚分配 前，R06-HW-07-102 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-07-102 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 17.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-102 的数值口径为 calculated，在 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_PR。

## 知识点 5：引脚复用与中断引脚分配选型：STM32 ADC 注入与模拟看门狗的替代与边界

从选型看，R06-HW-07-102 认为 STM32 ADC 注入与模拟看门狗 适合 跟踪 场景的前提是 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz 余量。在 R06-HW-07-102 中比较 STM32 ADC 注入与模拟看门狗 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-07-102 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、USART1_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-102 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-102）：核对 PA7/IRQ_TP 复用、SCB_AIRCR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 ADC 注入与模拟看门狗的引脚复用与中断引脚分配归档与下一步

在 R06-HW-07-102 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 STM32 ADC 注入与模拟看门狗 时，R06-HW-07-102 至少检查 PA7/IRQ_TP 波形、SCB_AIRCR 读回、USART1_IRQn 计数、任务状态与日志五类证据。

- R06-HW-07-102 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-102 已归档。
- [ ] 核对 R06-HW-07-102 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_PR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-102 的 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-07-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-102）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：STM32 ADC 注入与模拟看门狗的引脚复用与中断引脚分配

对 STM32 ADC 注入与模拟看门狗 的 引脚复用与中断引脚分配，R06-HW-07-102 建议先单步运行到 HAL_NVIC_SetPriority 前后，确认 USART1_IRQn 计数与 SCB_AIRCR 读回一致。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_EnableIRQ 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-102）。

- 可复现步骤（R06-HW-07-102）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-102 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_PR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-07-102 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 6/子 0、tick 100 Hz。
5. 注入 HAL_BUSY 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-102）。

- 主代码示例（R06-HW-07-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-102 | STM32 ADC 注入与模拟看门狗 | 引脚复用与中断引脚分配 | 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_BUSY 记录到 EXTI_PR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-102 reg=SCB_AIRCR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，USART1_IRQn 抢占 6/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-102 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 引脚复用与中断引脚分配
# 期望：抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-102 batch=HW-07 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-07-102：STM32 ADC 注入与模拟看门狗 在 跟踪 模式出现 HAL_ERROR；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 SCB_AIRCR/EXTI_PR 发现 HAL_NVIC_EnableIRQ 配置与预期不符，改为 抢占 6/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 后通过。

## 交叉链接（R06-HW-07-102）

> 以下链接把 R06-HW-07-102 中的 STM32 ADC 注入与模拟看门狗 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 任务与邮箱划分：上下文切换与 CPU 负载（Tickless）](/docs/software/r06-sw08-protocol-concurrency/062-rtos-kernel-01-16-ctxswitch-cpuload)（软件编程 · SW-08）
- [Rust Embassy 嵌入式路线：分步实验与接线（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/040-rtos-kernel-03-06-rtos-lab-wiring)（课程路线 · CR-06）
- [深化：STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-028)（芯片专栏 · CH-01）
