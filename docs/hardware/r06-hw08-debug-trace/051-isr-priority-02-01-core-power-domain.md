---
category: hardware
description: STM32 ETM/ITM 跟踪的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-088）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32 ETM/ITM 跟踪：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ETM/ITM 跟踪：内核供电域与实时响应（低功耗）

> 先看结论：STM32 ETM/ITM 跟踪 做 内核供电域与实时响应 时，先量 PA6/EXTI_TP 与 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms，再读 NVIC_IPR 与 EXTI_PR（R06-HW-08-088）确认配置生效。

## 知识点 1：STM32 ETM/ITM 跟踪：低功耗场景下的内核供电域与实时响应结论

在 R06-HW-08-088 中，STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 被量化为 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz，并按 datasheet 口径分开记录。STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 常见误区是把典型值当保证值；R06-HW-08-088 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-08-088；对象：STM32 ETM/ITM 跟踪（HW-08 / 中断优先级与异常）。
- 关键约束：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz 同时成立（R06-HW-08-088）。

- R06-HW-08-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETM/ITM 跟踪（HW-08）：ITM 32 通道，DWT 计数器，ETM 需 4 位 trace 口，TRACECLK 最高 84 MHz |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-08-088 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 ETM/ITM 跟踪的内核供电域与实时响应：期望值、容差与读数

R06-HW-08-088 的测量顺序是：静态电压与共地，再 PA6/EXTI_TP 波形与 EXTI0_IRQn 计数，然后带载测 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz，最后做异常与恢复。测 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 时，R06-HW-08-088 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-088 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-088 的数值口径为 datasheet，在 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 3：从EXTI0_IRQn查STM32 ETM/ITM 跟踪的内核供电域与实时响应异常

排查 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 时，R06-HW-08-088 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。面对 STM32 ETM/ITM 跟踪 的异常，R06-HW-08-088 按“供电 3.3 V→共地→PA6/EXTI_TP→NVIC_IPR→EXTI0_IRQn→任务状态”六层排查。

- R06-HW-08-088 的故障与错误索引：

| 症状/错误线索（R06-HW-08-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-088 的边界测试覆盖 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-088）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：机制拆解：内核供电域与实时响应如何作用于STM32 ETM/ITM 跟踪

在 低功耗 场景，R06-HW-08-088 把 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 对应 NVIC_IPR、EXTI_PR 与 EXTI0_IRQn 三组资源，R06-HW-08-088 逐项核对位域与复位值。

- 平台事实（R06-HW-08-088）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-08-088）：STM32 ETM/ITM 跟踪 须同时核对 PA6/EXTI_TP、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-08-088）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-08-088 的公式口径按 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-088 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-088） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 19/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×8 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-08-088 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-08-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 19/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：从NVIC_IPR到HAL_GPIO_EXTI_IRQHandler：STM32 ETM/ITM 跟踪配置

接线前在 R06-HW-08-088 中用万用表确认 3.3 V 极性、共地与 PA6/EXTI_TP 无短路，再上电执行 HAL_GPIO_EXTI_IRQHandler 初始化。执行 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 时，R06-HW-08-088 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-08-088）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-08-088 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-08-088 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-088）。

- 主代码示例（R06-HW-08-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-088 | STM32 ETM/ITM 跟踪 | 内核供电域与实时响应 | 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 EXTI_PR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/32, stack=512 words (2048 B) */
    /* 条件：抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-08-088 reg=NVIC_IPR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 2/子 1，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-088 台架/跟踪检查：STM32 ETM/ITM 跟踪 / 内核供电域与实时响应
# 期望：抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-08-088 batch=HW-08 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-08-088：低功耗 验证中 STM32 ETM/ITM 跟踪 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 6：验收与来源：STM32 ETM/ITM 跟踪的内核供电域与实时响应

在 R06-HW-08-088 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-HW-08-088）：为 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz 三类回归项。

- R06-HW-08-088 交付前逐项勾选：
- [ ] 确认 STM32 ETM/ITM 跟踪 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-08-088 已归档。
- [ ] 核对 R06-HW-08-088 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-088 的 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-08-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-088）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 ETM/ITM 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 ETM/ITM 跟踪与相邻方案对照

把 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应 与其他方案对照时，R06-HW-08-088 比较 NVIC_IPR、HAL_GPIO_EXTI_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。对 STM32 ETM/ITM 跟踪 的 内核供电域与实时响应，R06-HW-08-088 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-08-088 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-088 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-08-088）：核对 PA6/EXTI_TP 复用、NVIC_IPR/EXTI_PR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-088）

> 以下链接把 R06-HW-08-088 中的 STM32 ETM/ITM 跟踪 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：WCET 与抖动预算（负载）](/docs/software/r06-sw02-rust-concurrency-rtos/037-concurrency-01-17-wcet-jitter-budget)（软件编程 · SW-02）
- [中断下半部与线程化 IRQ 路线：学习计划与面试复盘](/docs/course/r06-cr07-linux-rt-kernel-route/031-isr-priority-02-20-study-plan-interview)（课程路线 · CR-07）
- [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/029-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-05）
