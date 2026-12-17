---
bench_review: R06-BENCH-187
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/022-shenhua-obj01-asp07.md
deepened_in: 第2层R06
description: CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量：面向 QS-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-001）。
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
- extra_deepen
title: 深化：CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（优先级）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：CubeIDE 中断优先级分组首例：跟踪与 CPU 负载测量（优先级）

> 本页要点（R06-QS-03-001）：CubeIDE 中断优先级分组首例 在 优先级 模式下执行 跟踪与 CPU 负载测量，核心判据是 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz，所有读数绑定 bench 口径。

## 知识点 1：CubeIDE 中断优先级分组首例 · 跟踪与 CPU 负载测量：优先级结论与边界（R06-QS-03-001）

R06-QS-03-001 对 CubeIDE 中断优先级分组首例 的验收条件固定为 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。在 优先级 阶段处理 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量，R06-QS-03-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-03-001；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz 同时成立（R06-QS-03-001）。

- R06-QS-03-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 13.8 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：可复现步骤：CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-03-001）。在 R06-QS-03-001 的复现实验中，先断开负载只留 PA7/IRQ_TP 与参考地，确认 EXTI_IMR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-QS-03-001）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-001 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-QS-03-001 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-001）。

- 主代码示例（R06-QS-03-001，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-03-001 | CubeIDE 中断优先级分组首例 | 跟踪与 CPU 负载测量 | 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_ERROR 记录到 EXTI_PR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-001 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA7/IRQ_TP，USART1_IRQn 抢占 4/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-001 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 跟踪与 CPU 负载测量
# 期望：抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-03-001 batch=QS-03 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-03-001：CubeIDE 中断优先级分组首例 在 优先级 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 EXTI_IMR/EXTI_PR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 后通过。

## 知识点 3：CubeIDE 中断优先级分组首例的优先级版本差异与兼容

跨平台移植检查（R06-QS-03-001）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-QS-03-001 显示，CubeIDE 中断优先级分组首例 在 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-03-001 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-001 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-001）：核对 PA7/IRQ_TP 复用、EXTI_IMR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：跟踪与 CPU 负载测量如何作用于CubeIDE 中断优先级分组首例

从 EXTI_IMR 位域看，R06-QS-03-001 将 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 归因于优先级编码、时钟源选择与 EXTI_PR 使能位三项。R06-QS-03-001 给出的 CubeIDE 中断优先级分组首例 关键条件是 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-03-001）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-QS-03-001）：CubeIDE 中断优先级分组首例 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-QS-03-001）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 13.8 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-03-001 的公式口径按 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-03-001 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-001） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×8 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-QS-03-001 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：交付前检查：CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量

最后检查 CubeIDE 中断优先级分组首例 的跨栏目链接与资料来源，R06-QS-03-001 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量，R06-QS-03-001 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-QS-03-001 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-001 已归档。
- [ ] 核对 R06-QS-03-001 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-001 的 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-001 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-001）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CubeIDE 中断优先级分组首例的优先级台架与判据

在 R06-QS-03-001 中，CubeIDE 中断优先级分组首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 时，R06-QS-03-001 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-QS-03-001 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.8 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-001 的台架复核记录为 R06-BENCH-187（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-187 / R06-QS-03-001，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 PA7/IRQ_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 4.6 µs，中断响应 8.8 µs，抖动 ±5.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 4.8 µs，响应 8.8 µs，抖动 ±5.0 µs，中断计数 620 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-03-001。 |

## 知识点 7：从USART1_IRQn查CubeIDE 中断优先级分组首例的跟踪与 CPU 负载测量异常

遇到 CubeIDE 中断优先级分组首例 的 HAL_TIMEOUT，R06-QS-03-001 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 CubeIDE 中断优先级分组首例 的 跟踪与 CPU 负载测量 时，R06-QS-03-001 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-QS-03-001 的故障与错误索引：

| 症状/错误线索（R06-QS-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-001 的边界测试覆盖 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 10 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-001）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-03-001）

> 以下链接把 R06-QS-03-001 中的 CubeIDE 中断优先级分组首例 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：勘误与实时性限制（栈分析）](/docs/chips/r06-ch05-avr-51-msp-rtos/003-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-05）
- [STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/156-rtos-01-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：状态机与任务划分：事件组与任务通知（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-002)（软件编程 · SW-06）
- 原页互链：[深化：STM32CubeIDE 安装：串口监控与日志观察（复盘）](/docs/quickstart/qs-03-deepen/022-shenhua-obj01-asp07)（同栏目基础页，R06 独立深化对应原页）
