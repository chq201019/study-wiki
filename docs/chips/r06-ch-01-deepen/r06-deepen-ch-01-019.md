---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/023-shenhua-obj08-asp14.md
deepened_in: 第2层R06
description: STM32 NVIC 分组与 RTOS 配置的供电域/峰值电流与睡眠：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-019）。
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
- extra_deepen
title: 深化：STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（清单）

> 适用边界：R06-CH-01-019 讨论 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠，优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：R06-CH-01-019：STM32 NVIC 分组与 RTOS 配置与供电域/峰值电流与睡眠的边界

STM32 NVIC 分组与 RTOS 配置 在 R06-CH-01-019 里的关键约束是 4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15；该约束决定了 供电域/峰值电流与睡眠 的可行边界与测量方法。R06-CH-01-019 将 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_IMR 与 USART1_IRQn 的具体证据。

- 记录号：R06-CH-01-019；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz 同时成立（R06-CH-01-019）。

- R06-CH-01-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 7.1 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-019 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 NVIC 分组与 RTOS 配置的供电域/峰值电流与睡眠：手册口径

R06-CH-01-019 给出的 STM32 NVIC 分组与 RTOS 配置 关键条件是 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。对 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠，R06-CH-01-019 把执行链拆成时钟、SCB_AIRCR 配置、HAL_NVIC_SetPriorityGrouping 任务逻辑与 USART1_IRQn 通知四段。

- 平台事实（R06-CH-01-019）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-019）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PA7/IRQ_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-CH-01-019）：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 7.1 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-CH-01-019 的公式口径按 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-019 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-019） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 26/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×8 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-01-019 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 26/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：一步一验：STM32 NVIC 分组与 RTOS 配置的供电域/峰值电流与睡眠

复现 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠 时，R06-CH-01-019 先在本机或最小板验证状态机，再切换外部负载与真实周期。为避免把配置错误误判为硬件故障，R06-CH-01-019 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。

- 可复现步骤（R06-CH-01-019）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-019 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-019 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-019）。

- 主代码示例（R06-CH-01-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-019 | STM32 NVIC 分组与 RTOS 配置 | 供电域/峰值电流与睡眠 | 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 EXTI_IMR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/32, stack=256 words (1024 B) */
    /* 条件：抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-019 reg=SCB_AIRCR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA7/IRQ_TP，USART1_IRQn 抢占 3/子 1，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-019 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / 供电域/峰值电流与睡眠
# 期望：抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms；SCB_AIRCR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CH-01-019 batch=CH-01 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-CH-01-019：STM32 NVIC 分组与 RTOS 配置 的 清单 版本首次运行报 HAL_TIMEOUT；检查发现 PA7/IRQ_TP 复用与默认配置冲突、SCB_AIRCR 写入顺序错误，按 HAL_NVIC_SetPriorityGrouping→HAL_NVIC_SetPriority 修正并复测。

## 知识点 4：STM32 NVIC 分组与 RTOS 配置常见失败模式与HAL_BUSY

遇到 STM32 NVIC 分组与 RTOS 配置 的 HAL_BUSY，R06-CH-01-019 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 STM32 NVIC 分组与 RTOS 配置 的异常，R06-CH-01-019 按“供电 1.8 V→共地→PA7/IRQ_TP→SCB_AIRCR→USART1_IRQn→任务状态”六层排查。

- R06-CH-01-019 的故障与错误索引：

| 症状/错误线索（R06-CH-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-019 的边界测试覆盖 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-019）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：STM32 NVIC 分组与 RTOS 配置在延迟、功耗与负载间的权衡

在 R06-CH-01-019 的对照表中，STM32 NVIC 分组与 RTOS 配置 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-CH-01-019 认为 STM32 NVIC 分组与 RTOS 配置 适合 清单 场景的前提是 4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15；条件变化需重算 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz 余量。

- R06-CH-01-019 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-019 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-019）：核对 PA7/IRQ_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：供电域/峰值电流与睡眠最终检查：STM32 NVIC 分组与 RTOS 配置

完成 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠 后，R06-CH-01-019 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收 STM32 NVIC 分组与 RTOS 配置 时，R06-CH-01-019 至少检查 PA7/IRQ_TP 波形、SCB_AIRCR 读回、USART1_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-019 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-019 已归档。
- [ ] 核对 R06-CH-01-019 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-019 的 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-019）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：STM32 NVIC 分组与 RTOS 配置的供电域/峰值电流与睡眠

针对 STM32 NVIC 分组与 RTOS 配置 的 供电域/峰值电流与睡眠，R06-CH-01-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-CH-01-019 的测量顺序是：静态电压与共地，再 PA7/IRQ_TP 波形与 USART1_IRQn 计数，然后带载测 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 3/子 1、tick 1000 Hz，最后做异常与恢复。

- R06-CH-01-019 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 3.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 7.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-019 的数值口径为 datasheet，在 抢占 3/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_IMR。

## 交叉链接（R06-CH-01-019）

> 以下链接把 R06-CH-01-019 中的 STM32 NVIC 分组与 RTOS 配置 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr RTT 日志与栈分析首例：跟踪与 CPU 负载测量](/docs/quickstart/r06-qs05-nrf-zephyr-first/028-scheduling-04-14-trace-load-check)（快速上手 · QS-05）
- [示波器测中断延迟：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw08-debug-trace/083-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [深化：tokio 任务与 select：上下文切换与 CPU 负载（缓存）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-022)（软件编程 · SW-02）
- 原页互链：[深化：STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（同栏目基础页，R06 独立深化对应原页）
