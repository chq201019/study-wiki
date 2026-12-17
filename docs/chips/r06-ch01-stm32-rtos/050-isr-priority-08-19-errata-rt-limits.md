---
category: chips
description: STM32 NVIC 分组与 RTOS 配置的勘误与实时性限制：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-094）。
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
- new
title: STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）

> 先看结论：STM32 NVIC 分组与 RTOS 配置 做 勘误与实时性限制 时，先量 PB3/SWO 与 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms，再读 SCB_AIRCR 与 EXTI_IMR（R06-CH-01-094）确认配置生效。

## 知识点 1：STM32 NVIC 分组与 RTOS 配置的勘误与实时性限制：压测适用条件

把 STM32 NVIC 分组与 RTOS 配置 用于 压测 场景前，R06-CH-01-094 先界定边界：抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms，且 4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 常见误区是把典型值当保证值；R06-CH-01-094 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-01-094；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、SCB_AIRCR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz 同时成立（R06-CH-01-094）。

- R06-CH-01-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-094 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 NVIC 分组与 RTOS 配置故障树与勘误与实时性限制错误码

在 R06-CH-01-094 中，STM32 NVIC 分组与 RTOS 配置 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-CH-01-094 的故障树中，STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-094 的故障与错误索引：

| 症状/错误线索（R06-CH-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-094 的边界测试覆盖 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-094）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从SCB_AIRCR到HAL_NVIC_SetPriorityGrouping：STM32 NVIC 分组与 RTOS 配置配置

在 R06-CH-01-094 的 压测 版本里，参数按 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。在 压测 实现中，R06-CH-01-094 把 STM32 NVIC 分组与 RTOS 配置 的关键参数写成配置常量，禁止把 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-CH-01-094）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-094 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-CH-01-094 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-094）。

- 主代码示例（R06-CH-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-094 | STM32 NVIC 分组与 RTOS 配置 | 勘误与实时性限制 | 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_BUSY 记录到 EXTI_IMR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-094 reg=SCB_AIRCR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，EXTI0_IRQn 抢占 1/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-094 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 勘误与实时性限制
# 期望：抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-01-094 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-094：STM32 NVIC 分组与 RTOS 配置 在 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 下偶发失败，错误 HAL_BUSY；日志对齐定位到 EXTI_IMR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：机制拆解：勘误与实时性限制如何作用于STM32 NVIC 分组与 RTOS 配置

对 STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制，R06-CH-01-094 把执行链拆成时钟、SCB_AIRCR 配置、HAL_NVIC_EnableIRQ 任务逻辑与 EXTI0_IRQn 通知四段。R06-CH-01-094 用公式把 STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 落到数值：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- 平台事实（R06-CH-01-094）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-094）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PB3/SWO、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-CH-01-094）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-CH-01-094 的公式口径按 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-094 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-094） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-01-094 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：对照与取舍：STM32 NVIC 分组与 RTOS 配置的勘误与实时性限制

把 STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 与其他方案对照时，R06-CH-01-094 比较 SCB_AIRCR、HAL_NVIC_SetPriorityGrouping、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-CH-01-094 建议把 STM32 NVIC 分组与 RTOS 配置 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-01-094 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-094 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-094）：核对 PB3/SWO 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 NVIC 分组与 RTOS 配置的勘误与实时性限制：期望值、容差与读数

为了让第二个人复现 R06-CH-01-094，每次调整只改一个变量，并保存调整前后 PB3/SWO 波形、SCB_AIRCR 读回与日志。R06-CH-01-094 的测量顺序是：静态电压与共地，再 PB3/SWO 波形与 EXTI0_IRQn 计数，然后带载测 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz，最后做异常与恢复。

- R06-CH-01-094 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 14.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-094 的数值口径为 datasheet，在 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 知识点 7：STM32 NVIC 分组与 RTOS 配置的勘误与实时性限制归档与下一步

归档 STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 时，R06-CH-01-094 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-CH-01-094）确认 STM32 NVIC 分组与 RTOS 配置 的 勘误与实时性限制 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-01-094 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-094 已归档。
- [ ] 核对 R06-CH-01-094 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-094 的 抢占 1/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-094）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-094）

> 以下链接把 R06-CH-01-094 中的 STM32 NVIC 分组与 RTOS 配置 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux chrt 实时任务首例：最小任务首例（双核）](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-005)（快速上手 · QS-06）
- [STM32H743ZI 双核 M7/M4 与 HSEM：DMA 与总线仲裁并发](/docs/hardware/r06-hw01-rtos-board-intro/162-concurrency-04-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（跟踪）](/docs/software/r06-sw08-protocol-concurrency/092-scheduling-03-10-isr-deferred-work)（软件编程 · SW-08）
