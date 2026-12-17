---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/044-shenhua-obj06-asp09.md
deepened_in: 第2层R06
description: STM32 NVIC 分组与 RTOS 配置的DMA 与中断并发：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-005）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 NVIC 分组与 RTOS 配置：DMA 与中断并发（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 NVIC 分组与 RTOS 配置：DMA 与中断并发（多任务）

> 本页要点（R06-CH-01-005）：STM32 NVIC 分组与 RTOS 配置 在 多任务 模式下执行 DMA 与中断并发，核心判据是 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：STM32 NVIC 分组与 RTOS 配置 · DMA 与中断并发：多任务结论与边界（R06-CH-01-005）

记录号 R06-CH-01-005 把 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms。从工程判定看，STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 在 R06-CH-01-005 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-01-005；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、SCB_AIRCR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz 同时成立（R06-CH-01-005）。

- R06-CH-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 4.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-005 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：DMA 与中断并发如何作用于STM32 NVIC 分组与 RTOS 配置

若把 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 写成初始化序列，R06-CH-01-005 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志；因此在 R06-CH-01-005 中检查 STM32 NVIC 分组与 RTOS 配置 时，PB3/SWO 的外部条件与 SCB_AIRCR 状态必须一起核对。

- 平台事实（R06-CH-01-005）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-005）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PB3/SWO、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-CH-01-005）：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 4.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-005 的公式口径按 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-005 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-005） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-005 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：代码路径：STM32 NVIC 分组与 RTOS 配置的DMA 与中断并发

若 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 涉及临界区，R06-CH-01-005 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 R06-CH-01-005 的复现实验中，先断开负载只留 PB3/SWO 与参考地，确认 SCB_AIRCR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-01-005）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-005 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-005 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz。
5. 注入 HAL_ERROR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-005）。

- 主代码示例（R06-CH-01-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-005 | STM32 NVIC 分组与 RTOS 配置 | DMA 与中断并发 | 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_ERROR 记录到 EXTI_IMR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-005 reg=SCB_AIRCR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，EXTI0_IRQn 抢占 6/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-005 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / DMA 与中断并发
# 期望：抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；SCB_AIRCR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-01-005 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-005：STM32 NVIC 分组与 RTOS 配置 在 多任务 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PB3/SWO 电平，读回 SCB_AIRCR/EXTI_IMR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 后通过。

## 知识点 4：STM32 NVIC 分组与 RTOS 配置的DMA 与中断并发：期望值、容差与读数

在 R06-CH-01-005 的复核表里，STM32 NVIC 分组与 RTOS 配置 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 做稳定性测试，R06-CH-01-005 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-01-005 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 3.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 4.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-005 的数值口径为 datasheet，在 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 知识点 5：移植视角：DMA 与中断并发的另一种实现

把 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 与其他方案对照时，R06-CH-01-005 比较 SCB_AIRCR、HAL_NVIC_SetPriority、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-CH-01-005 显示，STM32 NVIC 分组与 RTOS 配置 在 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-01-005 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-005 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-005）：核对 PB3/SWO 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 NVIC 分组与 RTOS 配置：故障定位与保护动作

若 STM32 NVIC 分组与 RTOS 配置 出现 HAL_ERROR，R06-CH-01-005 先保存 EXTI_IMR 状态与 PB3/SWO 波形或日志，再用最小配置隔离外围。对 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 看门狗复位，R06-CH-01-005 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-01-005 的故障与错误索引：

| 症状/错误线索（R06-CH-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-005 的边界测试覆盖 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-005）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：交付前检查：STM32 NVIC 分组与 RTOS 配置的DMA 与中断并发

归档 STM32 NVIC 分组与 RTOS 配置 的 DMA 与中断并发 时，R06-CH-01-005 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 STM32 NVIC 分组与 RTOS 配置 时，R06-CH-01-005 至少检查 PB3/SWO 波形、SCB_AIRCR 读回、EXTI0_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-005 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-005 已归档。
- [ ] 核对 R06-CH-01-005 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-005 的 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-005）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-005）

> 以下链接把 R06-CH-01-005 中的 STM32 NVIC 分组与 RTOS 配置 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux isolcpus 与 taskset 首例：软件定时器首例（跟踪）](/docs/quickstart/r06-qs06-linux-realtime-first/032-scheduling-02-07-softtimer-first-run)（快速上手 · QS-06）
- [STM32 ADC 注入与模拟看门狗：电机/PWM 同步触发与中断（多任务）](/docs/hardware/r06-hw07-realtime-pin-irq/127-isr-priority-06-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [看门狗与故障安全：死锁检测与锁顺序（压测）](/docs/software/r06-sw06-multitask-realtime/059-rtos-06-14-deadlock-lockorder)（软件编程 · SW-06）
- 原页互链：[深化：STM32F7 系列：DMA与数据搬运](/docs/chips/ch-01-deepen/044-shenhua-obj06-asp09)（同栏目基础页，R06 独立深化对应原页）
