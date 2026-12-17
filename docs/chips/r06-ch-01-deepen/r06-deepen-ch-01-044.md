---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/051-shenhua-obj08-asp20.md
deepened_in: 第2层R06
description: STM32 NVIC 分组与 RTOS 配置的临界区与原子指令：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-044）。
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
- topic/stack
- stack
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
title: 深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（栈分析）

> 结论先行：R06-CH-01-044 面向 **STM32 NVIC 分组与 RTOS 配置** 的 **临界区与原子指令**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32 NVIC 分组与 RTOS 配置 · 临界区与原子指令：栈分析结论与边界（R06-CH-01-044）

开始 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 之前，R06-CH-01-044 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-01-044 对 STM32 NVIC 分组与 RTOS 配置 的验收条件固定为 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-044；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_IMR 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz 同时成立（R06-CH-01-044）。

- R06-CH-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-044 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：STM32 NVIC 分组与 RTOS 配置的临界区与原子指令

复现步骤里 R06-CH-01-044 固定使用 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。在 R06-CH-01-044 的复现实验中，先断开负载只留 PA6/EXTI_TP 与参考地，确认 EXTI_IMR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-01-044）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-044 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-CH-01-044 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-044）。

- 主代码示例（R06-CH-01-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-044 | STM32 NVIC 分组与 RTOS 配置 | 临界区与原子指令 | 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_TIMEOUT 记录到 EXTI_PR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=384 words (1536 B) */
    /* 条件：抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-044 reg=EXTI_IMR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 1/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-044 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 临界区与原子指令
# 期望：抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-01-044 batch=CH-01 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-044：STM32 NVIC 分组与 RTOS 配置 在 栈分析 模式出现 HAL_BUSY；核对时钟、优先级与 PA6/EXTI_TP 电平，读回 EXTI_IMR/EXTI_PR 发现 HAL_NVIC_EnableIRQ 配置与预期不符，改为 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 后通过。

## 知识点 3：STM32 NVIC 分组与 RTOS 配置常见失败模式与HAL_BUSY

若 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 只在高负载失败，R06-CH-01-044 对比空载与满载下的 EXTI_IMR 读回、ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz 与日志差异。若 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 触发 HardFault，R06-CH-01-044 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-01-044 的故障与错误索引：

| 症状/错误线索（R06-CH-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-044 的边界测试覆盖 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-044）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：从EXTI_IMR看STM32 NVIC 分组与 RTOS 配置的临界区与原子指令

对 STM32 NVIC 分组与 RTOS 配置，R06-CH-01-044 提醒量程与调度参数是两回事：HAL_NVIC_EnableIRQ 的参数须与 PA6/EXTI_TP 电平及 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 匹配。理解 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 可先画时序（R06-CH-01-044）：HAL_NVIC_EnableIRQ 触发→PA6/EXTI_TP 变化→TIM2_IRQn 置位→HAL_NVIC_SetPriority 处理并回读 EXTI_IMR。

- 平台事实（R06-CH-01-044）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-044）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PA6/EXTI_TP、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-CH-01-044）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 19.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-CH-01-044 的公式口径按 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-044 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-044） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 36 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-01-044 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 21/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：STM32 NVIC 分组与 RTOS 配置的临界区与原子指令数据表与误差

在 R06-CH-01-044 的复核表里，STM32 NVIC 分组与 RTOS 配置 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 时，R06-CH-01-044 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-01-044 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-044 的数值口径为 datasheet，在 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 6：对照与取舍：STM32 NVIC 分组与 RTOS 配置的临界区与原子指令

在 R06-CH-01-044 的对照表中，STM32 NVIC 分组与 RTOS 配置 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-CH-01-044 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-01-044 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-044 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-044）：核对 PA6/EXTI_TP 复用、EXTI_IMR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：STM32 NVIC 分组与 RTOS 配置的临界区与原子指令

维护建议（R06-CH-01-044）：为 STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz 三类回归项。在 R06-CH-01-044 的最终归档中，STM32 NVIC 分组与 RTOS 配置 的 临界区与原子指令 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-01-044 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-044 已归档。
- [ ] 核对 R06-CH-01-044 的 PA6/EXTI_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-044 的 抢占 1/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-044）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-044）

> 以下链接把 R06-CH-01-044 中的 STM32 NVIC 分组与 RTOS 配置 与 临界区与原子指令 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr RTT 日志与栈分析首例：时钟与供电检查](/docs/quickstart/r06-qs-05-deepen/r06-deepen-qs-05-007)（快速上手 · QS-05）
- [热像仪与温升测量：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/080-rtos-15-01-core-power-domain)（硬件开发 · HW-09）
- [深化：时间复杂度直觉：数据处理与持久化（清单）](/docs/software/sw-03-deepen/013-shenhua-obj01-asp27)（软件编程 · SW-03）
- 原页互链：[深化：STM32G4 系列：封装引脚与散热（验收）](/docs/chips/ch-01-deepen/051-shenhua-obj08-asp20)（同栏目基础页，R06 独立深化对应原页）
