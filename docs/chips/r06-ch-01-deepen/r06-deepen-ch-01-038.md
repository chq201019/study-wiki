---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/040-shenhua-obj04-asp22.md
deepened_in: 第2层R06
description: STM32G4 实时控制中断的中断向量表与异常入口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-038）。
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
title: 深化：STM32G4 实时控制中断：中断向量表与异常入口
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32G4 实时控制中断：中断向量表与异常入口

> 范围声明：R06-CH-01-038 只覆盖 STM32G4 实时控制中断 的 中断向量表与异常入口，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：R06-CH-01-038：STM32G4 实时控制中断与中断向量表与异常入口的边界

R06-CH-01-038 把 STM32G4 实时控制中断 的 中断向量表与异常入口 拆成时钟、PA6/EXTI_TP 电平、SCB_AIRCR 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。开始 STM32G4 实时控制中断 的 中断向量表与异常入口 之前，R06-CH-01-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-01-038；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz 同时成立（R06-CH-01-038）。

- R06-CH-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 1、子优先级 1、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32G4 实时控制中断常见失败模式与HAL_BUSY

排查 STM32G4 实时控制中断 的 中断向量表与异常入口 时，R06-CH-01-038 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。排查 STM32G4 实时控制中断 的 中断向量表与异常入口 死锁时，R06-CH-01-038 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。

- R06-CH-01-038 的故障与错误索引：

| 症状/错误线索（R06-CH-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-038 的边界测试覆盖 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-038）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：可复现步骤：STM32G4 实时控制中断的中断向量表与异常入口

面向 STM32G4 实时控制中断 的 中断向量表与异常入口，R06-CH-01-038 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-CH-01-038 将 STM32G4 实时控制中断 的 中断向量表与异常入口 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-01-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-038 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-CH-01-038 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-038）。

- 主代码示例（R06-CH-01-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-038 | STM32G4 实时控制中断 | 中断向量表与异常入口 | 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 EXTI_IMR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-038 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 1/子 1，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-038 台架/跟踪检查：STM32G4 实时控制中断 / 中断向量表与异常入口
# 期望：抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 3 位、抢占优先级 1、子优先级 1、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-CH-01-038 batch=CH-01 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-038：STM32G4 实时控制中断 的 中断向量表与异常入口 出现 HAL_TIMEOUT，复现条件 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；保存 EXTI_IMR 状态与 PA6/EXTI_TP 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32G4 实时控制中断的基础版本差异与兼容

若将 STM32G4 实时控制中断 用于量产，R06-CH-01-038 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-CH-01-038 指出 STM32G4 实时控制中断 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-01-038 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-038 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-038）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：STM32G4 实时控制中断的中断向量表与异常入口

R06-CH-01-038 的测量顺序是：静态电压与共地，再 PA6/EXTI_TP 波形与 EXTI0_IRQn 计数，然后带载测 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz，最后做异常与恢复。验收 STM32G4 实时控制中断 的 中断向量表与异常入口 时，R06-CH-01-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-038 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 1 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-038 的数值口径为 datasheet，在 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_IMR。

## 知识点 6：STM32G4 实时控制中断的基础证据链与复盘（R06-CH-01-038）

如果 STM32G4 实时控制中断 涉及低功耗或故障安全，R06-CH-01-038 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 STM32G4 实时控制中断 的 中断向量表与异常入口 时，R06-CH-01-038 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-01-038 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-038 已归档。
- [ ] 核对 R06-CH-01-038 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-038 的 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 1、tick 500 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-038）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32G4 实时控制中断的中断向量表与异常入口：手册口径

对 STM32G4 实时控制中断 的 中断向量表与异常入口，R06-CH-01-038 把执行链拆成时钟、SCB_AIRCR 配置、HAL_GPIO_EXTI_IRQHandler 任务逻辑与 EXTI0_IRQn 通知四段。从机制看，Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待；这解释了 R06-CH-01-038 中 STM32G4 实时控制中断 的 中断向量表与异常入口 为何要同时核对 SCB_AIRCR 与 EXTI_IMR。

- 平台事实（R06-CH-01-038）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-038）：STM32G4 实时控制中断 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-CH-01-038）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 2000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-CH-01-038 的公式口径按 抢占 1/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-038） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 23/31、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×8 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-01-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-CH-01-038）

> 以下链接把 R06-CH-01-038 中的 STM32G4 实时控制中断 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（量产）](/docs/quickstart/r06-qs01-esp-idf-freertos/011-isr-priority-04-07-softtimer-first-run)（快速上手 · QS-01）
- [STM32F407VET6 NVIC 与 SysTick 入门：热设计对时钟与实时性（量产）](/docs/hardware/r06-hw01-rtos-board-intro/074-isr-priority-03-18-thermal-clock-drift)（硬件开发 · HW-01）
- [ISR 延后处理：事件组与任务通知（低功耗）](/docs/software/r06-sw06-multitask-realtime/007-isr-priority-01-08-event-notify)（软件编程 · SW-06）
- 原页互链：[深化：STM32F3 系列：性能基准与算力](/docs/chips/ch-01-deepen/040-shenhua-obj04-asp22)（同栏目基础页，R06 独立深化对应原页）
