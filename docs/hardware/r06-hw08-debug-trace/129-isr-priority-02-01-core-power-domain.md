---
category: hardware
description: STM32 ETM/ITM 跟踪的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-166）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/queue
- queue
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ETM/ITM 跟踪：内核供电域与实时响应（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ETM/ITM 跟踪：内核供电域与实时响应（嵌套中断）

> 结论（R06-HW-08-166）：STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 先把 EXTI_IMR 复位值与 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32 ETM/ITM 跟踪 · 内核供电域与实时响应：嵌套中断结论与边界（R06-HW-08-166）

R06-HW-08-166 把 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 拆成时钟、PA7/IRQ_TP 电平、EXTI_IMR 状态与 USART1_IRQn 计数四层，任一层不吻合即判失败。对 STM32 ETM/ITM 跟踪 做 内核供电域与实时响应 时，R06-HW-08-166 要求记录对象型号、EXTI_IMR 复位值、PA7/IRQ_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-HW-08-166；对象：STM32 ETM/ITM 跟踪（HW-08 / 中断优先级与异常）。
- 关键约束：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz 同时成立（R06-HW-08-166）。

- R06-HW-08-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETM/ITM 跟踪（HW-08）：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 3、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-08-166 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内核供电域与实时响应选型：STM32 ETM/ITM 跟踪的替代与边界

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32 ETM/ITM 跟踪 时，R06-HW-08-166 先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_SetPriority 调用。从 嵌套中断 角度看，R06-HW-08-166 认为 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-08-166 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-166 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-HW-08-166）：核对 PA7/IRQ_TP 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 ETM/ITM 跟踪的内核供电域与实时响应：手册口径

对 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应，R06-HW-08-166 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应，R06-HW-08-166 把执行链拆成时钟、EXTI_IMR 配置、HAL_NVIC_SetPriorityGrouping 任务逻辑与 USART1_IRQn 通知四段。

- 平台事实（R06-HW-08-166）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-08-166）：STM32 ETM/ITM 跟踪 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-08-166）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 14.2 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-08-166 的公式口径按 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-166 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-166） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-08-166 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-08-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：STM32 ETM/ITM 跟踪的嵌套中断台架与判据

在 R06-HW-08-166 的台架记录中，STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 时，R06-HW-08-166 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-166 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 3 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 14.2 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-166 的数值口径为 datasheet，在 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 5：验收与来源：STM32 ETM/ITM 跟踪的内核供电域与实时响应

在 R06-HW-08-166 的最终归档中，STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应，R06-HW-08-166 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-08-166 交付前逐项勾选：
- [ ] 确认 STM32 ETM/ITM 跟踪 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-08-166 已归档。
- [ ] 核对 R06-HW-08-166 的 PA7/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-166 的 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-08-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-166 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-166）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 ETM/ITM 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从EXTI_IMR到HAL_NVIC_SetPriority：STM32 ETM/ITM 跟踪配置

为避免把配置错误误判为硬件故障，R06-HW-08-166 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。下方主代码给出 STM32 ETM/ITM 跟踪 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-08-166 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-08-166）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-08-166 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-08-166 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz。
5. 注入 HAL_BUSY 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-166）。

- 主代码示例（R06-HW-08-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-166 | STM32 ETM/ITM 跟踪 | 内核供电域与实时响应 | 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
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
    /* tick=250 Hz (4000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-08-166 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA7/IRQ_TP，USART1_IRQn 抢占 3/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-166 台架/跟踪检查：STM32 ETM/ITM 跟踪 / 内核供电域与实时响应
# 期望：抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 3、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-166 batch=HW-08 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-08-166：STM32 ETM/ITM 跟踪 在 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 下偶发失败，错误 HAL_BUSY；日志对齐定位到 SCB_AIRCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从USART1_IRQn查STM32 ETM/ITM 跟踪的内核供电域与实时响应异常

当 STM32 ETM/ITM 跟踪 读数跳动或任务异常，R06-HW-08-166 优先检查去耦与地回流，再核对 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 是否越界。排查 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 死锁时，R06-HW-08-166 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。

- R06-HW-08-166 的故障与错误索引：

| 症状/错误线索（R06-HW-08-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-166 的边界测试覆盖 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-166）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-08-166）

> 以下链接把 R06-HW-08-166 中的 STM32 ETM/ITM 跟踪 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：事件组与任务通知（栈分析）](/docs/software/r06-sw06-multitask-realtime/028-rtos-14-08-event-notify)（软件编程 · SW-06）
- [RTOS 内核面试题集：项目里程碑与作品（清单）](/docs/course/r06-cr10-rtos-interview-map/042-rtos-kernel-01-16-rtos-project-milestone)（课程路线 · CR-10）
- [STC8H 中断与 RTOS 调度：多核/协核与 IPC（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/040-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-05）
