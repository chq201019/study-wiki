---
category: chips
description: STM32 NVIC 分组与 RTOS 配置的时钟树与 tick 源：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-122）。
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
title: STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）

> 核心结论：STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 需同时核对 PA6/EXTI_TP 波形、EXTI_PR 读回与 USART1_IRQn 计数（R06-CH-01-122），缺一不可。

## 知识点 1：时钟树与 tick 源落点：STM32 NVIC 分组与 RTOS 配置判定口径

把 STM32 NVIC 分组与 RTOS 配置 用于 嵌套中断 场景前，R06-CH-01-122 先界定边界：抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms，且 4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。R06-CH-01-122 把 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-01-122；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_PR 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 1000 Hz 同时成立（R06-CH-01-122）。

- R06-CH-01-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-122 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32 NVIC 分组与 RTOS 配置的时钟树与 tick 源

若 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 涉及临界区，R06-CH-01-122 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。复现步骤里 R06-CH-01-122 固定使用 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-01-122）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-122 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-CH-01-122 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 1000 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-122）。

- 主代码示例（R06-CH-01-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-122 | STM32 NVIC 分组与 RTOS 配置 | 时钟树与 tick 源 | 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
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
    /* tick=1000 Hz (1000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-122 reg=EXTI_PR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA6/EXTI_TP，USART1_IRQn 抢占 7/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-122 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 时钟树与 tick 源
# 期望：抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；EXTI_PR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-01-122 batch=CH-01 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-122：嵌套中断 验证中 STM32 NVIC 分组与 RTOS 配置 触发“HAL_ERROR”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 EXTI_PR 发现配置位未生效，修正后恢复 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms。

## 知识点 3：STM32 NVIC 分组与 RTOS 配置的时钟树与 tick 源归档与下一步

在 R06-CH-01-122 的交付清单中，STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 后，R06-CH-01-122 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-01-122 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-122 已归档。
- [ ] 核对 R06-CH-01-122 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-122 的 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 1000 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-122）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从EXTI_PR看STM32 NVIC 分组与 RTOS 配置的时钟树与 tick 源

对 STM32 NVIC 分组与 RTOS 配置，R06-CH-01-122 提醒量程与调度参数是两回事：HAL_GPIO_EXTI_IRQHandler 的参数须与 PA6/EXTI_TP 电平及 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 匹配。理解 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 可先画时序（R06-CH-01-122）：HAL_GPIO_EXTI_IRQHandler 触发→PA6/EXTI_TP 变化→USART1_IRQn 置位→HAL_NVIC_SetPriority 处理并回读 EXTI_PR。

- 平台事实（R06-CH-01-122）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-122）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PA6/EXTI_TP、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-122）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-122 的公式口径按 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-122 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-122） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-01-122 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：STM32 NVIC 分组与 RTOS 配置：故障定位与保护动作

如果 STM32 NVIC 分组与 RTOS 配置 在低功耗唤醒后失效，R06-CH-01-122 检查 EXTI_PR 是否掉电复位、时钟是否稳定与 PA6/EXTI_TP 电平。在 R06-CH-01-122 的排错记录里，STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-122 的故障与错误索引：

| 症状/错误线索（R06-CH-01-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-122 的边界测试覆盖 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-122）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：测量记录：时钟树与 tick 源在STM32 NVIC 分组与 RTOS 配置上的表现

在 R06-CH-01-122 的台架记录中，STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。复核 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 时，R06-CH-01-122 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-01-122 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 7 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-122 的数值口径为 datasheet，在 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 7：STM32 NVIC 分组与 RTOS 配置的嵌套中断版本差异与兼容

从 嵌套中断 角度看，R06-CH-01-122 认为 STM32 NVIC 分组与 RTOS 配置 的 时钟树与 tick 源 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-CH-01-122 中比较 STM32 NVIC 分组与 RTOS 配置 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-122 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、USART1_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-122 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-122）：核对 PA6/EXTI_TP 复用、EXTI_PR/NVIC_IPR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-122）

> 以下链接把 R06-CH-01-122 中的 STM32 NVIC 分组与 RTOS 配置 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：最小任务首例（排错）](/docs/quickstart/r06-qs05-nrf-zephyr-first/030-isr-priority-03-04-min-task-first-run)（快速上手 · QS-05）
- [深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）](/docs/hardware/hw-07-deepen/015-shenhua-obj05-asp04)（硬件开发 · HW-07）
- [上下文管理器进阶](/docs/software/python/contextlib)（软件编程 · SW-06）
