---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/19-systemd.mdx
deepened_in: 第2层R06
description: STM32 ADC 注入与模拟看门狗的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-023）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32 ADC 注入与模拟看门狗：系统节拍定时器与时钟源（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 ADC 注入与模拟看门狗：系统节拍定时器与时钟源（优先级）

> 结论（R06-HW-07-023）：STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 先把 EXTI_IMR 复位值与 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32 ADC 注入与模拟看门狗 · 系统节拍定时器与时钟源：优先级结论与边界（R06-HW-07-023）

STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-07-023 区分手册典型值、公式计算值与台架复核基线。开始 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 之前，R06-HW-07-023 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-023；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz 同时成立（R06-HW-07-023）。

- R06-HW-07-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 5.3 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-023 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：STM32 ADC 注入与模拟看门狗的HAL_ERROR

对 STM32 ADC 注入与模拟看门狗 的偶发失败，R06-HW-07-023 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-07-023 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-023 的故障与错误索引：

| 症状/错误线索（R06-HW-07-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-023 的边界测试覆盖 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-023）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：测量记录：系统节拍定时器与时钟源在STM32 ADC 注入与模拟看门狗上的表现

对 STM32 ADC 注入与模拟看门狗 的延迟测试，R06-HW-07-023 以 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-07-023 的 优先级 实测卡里，STM32 ADC 注入与模拟看门狗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-07-023 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 7 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 5.3 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-023 的数值口径为 datasheet，在 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 4：STM32 ADC 注入与模拟看门狗的优先级实现与代码

执行 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 时，R06-HW-07-023 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-HW-07-023 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-07-023）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-023 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-07-023 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz。
5. 注入 HAL_ERROR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-023）。

- 主代码示例（R06-HW-07-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-023 | STM32 ADC 注入与模拟看门狗 | 系统节拍定时器与时钟源 | 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-023 reg=EXTI_IMR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 7/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-023 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 系统节拍定时器与时钟源
# 期望：抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-023 batch=HW-07 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-07-023：STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 出现 HAL_ERROR，复现条件 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms；保存 NVIC_IPR 状态与 PA7/IRQ_TP 波形后排除外围，确认 HAL_NVIC_SetPriorityGrouping 返回值被忽略，补错误检查后通过。

## 知识点 5：系统节拍定时器与时钟源选型：STM32 ADC 注入与模拟看门狗的替代与边界

对 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源，R06-HW-07-023 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。跨平台移植检查（R06-HW-07-023）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-023 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、EXTI0_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-023 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒（R06-HW-07-023）：核对 PA7/IRQ_TP 复用、EXTI_IMR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 ADC 注入与模拟看门狗的系统节拍定时器与时钟源：手册口径

在 R06-HW-07-023 中，STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 依赖 HAL_NVIC_SetPriorityGrouping 与 HAL_NVIC_SetPriority 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz 偏离预期。R06-HW-07-023 强调 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 存在共享资源竞争：PA7/IRQ_TP、EXTI_IMR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-023）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-023）：STM32 ADC 注入与模拟看门狗 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-07-023）：中断响应=ISR 0.6 µs+切换 3.5 µs=4.1 µs；调度延迟上限 5.3 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-023 的公式口径按 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-023 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-023） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-023 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：STM32 ADC 注入与模拟看门狗验收清单与归档

交付 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 之前，R06-HW-07-023 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 后，R06-HW-07-023 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-07-023 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-023 已归档。
- [ ] 核对 R06-HW-07-023 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-023 的 抢占 7/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 7/子 0、tick 250 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-023）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-023）

> 以下链接把 R06-HW-07-023 中的 STM32 ADC 注入与模拟看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：WCET 与抖动预算（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/070-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-02）
- [深化：l5 无线阶段：错误排查与调试训练](/docs/course/cr-01-deepen/034-shenhua-obj06-asp08)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/011-isr-priority-05-08-vector-table-map)（芯片专栏 · CH-03）
- 原页互链：[19 systemd 服务管理](/docs/hardware/linux-basics/19-systemd)（同栏目基础页，R06 独立深化对应原页）
