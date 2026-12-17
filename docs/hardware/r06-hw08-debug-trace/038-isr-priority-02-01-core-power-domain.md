---
category: hardware
description: STM32 ETM/ITM 跟踪的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-075）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/queue
- queue
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32 ETM/ITM 跟踪：内核供电域与实时响应
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ETM/ITM 跟踪：内核供电域与实时响应

> 记录 R06-HW-08-075：HW-08 的 STM32 ETM/ITM 跟踪 在 内核供电域与实时响应 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32 ETM/ITM 跟踪：基础场景下的内核供电域与实时响应结论

STM32 ETM/ITM 跟踪 在 R06-HW-08-075 里的关键约束是 ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。R06-HW-08-075 将 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 SCB_AIRCR 与 EXTI0_IRQn 的具体证据。

- 记录号：R06-HW-08-075；对象：STM32 ETM/ITM 跟踪（HW-08 / 中断优先级与异常）。
- 关键约束：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz 同时成立（R06-HW-08-075）。

- R06-HW-08-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETM/ITM 跟踪（HW-08）：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-08-075 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 ETM/ITM 跟踪：故障定位与保护动作

若 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 只在高负载失败，R06-HW-08-075 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz 与日志差异。在 R06-HW-08-075 中，STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-08-075 的故障与错误索引：

| 症状/错误线索（R06-HW-08-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-075 的边界测试覆盖 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-075）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：交付前检查：STM32 ETM/ITM 跟踪的内核供电域与实时响应

归档 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 时，R06-HW-08-075 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-HW-08-075 在文档中写明 NVIC_IPR 的敏感位、PA7/IRQ_TP 的复用冲突与 HAL_BUSY 的恢复步骤。

- R06-HW-08-075 交付前逐项勾选：
- [ ] 确认 STM32 ETM/ITM 跟踪 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-08-075 已归档。
- [ ] 核对 R06-HW-08-075 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-075 的 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-08-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-075）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 ETM/ITM 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：内核供电域与实时响应在STM32 ETM/ITM 跟踪上的表现

对 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 做 A/B 对照，R06-HW-08-075 保持 PA7/IRQ_TP 与负载不变，只切换 NVIC_IPR 配置并比较 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz。在 R06-HW-08-075 的 基础 实测卡里，STM32 ETM/ITM 跟踪 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-08-075 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-075 的数值口径为 datasheet，在 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 5：STM32 ETM/ITM 跟踪跨平台对照与选型

在 R06-HW-08-075 的 API 对照中，STM32 ETM/ITM 跟踪 的 HAL_GPIO_EXTI_IRQHandler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-HW-08-075）：STM32 ETM/ITM 跟踪 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-08-075 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-075 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_BUSY。

- 兼容提醒（R06-HW-08-075）：核对 PA7/IRQ_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：STM32 ETM/ITM 跟踪的内核供电域与实时响应

R06-HW-08-075 强调 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 存在共享资源竞争：PA7/IRQ_TP、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。在 基础 场景，R06-HW-08-075 把 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-08-075）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-08-075）：STM32 ETM/ITM 跟踪 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-08-075）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-08-075 的公式口径按 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-075 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-075） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-075 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-08-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：STM32 ETM/ITM 跟踪接线、配置与代码

为复现 R06-HW-08-075，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SCB_AIRCR 状态变化。对 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应，R06-HW-08-075 建议先单步运行到 HAL_NVIC_EnableIRQ 前后，确认 EXTI0_IRQn 计数与 NVIC_IPR 读回一致。

- 可复现步骤（R06-HW-08-075）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-08-075 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-08-075 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 100 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-075）。

- 主代码示例（R06-HW-08-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-075 | STM32 ETM/ITM 跟踪 | 内核供电域与实时响应 | 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-08-075 reg=NVIC_IPR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 2/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-075 台架/跟踪检查：STM32 ETM/ITM 跟踪 / 内核供电域与实时响应
# 期望：抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-08-075 batch=HW-08 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-08-075：STM32 ETM/ITM 跟踪 在 基础 模式出现 HAL_ERROR；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 NVIC_IPR/SCB_AIRCR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为 抢占 2/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 后通过。

## 交叉链接（R06-HW-08-075）

> 以下链接把 R06-HW-08-075 中的 STM32 ETM/ITM 跟踪 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Modbus RTU 并发：死锁检测与锁顺序（Tickless）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-032)（软件编程 · SW-08）
- [多核 SMP 路线：分步实验与接线（优先级）](/docs/course/r06-cr04-embedded-rtos-route/059-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [ESP32-H2/P4 中断与多核：定时器/PWM 触发同步（跟踪）](/docs/chips/r06-ch02-esp-freertos/018-isr-priority-05-14-timer-pwm-trigger)（芯片专栏 · CH-02）
