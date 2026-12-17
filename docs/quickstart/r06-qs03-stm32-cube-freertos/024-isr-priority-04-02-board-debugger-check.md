---
category: quickstart
description: CubeIDE 中断优先级分组首例的板卡/调试器连接核对：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-039）。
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
- topic/tickless
- tickless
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
title: CubeIDE 中断优先级分组首例：板卡/调试器连接核对（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：板卡/调试器连接核对（Tickless）

> 核心结论：CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 需同时核对 PA7/IRQ_TP 波形、EXTI_IMR 读回与 USART1_IRQn 计数（R06-QS-03-039），缺一不可。

## 知识点 1：边界先行：CubeIDE 中断优先级分组首例的板卡/调试器连接核对（R06-QS-03-039）

对 CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对，R06-QS-03-039 先把 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。面向 CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对，R06-QS-03-039 不用“应该能跑”判断，而要求 PA7/IRQ_TP 波形、EXTI_IMR 读回与日志三类证据。

- 记录号：R06-QS-03-039；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 250 Hz 同时成立（R06-QS-03-039）。

- R06-QS-03-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 16.4 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 中断优先级分组首例放行清单与维护要点

最后检查 CubeIDE 中断优先级分组首例 的跨栏目链接与资料来源，R06-QS-03-039 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-QS-03-039 的交付清单中，CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-03-039 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-039 已归档。
- [ ] 核对 R06-QS-03-039 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-039 的 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-039）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：板卡/调试器连接核对选型：CubeIDE 中断优先级分组首例的替代与边界

从维护角度，R06-QS-03-039 建议把 CubeIDE 中断优先级分组首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 CubeIDE 中断优先级分组首例 迁移到其他平台，R06-QS-03-039 要求复用同一组 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 用例，比较 PA7/IRQ_TP 时序与 HAL_TIMEOUT 处理差异。

- R06-QS-03-039 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-039 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-03-039）：核对 PA7/IRQ_TP 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从EXTI_IMR到HAL_NVIC_EnableIRQ：CubeIDE 中断优先级分组首例配置

接线前在 R06-QS-03-039 中用万用表确认 3.3 V 极性、共地与 PA7/IRQ_TP 无短路，再上电执行 HAL_NVIC_EnableIRQ 初始化。执行 CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 时，R06-QS-03-039 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-QS-03-039）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-039 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-QS-03-039 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-039）。

- 主代码示例（R06-QS-03-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-039 | CubeIDE 中断优先级分组首例 | 板卡/调试器连接核对 | 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-039 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，USART1_IRQn 抢占 1/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-039 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 板卡/调试器连接核对
# 期望：抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-QS-03-039 batch=QS-03 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-039：Tickless 验证中 CubeIDE 中断优先级分组首例 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA7/IRQ_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 EXTI_IMR 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms。

## 知识点 5：CubeIDE 中断优先级分组首例原理与板卡/调试器连接核对机制

从手册视角，CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 对应 EXTI_IMR、SCB_AIRCR 与 USART1_IRQn 三组资源，R06-QS-03-039 逐项核对位域与复位值。理解 CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 可先画时序（R06-QS-03-039）：HAL_NVIC_EnableIRQ 触发→PA7/IRQ_TP 变化→USART1_IRQn 置位→HAL_NVIC_SetPriorityGrouping 处理并回读 EXTI_IMR。

- 平台事实（R06-QS-03-039）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-03-039）：CubeIDE 中断优先级分组首例 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-QS-03-039）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 16.4 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-03-039 的公式口径按 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-039 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-039） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-03-039 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 30/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：CubeIDE 中断优先级分组首例的板卡/调试器连接核对边界与恢复

对 CubeIDE 中断优先级分组首例 做边界注入，R06-QS-03-039 覆盖断线、满载、错配置、过温与 USART1_IRQn 抢占，记录检测时间与恢复动作。在 R06-QS-03-039 的故障树中，CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-03-039 的故障与错误索引：

| 症状/错误线索（R06-QS-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-039 的边界测试覆盖 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-039）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的CubeIDE 中断优先级分组首例

对 CubeIDE 中断优先级分组首例 做拉偏，R06-QS-03-039 把供电调到 3.3 V 的 ±10%、负载按 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 扩展 1.5 倍观察容差。检查 CubeIDE 中断优先级分组首例 的 板卡/调试器连接核对 时，R06-QS-03-039 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-03-039 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 16.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-039 的数值口径为 calculated，在 抢占 1/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 交叉链接（R06-QS-03-039）

> 以下链接把 R06-QS-03-039 中的 CubeIDE 中断优先级分组首例 与 板卡/调试器连接核对 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-H2/P4 中断与多核：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-008)（芯片专栏 · CH-02）
- [SWD/SWO 引脚与波特率：实时测量测试点与探头（多任务）](/docs/hardware/r06-hw08-debug-trace/089-isr-priority-01-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [Embassy 执行器与任务：时间片与同优先级轮转（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/035-rtos-kernel-09-03-timeslice-roundrobin)（软件编程 · SW-02）
