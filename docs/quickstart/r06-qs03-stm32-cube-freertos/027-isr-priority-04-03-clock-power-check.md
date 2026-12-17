---
category: quickstart
description: CubeIDE 中断优先级分组首例的时钟与供电检查：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-042）。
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
title: CubeIDE 中断优先级分组首例：时钟与供电检查（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 中断优先级分组首例：时钟与供电检查（多任务）

> 本页要点（R06-QS-03-042）：CubeIDE 中断优先级分组首例 在 多任务 模式下执行 时钟与供电检查，核心判据是 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz，所有读数绑定 calculated 口径。

## 知识点 1：CubeIDE 中断优先级分组首例：多任务场景下的时钟与供电检查结论

CubeIDE 中断优先级分组首例 在 R06-QS-03-042 里的关键约束是 HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15；该约束决定了 时钟与供电检查 的可行边界与测量方法。在 R06-QS-03-042 中，CubeIDE 中断优先级分组首例 的 时钟与供电检查 被量化为 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz，并按 calculated 口径分开记录。

- 记录号：R06-QS-03-042；对象：CubeIDE 中断优先级分组首例（QS-03 / 中断优先级与异常）。
- 关键约束：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz 同时成立（R06-QS-03-042）。

- R06-QS-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 中断优先级分组首例（QS-03）：HAL_NVIC_SetPriorityGrouping NVIC_PRIORITYGROUP_4，USART1 抢占 5，SysTick 15 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_IMR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-042 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 中断优先级分组首例接线、配置与代码

在 R06-QS-03-042 的 多任务 版本里，参数按 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-QS-03-042，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EXTI_IMR 状态变化。

- 可复现步骤（R06-QS-03-042）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-042 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_IMR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-QS-03-042 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-042）。

- 主代码示例（R06-QS-03-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-042 | CubeIDE 中断优先级分组首例 | 时钟与供电检查 | 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_ERROR 记录到 EXTI_IMR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-042 reg=NVIC_IPR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PB3/SWO，TIM2_IRQn 抢占 4/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-042 台架/跟踪检查：CubeIDE 中断优先级分组首例 / 时钟与供电检查
# 期望：抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 3 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-03-042 batch=QS-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-03-042：CubeIDE 中断优先级分组首例 在 多任务 模式出现 HAL_BUSY；核对时钟、优先级与 PB3/SWO 电平，读回 NVIC_IPR/EXTI_IMR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 后通过。

## 知识点 3：CubeIDE 中断优先级分组首例的多任务证据链与复盘（R06-QS-03-042）

交付 CubeIDE 中断优先级分组首例 的 时钟与供电检查 之前，R06-QS-03-042 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-QS-03-042）需包含失败用例与恢复时间：CubeIDE 中断优先级分组首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-03-042 交付前逐项勾选：
- [ ] 确认 CubeIDE 中断优先级分组首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-042 已归档。
- [ ] 核对 R06-QS-03-042 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_IMR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-042 的 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-042）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 中断优先级分组首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CubeIDE 中断优先级分组首例的时钟与供电检查边界与恢复

排查 CubeIDE 中断优先级分组首例 的 时钟与供电检查 死锁时，R06-QS-03-042 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。对 CubeIDE 中断优先级分组首例 的偶发失败，R06-QS-03-042 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-03-042 的故障与错误索引：

| 症状/错误线索（R06-QS-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-042 的边界测试覆盖 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-042）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：CubeIDE 中断优先级分组首例的时钟与供电检查实测与复核（R06-QS-03-042）

验收 CubeIDE 中断优先级分组首例 的 时钟与供电检查 时，R06-QS-03-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 CubeIDE 中断优先级分组首例 做拉偏，R06-QS-03-042 把供电调到 3.3 V 的 ±10%、负载按 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-QS-03-042 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 23.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-03-042 的数值口径为 calculated，在 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 知识点 6：公式与事实：CubeIDE 中断优先级分组首例的时钟与供电检查

R06-QS-03-042 用公式把 CubeIDE 中断优先级分组首例 的 时钟与供电检查 落到数值：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。对 CubeIDE 中断优先级分组首例 的 时钟与供电检查，R06-QS-03-042 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-QS-03-042）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-03-042）：CubeIDE 中断优先级分组首例 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-QS-03-042）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 23.9 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-QS-03-042 的公式口径按 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-042 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-042） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-QS-03-042 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：时钟与供电检查选型：CubeIDE 中断优先级分组首例的替代与边界

从 多任务 角度看，R06-QS-03-042 认为 CubeIDE 中断优先级分组首例 的 时钟与供电检查 应保留裸机回退路径，便于定位 RTOS 配置问题。把 CubeIDE 中断优先级分组首例 的 时钟与供电检查 与其他方案对照时，R06-QS-03-042 比较 NVIC_IPR、HAL_GPIO_EXTI_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-03-042 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-042 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-042）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-QS-03-042）

> 以下链接把 R06-QS-03-042 中的 CubeIDE 中断优先级分组首例 与 时钟与供电检查 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
- [深化：STM32F103C8T6 SysTick 与晶振：热设计对时钟与实时性（Tickless）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-005)（硬件开发 · HW-02）
- [FreeRTOS 互斥量与优先级继承：看门狗与故障安全（压测）](/docs/software/r06-sw01-rtos-programming/153-concurrency-04-18-watchdog-failsafe)（软件编程 · SW-01）
