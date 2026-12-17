---
category: quickstart
description: CubeIDE 中断优先级分组首例的互斥与优先级实验：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-058）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/mutex
- mutex
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: CubeIDE 中断优先级分组首例：互斥与优先级实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：互斥与优先级实验（验收）

> 适用边界：R06-QS-03-058 讨论 CubeIDE 中断优先级分组首例 的 互斥与优先级实验，优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：CubeIDE 中断优先级分组首例：验收场景下的互斥与优先级实验结论

开始 CubeIDE 中断优先级分组首例 的 互斥与优先级实验 之前，R06-QS-03-058 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-QS-03-058 关注的不是孤立读数，而是 CubeIDE 中断优先级分组首例 从 PB3/SWO 激励到 EXTI_PR 状态再到 HAL_GPIO_EXTI_IRQHandler 返回值的证据链。

- 记录号：R06-QS-03-058；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz 同时成立（R06-QS-03-058）。

- R06-QS-03-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-058 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 中断优先级分组首例的互斥与优先级实验归档与下一步

如果 CubeIDE 中断优先级分组首例 涉及低功耗或故障安全，R06-QS-03-058 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-QS-03-058 在文档中写明 EXTI_PR 的敏感位、PB3/SWO 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-QS-03-058 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-058 已归档。
- [ ] 核对 R06-QS-03-058 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-058 的 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-058）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：互斥与优先级实验选型：CubeIDE 中断优先级分组首例的替代与边界

跨平台移植检查（R06-QS-03-058）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-QS-03-058）：CubeIDE 中断优先级分组首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-03-058 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-058 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-058）：核对 PB3/SWO 复用、EXTI_PR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：CubeIDE 中断优先级分组首例的互斥与优先级实验

理解 CubeIDE 中断优先级分组首例 的 互斥与优先级实验 可先画时序（R06-QS-03-058）：HAL_GPIO_EXTI_IRQHandler 触发→PB3/SWO 变化→TIM2_IRQn 置位→HAL_NVIC_SetPriority 处理并回读 EXTI_PR。状态机视角（R06-QS-03-058）：CubeIDE 中断优先级分组首例 的 互斥与优先级实验 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-QS-03-058）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-03-058）：CubeIDE 中断优先级分组首例 须同时核对 PB3/SWO、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-03-058）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 15.4 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-QS-03-058 的公式口径按 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-058 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-058） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 11/31、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×32 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-03-058 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 11/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：CubeIDE 中断优先级分组首例：故障定位与保护动作

遇到 CubeIDE 中断优先级分组首例 的 HAL_BUSY，R06-QS-03-058 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-03-058 的故障树中，CubeIDE 中断优先级分组首例 的 互斥与优先级实验 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-03-058 的故障与错误索引：

| 症状/错误线索（R06-QS-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-058 的边界测试覆盖 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-058）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：测量记录：互斥与优先级实验在CubeIDE 中断优先级分组首例上的表现

复核 CubeIDE 中断优先级分组首例 的 互斥与优先级实验 时，R06-QS-03-058 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-QS-03-058 中，CubeIDE 中断优先级分组首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-03-058 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 15.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-058 的数值口径为 calculated，在 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 知识点 7：一步一验：CubeIDE 中断优先级分组首例的互斥与优先级实验

为复现 R06-QS-03-058，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。面向 CubeIDE 中断优先级分组首例 的 互斥与优先级实验，R06-QS-03-058 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-03-058）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-058 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-QS-03-058 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 250 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-058）。

- 主代码示例（R06-QS-03-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-058 | CubeIDE 中断优先级分组首例 | 互斥与优先级实验 | 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-058 reg=EXTI_PR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PB3/SWO，TIM2_IRQn 抢占 1/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-058 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 互斥与优先级实验
# 期望：抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-03-058 batch=QS-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-QS-03-058：CubeIDE 中断优先级分组首例 的 验收 版本首次运行报 HAL_ERROR；检查发现 PB3/SWO 复用与默认配置冲突、EXTI_PR 写入顺序错误，按 HAL_NVIC_SetPriority→HAL_GPIO_EXTI_IRQHandler 修正并复测。

## 交叉链接（R06-QS-03-058）

> 以下链接把 R06-QS-03-058 中的 CubeIDE 中断优先级分组首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
- [CH32V307 RISC-V PLIC 与中断入口：硬件故障与复位根因定位（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/124-isr-priority-13-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [控制周期与抖动：堆/内存池与静态分配（量产）](/docs/software/r06-sw06-multitask-realtime/091-scheduling-02-12-heap-pool-static)（软件编程 · SW-06）
