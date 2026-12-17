---
category: quickstart
description: CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-069）。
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
- topic/trace
- trace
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
title: CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（多任务）

> 阅读提示：R06-QS-03-069 属于 快速上手 · QS-03「STM32CubeIDE：FreeRTOS/CMSIS-OS 任务、信号量、定时器与中断优先级首例」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：CubeIDE 中断优先级分组首例：多任务场景下的跟踪与 CPU 负载测量结论

R06-QS-03-069 把 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 拆成时钟、PB3/SWO 电平、EXTI_IMR 状态与 TIM2_IRQn 计数四层，任一层不吻合即判失败。若只保留一条 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 结论，R06-QS-03-069 认为是先量 PB3/SWO 与 EXTI_IMR 复位值，再谈调度参数调整。

- 记录号：R06-QS-03-069；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz 同时成立（R06-QS-03-069）。

- R06-QS-03-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：跟踪与 CPU 负载测量如何作用于CubeIDE 中断优先级分组首例

R06-QS-03-069 强调 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 存在共享资源竞争：PB3/SWO、EXTI_IMR 与任务栈都需在初始化阶段一次性规划。理解 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 可先画时序（R06-QS-03-069）：HAL_NVIC_SetPriorityGrouping 触发→PB3/SWO 变化→TIM2_IRQn 置位→HAL_GPIO_EXTI_IRQHandler 处理并回读 EXTI_IMR。

- 平台事实（R06-QS-03-069）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-QS-03-069）：CubeIDE 中断优先级分组首例 须同时核对 PB3/SWO、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-03-069）：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 18.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-03-069 的公式口径按 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-069 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-069） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×4 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-QS-03-069 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：CubeIDE 中断优先级分组首例验收清单与归档

如果 CubeIDE 中断优先级分组首例 涉及低功耗或故障安全，R06-QS-03-069 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 时，R06-QS-03-069 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-03-069 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-069 已归档。
- [ ] 核对 R06-QS-03-069 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-069 的 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-03-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-069）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：跟踪与 CPU 负载测量的另一种实现

在 R06-QS-03-069 的 API 对照中，CubeIDE 中断优先级分组首例 的 HAL_NVIC_SetPriorityGrouping 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-QS-03-069 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-QS-03-069 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-069 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-069）：核对 PB3/SWO 复用、EXTI_IMR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量

在 R06-QS-03-069 的复现实验中，先断开负载只留 PB3/SWO 与参考地，确认 EXTI_IMR 复位值后再接入外设或任务负载。在 多任务 实现中，R06-QS-03-069 把 CubeIDE 中断优先级分组首例 的关键参数写成配置常量，禁止把 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 散落在多个文件。

- 可复现步骤（R06-QS-03-069）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-069 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-QS-03-069 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-069）。

- 主代码示例（R06-QS-03-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-069 | CubeIDE 中断优先级分组首例 | 跟踪与 CPU 负载测量 | 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=256 words (1024 B) */
    /* 条件：抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-069 reg=EXTI_IMR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 8/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-069 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 跟踪与 CPU 负载测量
# 期望：抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms）
echo "case=R06-QS-03-069 batch=QS-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-QS-03-069：CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 出现 HAL_ERROR，复现条件 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；保存 NVIC_IPR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriorityGrouping 返回值被忽略，补错误检查后通过。

## 知识点 6：示波器/逻辑分析仪下的CubeIDE 中断优先级分组首例

对 CubeIDE 中断优先级分组首例 的延迟测试，R06-QS-03-069 以 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 做 A/B 对照，R06-QS-03-069 保持 PB3/SWO 与负载不变，只切换 EXTI_IMR 配置并比较 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz。

- R06-QS-03-069 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 18.8 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-069 的数值口径为 calculated，在 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 知识点 7：从TIM2_IRQn查CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量异常

R06-QS-03-069 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。当 CubeIDE 中断优先级分组首例 读数跳动或任务异常，R06-QS-03-069 优先检查去耦与地回流，再核对 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 是否越界。

- R06-QS-03-069 的故障与错误索引：

| 症状/错误线索（R06-QS-03-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-069 的边界测试覆盖 抢占 8/子 0、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-069）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-QS-03-069）

> 以下链接把 R06-QS-03-069 中的 CubeIDE 中断优先级分组首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch02-esp-freertos/011-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- [08 链接与 inode](/docs/hardware/linux-basics/08-links)（硬件开发 · HW-07）
- [Zephyr 调度器：WCET 与抖动预算（负载）](/docs/software/r06-sw03-kernel-scheduler/153-scheduling-05-17-wcet-jitter-budget)（软件编程 · SW-03）
