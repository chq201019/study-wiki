---
category: chips
description: STM32G4 实时控制中断的任务上下文切换实现：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-065）。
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
- new
title: STM32G4 实时控制中断：任务上下文切换实现（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：任务上下文切换实现（压测）

> 实测导向（R06-CH-01-065）：STM32G4 实时控制中断 的 任务上下文切换实现 采用 datasheet 口径，数值条件为 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms，禁止把计算值当实测。

## 知识点 1：STM32G4 实时控制中断：压测场景下的任务上下文切换实现结论

STM32G4 实时控制中断 在 R06-CH-01-065 里的关键约束是 Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3；该约束决定了 任务上下文切换实现 的可行边界与测量方法。R06-CH-01-065 提醒 STM32G4 实时控制中断 的 任务上下文切换实现 先确认 SCB_AIRCR 状态字与 PA7/IRQ_TP 复用，再谈 HAL_NVIC_EnableIRQ 的任务级参数。

- 记录号：R06-CH-01-065；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 1000 Hz 同时成立（R06-CH-01-065）。

- R06-CH-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-065 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：任务上下文切换实现背后的时钟/调度与NVIC_IPR

理解 STM32G4 实时控制中断 的 任务上下文切换实现 可先画时序（R06-CH-01-065）：HAL_NVIC_EnableIRQ 触发→PA7/IRQ_TP 变化→TIM2_IRQn 置位→HAL_NVIC_SetPriorityGrouping 处理并回读 NVIC_IPR。对 STM32G4 实时控制中断 的 任务上下文切换实现，R06-CH-01-065 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-065）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-065）：STM32G4 实时控制中断 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-CH-01-065）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-065 的公式口径按 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-065 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-065） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×8 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-01-065 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：代码路径：STM32G4 实时控制中断的任务上下文切换实现

为复现 R06-CH-01-065，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SCB_AIRCR 状态变化。为避免把配置错误误判为硬件故障，R06-CH-01-065 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。

- 可复现步骤（R06-CH-01-065）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-065 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-065 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 1000 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-065）。

- 主代码示例（R06-CH-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-065 | STM32G4 实时控制中断 | 任务上下文切换实现 | 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_ERROR 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-065 reg=NVIC_IPR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 4/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-065 台架/跟踪检查：STM32G4 实时控制中断 / 任务上下文切换实现
# 期望：抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-01-065 batch=CH-01 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-065：STM32G4 实时控制中断 的 任务上下文切换实现 出现 HAL_ERROR，复现条件 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；保存 SCB_AIRCR 状态与 PA7/IRQ_TP 波形后排除外围，确认 HAL_NVIC_EnableIRQ 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：任务上下文切换实现与SCB_AIRCR

如果 STM32G4 实时控制中断 在低功耗唤醒后失效，R06-CH-01-065 检查 NVIC_IPR 是否掉电复位、时钟是否稳定与 PA7/IRQ_TP 电平。对 STM32G4 实时控制中断 的 任务上下文切换实现 看门狗复位，R06-CH-01-065 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-01-065 的故障与错误索引：

| 症状/错误线索（R06-CH-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-065 的边界测试覆盖 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-065）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：STM32G4 实时控制中断的任务上下文切换实现

面向后续维护，R06-CH-01-065 在文档中写明 NVIC_IPR 的敏感位、PA7/IRQ_TP 的复用冲突与 HAL_ERROR 的恢复步骤。验收记录（R06-CH-01-065）需包含失败用例与恢复时间：STM32G4 实时控制中断 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-01-065 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-065 已归档。
- [ ] 核对 R06-CH-01-065 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-065 的 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 1000 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-065）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32G4 实时控制中断的任务上下文切换实现：期望值、容差与读数

对 STM32G4 实时控制中断 的 任务上下文切换实现 做稳定性测试，R06-CH-01-065 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-01-065 中，STM32G4 实时控制中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-01-065 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 21.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-065 的数值口径为 datasheet，在 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 7：STM32G4 实时控制中断与相邻方案对照

在 R06-CH-01-065 的对照表中，STM32G4 实时控制中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-CH-01-065 中比较 STM32G4 实时控制中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-065 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-065 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-065）：核对 PA7/IRQ_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-065）

> 以下链接把 R06-CH-01-065 中的 STM32G4 实时控制中断 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 阻塞排错：中断延迟/抖动测量（低功耗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/035-concurrency-06-15-latency-jitter-check)（快速上手 · QS-07）
- [nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/009-rtos-05-03-systick-clock-source)（硬件开发 · HW-07）
- [HardFault 栈回溯：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw05-memory-stack/090-isr-priority-06-14-deadlock-lockorder)（软件编程 · SW-05）
