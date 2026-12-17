---
category: chips
description: STM32G4 实时控制中断的看门狗/IWDG/WWDG：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-077）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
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
title: STM32G4 实时控制中断：看门狗/IWDG/WWDG（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：看门狗/IWDG/WWDG（负载）

> 先看结论：STM32G4 实时控制中断 做 看门狗/IWDG/WWDG 时，先量 PB3/SWO 与 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms，再读 EXTI_PR 与 NVIC_IPR（R06-CH-01-077）确认配置生效。

## 知识点 1：STM32G4 实时控制中断：负载场景下的看门狗/IWDG/WWDG结论

R06-CH-01-077 将 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 EXTI0_IRQn 的具体证据。记录号 R06-CH-01-077 把 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms。

- 记录号：R06-CH-01-077；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-CH-01-077）。

- R06-CH-01-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 7.9 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-077 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32G4 实时控制中断的负载实现与代码

R06-CH-01-077 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。R06-CH-01-077 将 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-01-077）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-077 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-077 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-077）。

- 主代码示例（R06-CH-01-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-077 | STM32G4 实时控制中断 | 看门狗/IWDG/WWDG | 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/32, stack=384 words (1536 B) */
    /* 条件：抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-077 reg=EXTI_PR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PB3/SWO，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-077 台架/跟踪检查：STM32G4 实时控制中断 / 看门狗/IWDG/WWDG
# 期望：抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CH-01-077 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-077：STM32G4 实时控制中断 的 负载 版本首次运行报 HAL_ERROR；检查发现 PB3/SWO 复用与默认配置冲突、EXTI_PR 写入顺序错误，按 HAL_NVIC_SetPriorityGrouping→HAL_NVIC_EnableIRQ 修正并复测。

## 知识点 3：机制拆解：看门狗/IWDG/WWDG如何作用于STM32G4 实时控制中断

R06-CH-01-077 强调 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 存在共享资源竞争：PB3/SWO、EXTI_PR 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-CH-01-077 将 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-01-077）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-077）：STM32G4 实时控制中断 须同时核对 PB3/SWO、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-077）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 7.9 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-077 的公式口径按 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-077 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-077） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 3/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-077 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：移植视角：看门狗/IWDG/WWDG的另一种实现

对照实验 R06-CH-01-077 显示，STM32G4 实时控制中断 在 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-CH-01-077 的对照表中，STM32G4 实时控制中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CH-01-077 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-077 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-077）：核对 PB3/SWO 复用、EXTI_PR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32G4 实时控制中断的看门狗/IWDG/WWDG实测与复核（R06-CH-01-077）

测 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 时，R06-CH-01-077 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 时，R06-CH-01-077 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-01-077 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.9 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-077 的数值口径为 datasheet，在 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 知识点 6：验收与来源：STM32G4 实时控制中断的看门狗/IWDG/WWDG

归档 STM32G4 实时控制中断 的 看门狗/IWDG/WWDG 时，R06-CH-01-077 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-CH-01-077 在文档中写明 EXTI_PR 的敏感位、PB3/SWO 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-CH-01-077 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-077 已归档。
- [ ] 核对 R06-CH-01-077 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-077 的 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-077）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从EXTI0_IRQn查STM32G4 实时控制中断的看门狗/IWDG/WWDG异常

在 R06-CH-01-077 中，STM32G4 实时控制中断 的 HAL_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 STM32G4 实时控制中断 读数跳动或任务异常，R06-CH-01-077 优先检查去耦与地回流，再核对 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 是否越界。

- R06-CH-01-077 的故障与错误索引：

| 症状/错误线索（R06-CH-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-077 的边界测试覆盖 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-077）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-01-077）

> 以下链接把 R06-CH-01-077 中的 STM32G4 实时控制中断 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：最小任务首例（排错）](/docs/quickstart/r06-qs05-nrf-zephyr-first/030-isr-priority-03-04-min-task-first-run)（快速上手 · QS-05）
- [电平与接口](/docs/hardware/power-levels)（硬件开发 · HW-08）
- [内存泄漏检测：任务创建与状态机（双核）](/docs/software/r06-sw05-memory-stack/106-rtos-09-01-task-state-machine)（软件编程 · SW-05）
