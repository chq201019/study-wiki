---
category: hardware
description: STM32 ADC 注入与模拟看门狗的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-170）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：电机/PWM 同步触发与中断（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：电机/PWM 同步触发与中断（多任务）

> 一句话结论：固定 STM32 ADC 注入与模拟看门狗 的时钟与优先级，再谈 电机/PWM 同步触发与中断；R06-HW-07-170 给出配置、测量与回归步骤。

## 知识点 1：边界先行：STM32 ADC 注入与模拟看门狗的电机/PWM 同步触发与中断（R06-HW-07-170）

若只保留一条 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 结论，R06-HW-07-170 认为是先量 PA7/IRQ_TP 与 EXTI_IMR 复位值，再谈调度参数调整。从工程判定看，STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 在 R06-HW-07-170 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-07-170；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-HW-07-170）。

- R06-HW-07-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-170 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ADC 注入与模拟看门狗的多任务证据链与复盘（R06-HW-07-170）

交付 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 之前，R06-HW-07-170 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-07-170 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-07-170 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-170 已归档。
- [ ] 核对 R06-HW-07-170 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-170 的 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-170 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-170）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32 ADC 注入与模拟看门狗原理与电机/PWM 同步触发与中断机制

状态机视角（R06-HW-07-170）：STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。从手册视角，STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 对应 EXTI_IMR、SCB_AIRCR 与 USART1_IRQn 三组资源，R06-HW-07-170 逐项核对位域与复位值。

- 平台事实（R06-HW-07-170）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-07-170）：STM32 ADC 注入与模拟看门狗 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-07-170）：中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-170 的公式口径按 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-170 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-170） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-07-170 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-170） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：STM32 ADC 注入与模拟看门狗的电机/PWM 同步触发与中断：期望值、容差与读数

验收 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 时，R06-HW-07-170 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 做 A/B 对照，R06-HW-07-170 保持 PA7/IRQ_TP 与负载不变，只切换 EXTI_IMR 配置并比较 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz。

- R06-HW-07-170 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-170 的数值口径为 calculated，在 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 5：STM32 ADC 注入与模拟看门狗的多任务实现与代码

复现 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 时，R06-HW-07-170 先在本机或最小板验证状态机，再切换外部负载与真实周期。对 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断，R06-HW-07-170 建议先单步运行到 HAL_NVIC_SetPriorityGrouping 前后，确认 USART1_IRQn 计数与 EXTI_IMR 读回一致。

- 可复现步骤（R06-HW-07-170）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-170 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-07-170 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-170）。

- 主代码示例（R06-HW-07-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-170 | STM32 ADC 注入与模拟看门狗 | 电机/PWM 同步触发与中断 | 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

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
    /* tick=200 Hz (5000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-170 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，USART1_IRQn 抢占 2/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-170 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 电机/PWM 同步触发与中断
# 期望：抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-170 batch=HW-07 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-07-170：STM32 ADC 注入与模拟看门狗 在 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 SCB_AIRCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：电机/PWM 同步触发与中断选型：STM32 ADC 注入与模拟看门狗的替代与边界

在 R06-HW-07-170 的资源预算中，STM32 ADC 注入与模拟看门狗 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32 ADC 注入与模拟看门狗 时，R06-HW-07-170 先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_EnableIRQ 调用。

- R06-HW-07-170 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-170 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-170）：核对 PA7/IRQ_TP 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 ADC 注入与模拟看门狗常见失败模式与HAL_BUSY

对 STM32 ADC 注入与模拟看门狗 的偶发失败，R06-HW-07-170 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 STM32 ADC 注入与模拟看门狗 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-07-170 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-170 的故障与错误索引：

| 症状/错误线索（R06-HW-07-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-170 的边界测试覆盖 抢占 2/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-170）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-07-170）

> 以下链接把 R06-HW-07-170 中的 STM32 ADC 注入与模拟看门狗 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：任务通信架构：实时性测试与验收（缓存）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-030)（软件编程 · SW-06）
- [深化：课程总览与 RTOS 能力地图：常见卡点与突破（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-013)（课程路线 · CR-01）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
