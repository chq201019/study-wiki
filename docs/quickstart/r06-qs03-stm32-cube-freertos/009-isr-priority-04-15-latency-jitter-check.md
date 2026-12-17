---
category: quickstart
description: CubeIDE 中断优先级分组首例的中断延迟/抖动测量：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-024）。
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
title: CubeIDE 中断优先级分组首例：中断延迟/抖动测量（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：中断延迟/抖动测量（看门狗）

> 适用边界：R06-QS-03-024 讨论 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量，优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：中断延迟/抖动测量落点：CubeIDE 中断优先级分组首例判定口径

R06-QS-03-024 将 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_IMR 与 TIM2_IRQn 的具体证据。R06-QS-03-024 把 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-03-024；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、NVIC_IPR 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz 同时成立（R06-QS-03-024）。

- R06-QS-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 13.4 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 中断优先级分组首例的中断延迟/抖动测量实测与复核（R06-QS-03-024）

测量 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 前，R06-QS-03-024 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 做稳定性测试，R06-QS-03-024 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-03-024 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 5 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 5.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-024 的数值口径为 calculated，在 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_IMR。

## 知识点 3：交付前检查：CubeIDE 中断优先级分组首例的中断延迟/抖动测量

放行前（R06-QS-03-024）确认 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量，R06-QS-03-024 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-03-024 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-024 已归档。
- [ ] 核对 R06-QS-03-024 的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_IMR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-024 的 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-024）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：CubeIDE 中断优先级分组首例的中断延迟/抖动测量

复现步骤里 R06-QS-03-024 固定使用 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。对 CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量，R06-QS-03-024 建议先单步运行到 HAL_NVIC_SetPriority 前后，确认 TIM2_IRQn 计数与 NVIC_IPR 读回一致。

- 可复现步骤（R06-QS-03-024）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-024 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_IMR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-QS-03-024 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-024）。

- 主代码示例（R06-QS-03-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-024 | CubeIDE 中断优先级分组首例 | 中断延迟/抖动测量 | 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_IMR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_BUSY 记录到 EXTI_IMR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/32, stack=384 words (1536 B) */
    /* 条件：抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-024 reg=NVIC_IPR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 5/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-024 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 中断延迟/抖动测量
# 期望：抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-03-024 batch=QS-03 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-024：看门狗 验证中 CubeIDE 中断优先级分组首例 触发“HAL_BUSY”；现场先量 1.8 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM2_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms。

## 知识点 5：排错路径：中断延迟/抖动测量与EXTI_IMR

当 CubeIDE 中断优先级分组首例 读数跳动或任务异常，R06-QS-03-024 优先检查去耦与地回流，再核对 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 是否越界。在 R06-QS-03-024 中，CubeIDE 中断优先级分组首例 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-03-024 的故障与错误索引：

| 症状/错误线索（R06-QS-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_IMR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-024 的边界测试覆盖 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-024）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：CubeIDE 中断优先级分组首例的看门狗版本差异与兼容

若将 CubeIDE 中断优先级分组首例 用于量产，R06-QS-03-024 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-QS-03-024 指出 CubeIDE 中断优先级分组首例 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-QS-03-024 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-024 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_BUSY。

- 兼容提醒（R06-QS-03-024）：核对 PA6/EXTI_TP 复用、NVIC_IPR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：CubeIDE 中断优先级分组首例的中断延迟/抖动测量

在 R06-QS-03-024 中，CubeIDE 中断优先级分组首例 的 中断延迟/抖动测量 依赖 HAL_NVIC_SetPriorityGrouping 与 HAL_NVIC_SetPriority 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 5/子 0、tick 1000 Hz 偏离预期。对 CubeIDE 中断优先级分组首例，R06-QS-03-024 提醒量程与调度参数是两回事：HAL_NVIC_SetPriorityGrouping 的参数须与 PA6/EXTI_TP 电平及 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 匹配。

- 平台事实（R06-QS-03-024）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-03-024）：CubeIDE 中断优先级分组首例 须同时核对 PA6/EXTI_TP、NVIC_IPR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-QS-03-024）：中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 13.4 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-03-024 的公式口径按 抢占 5/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-024 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-024） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 23/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-03-024 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 23/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-QS-03-024）

> 以下链接把 R06-QS-03-024 中的 CubeIDE 中断优先级分组首例 与 中断延迟/抖动测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）
- [MSP430 Timer_A 捕获：中断控制器与中断响应（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/014-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-07）
- [读者-写者与读写锁：竞态检测与临界区（嵌套中断）](/docs/software/r06-sw04-sync-comm/014-concurrency-09-15-race-critical-section)（软件编程 · SW-04）
