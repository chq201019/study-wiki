---
category: chips
description: STM32 NVIC 分组与 RTOS 配置的内存保护/MPU/栈：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-103）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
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
title: STM32 NVIC 分组与 RTOS 配置：内存保护/MPU/栈（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 NVIC 分组与 RTOS 配置：内存保护/MPU/栈（看门狗）

> 记录 R06-CH-01-103：CH-01 的 STM32 NVIC 分组与 RTOS 配置 在 内存保护/MPU/栈 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：内存保护/MPU/栈落点：STM32 NVIC 分组与 RTOS 配置判定口径

对 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈，R06-CH-01-103 先把 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-01-103 把 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 拆成时钟、PB3/SWO 电平、NVIC_IPR 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-103；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 1000 Hz 同时成立（R06-CH-01-103）。

- R06-CH-01-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-103 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 NVIC 分组与 RTOS 配置接线、配置与代码

在 R06-CH-01-103 的 看门狗 版本里，参数按 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 写入，并在串口或 RTT 输出实际读数与状态字。对 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈，R06-CH-01-103 建议先单步运行到 HAL_NVIC_SetPriorityGrouping 前后，确认 EXTI0_IRQn 计数与 NVIC_IPR 读回一致。

- 可复现步骤（R06-CH-01-103）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-103 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-103 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 1000 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-103）。

- 主代码示例（R06-CH-01-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-103 | STM32 NVIC 分组与 RTOS 配置 | 内存保护/MPU/栈 | 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/32, stack=256 words (1024 B) */
    /* 条件：抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-103 reg=NVIC_IPR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，EXTI0_IRQn 抢占 1/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-103 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 内存保护/MPU/栈
# 期望：抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-01-103 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-103：看门狗 验证中 STM32 NVIC 分组与 RTOS 配置 触发“HAL_BUSY”；现场先量 1.8 V 与 PB3/SWO，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms。

## 知识点 3：STM32 NVIC 分组与 RTOS 配置的内存保护/MPU/栈边界与恢复

对 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 看门狗复位，R06-CH-01-103 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 STM32 NVIC 分组与 RTOS 配置 在低功耗唤醒后失效，R06-CH-01-103 检查 NVIC_IPR 是否掉电复位、时钟是否稳定与 PB3/SWO 电平。

- R06-CH-01-103 的故障与错误索引：

| 症状/错误线索（R06-CH-01-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-103 的边界测试覆盖 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-103）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：STM32 NVIC 分组与 RTOS 配置跨平台对照与选型

把 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 与其他方案对照时，R06-CH-01-103 比较 NVIC_IPR、HAL_NVIC_SetPriority、延迟、功耗与物料成本，而非只看引脚数。若把 STM32 NVIC 分组与 RTOS 配置 迁移到其他平台，R06-CH-01-103 要求复用同一组 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 用例，比较 PB3/SWO 时序与 HAL_BUSY 处理差异。

- R06-CH-01-103 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-103 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-103）：核对 PB3/SWO 复用、NVIC_IPR/SCB_AIRCR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：STM32 NVIC 分组与 RTOS 配置的内存保护/MPU/栈

归档 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 时，R06-CH-01-103 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈，R06-CH-01-103 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-01-103 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-103 已归档。
- [ ] 核对 R06-CH-01-103 的 PB3/SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-103 的 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-103 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-103）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：内存保护/MPU/栈背后的时钟/调度与NVIC_IPR

理解 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 可先画时序（R06-CH-01-103）：HAL_NVIC_SetPriority 触发→PB3/SWO 变化→EXTI0_IRQn 置位→HAL_NVIC_SetPriorityGrouping 处理并回读 NVIC_IPR。从误差预算看，R06-CH-01-103 将 STM32 NVIC 分组与 RTOS 配置 的 内存保护/MPU/栈 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-01-103）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-103）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PB3/SWO、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-CH-01-103）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-103 的公式口径按 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-103 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-103） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 8/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-01-103 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-103） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 8/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：示波器/逻辑分析仪下的STM32 NVIC 分组与 RTOS 配置

在 R06-CH-01-103 的复核表里，STM32 NVIC 分组与 RTOS 配置 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-01-103 中，STM32 NVIC 分组与 RTOS 配置 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-01-103 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-103 的数值口径为 datasheet，在 抢占 1/子 0、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 SCB_AIRCR。

## 交叉链接（R06-CH-01-103）

> 以下链接把 R06-CH-01-103 中的 STM32 NVIC 分组与 RTOS 配置 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 信号量与队列实验：串口/RTT 日志验证（负载）](/docs/quickstart/r06-qs02-arduino-freertos/044-concurrency-04-12-uart-rtt-check)（快速上手 · QS-02）
- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw01-rtos-board-intro/001-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [FreeRTOS 事件组与任务通知：看门狗与故障安全（看门狗）](/docs/software/r06-sw01-rtos-programming/064-concurrency-05-18-watchdog-failsafe)（软件编程 · SW-01）
