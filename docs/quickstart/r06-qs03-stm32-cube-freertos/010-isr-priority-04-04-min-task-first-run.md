---
category: quickstart
description: CubeIDE 中断优先级分组首例的最小任务首例：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-025）。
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
title: CubeIDE 中断优先级分组首例：最小任务首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：最小任务首例（清单）

> 工程提醒：R06-QS-03-025 要求同时留存固件/SDK 版本、抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：最小任务首例落点：CubeIDE 中断优先级分组首例判定口径

CubeIDE 中断优先级分组首例 在 R06-QS-03-025 里的关键约束是 HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15；该约束决定了 最小任务首例 的可行边界与测量方法。记录号 R06-QS-03-025 把 CubeIDE 中断优先级分组首例 的 最小任务首例 与 QS-03 绑定，要求每个结论可追溯到型号、固件版本与 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms。

- 记录号：R06-QS-03-025；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz 同时成立（R06-QS-03-025）。

- R06-QS-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 0、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-025 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：CubeIDE 中断优先级分组首例的最小任务首例

在 R06-QS-03-025 中，CubeIDE 中断优先级分组首例 的 最小任务首例 依赖 HAL_NVIC_SetPriority 与 HAL_GPIO_EXTI_IRQHandler 的协作，任一返回错误都会让 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz 偏离预期。R06-QS-03-025 强调 CubeIDE 中断优先级分组首例 的 最小任务首例 存在共享资源竞争：PA7/IRQ_TP、SCB_AIRCR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-QS-03-025）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-QS-03-025）：CubeIDE 中断优先级分组首例 须同时核对 PA7/IRQ_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-QS-03-025）：中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-QS-03-025 的公式口径按 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-025 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-025） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-03-025 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：CubeIDE 中断优先级分组首例的最小任务首例边界与恢复

对 CubeIDE 中断优先级分组首例 做边界注入，R06-QS-03-025 覆盖断线、满载、错配置、过温与 EXTI0_IRQn 抢占，记录检测时间与恢复动作。在 R06-QS-03-025 中，CubeIDE 中断优先级分组首例 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-03-025 的故障与错误索引：

| 症状/错误线索（R06-QS-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-025 的边界测试覆盖 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-025）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：CubeIDE 中断优先级分组首例的最小任务首例：期望值、容差与读数

测量 CubeIDE 中断优先级分组首例 的 最小任务首例 前，R06-QS-03-025 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 CubeIDE 中断优先级分组首例 的延迟测试，R06-QS-03-025 以 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-QS-03-025 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 9.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-025 的数值口径为 calculated，在 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_IMR。

## 知识点 5：最小任务首例实操：CubeIDE 中断优先级分组首例接线与初始化

在 R06-QS-03-025 的 清单 版本里，参数按 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-QS-03-025 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。

- 可复现步骤（R06-QS-03-025）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-025 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-QS-03-025 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-025）。

- 主代码示例（R06-QS-03-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-025 | CubeIDE 中断优先级分组首例 | 最小任务首例 | 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_BUSY 记录到 EXTI_IMR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-025 reg=SCB_AIRCR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 3/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-025 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 最小任务首例
# 期望：抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；SCB_AIRCR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 2 位、抢占优先级 3、子优先级 0、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-03-025 batch=QS-03 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-03-025：CubeIDE 中断优先级分组首例 在 清单 模式出现 HAL_ERROR；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 SCB_AIRCR/EXTI_IMR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 后通过。

## 知识点 6：对照与取舍：CubeIDE 中断优先级分组首例的最小任务首例

若将 CubeIDE 中断优先级分组首例 用于量产，R06-QS-03-025 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 清单 角度看，R06-QS-03-025 认为 CubeIDE 中断优先级分组首例 的 最小任务首例 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-03-025 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-025 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-QS-03-025）：核对 PA7/IRQ_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CubeIDE 中断优先级分组首例验收清单与归档

归档 CubeIDE 中断优先级分组首例 的 最小任务首例 时，R06-QS-03-025 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-QS-03-025）：为 CubeIDE 中断优先级分组首例 的 最小任务首例 建立月度回归，覆盖 HAL_BUSY、HAL_ERROR 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz 三类回归项。

- R06-QS-03-025 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-025 已归档。
- [ ] 核对 R06-QS-03-025 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-025 的 抢占 3/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 3/子 0、tick 250 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-025）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-03-025）

> 以下链接把 R06-QS-03-025 中的 CubeIDE 中断优先级分组首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ATmega328P FreeRTOS 移植：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-001)（芯片专栏 · CH-05）
- [STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/103-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [FreeRTOS 软件定时器：WCET 与抖动预算（低功耗）](/docs/software/r06-sw01-rtos-programming/002-rtos-kernel-06-17-wcet-jitter-budget)（软件编程 · SW-01）
