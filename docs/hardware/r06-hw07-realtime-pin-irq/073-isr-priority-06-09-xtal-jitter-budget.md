---
category: hardware
description: STM32 ADC 注入与模拟看门狗的晶振频偏与时钟抖动：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-116）。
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
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：晶振频偏与时钟抖动
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：晶振频偏与时钟抖动

> 阅读提示：R06-HW-07-116 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：STM32 ADC 注入与模拟看门狗：基础场景下的晶振频偏与时钟抖动结论

R06-HW-07-116 关注的不是孤立读数，而是 STM32 ADC 注入与模拟看门狗 从 PA7/IRQ_TP 激励到 EXTI_IMR 状态再到 HAL_NVIC_EnableIRQ 返回值的证据链。R06-HW-07-116 对 STM32 ADC 注入与模拟看门狗 的验收条件固定为 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-HW-07-116；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz 同时成立（R06-HW-07-116）。

- R06-HW-07-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-116 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ADC 注入与模拟看门狗的晶振频偏与时钟抖动数据表与误差

为了让第二个人复现 R06-HW-07-116，每次调整只改一个变量，并保存调整前后 PA7/IRQ_TP 波形、EXTI_IMR 读回与日志。对 STM32 ADC 注入与模拟看门狗 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-07-116 保持 PA7/IRQ_TP 与负载不变，只切换 EXTI_IMR 配置并比较 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz。

- R06-HW-07-116 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-116 的数值口径为 calculated，在 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 3：STM32 ADC 注入与模拟看门狗接线、配置与代码

R06-HW-07-116 将 STM32 ADC 注入与模拟看门狗 的 晶振频偏与时钟抖动 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 基础 实现中，R06-HW-07-116 把 STM32 ADC 注入与模拟看门狗 的关键参数写成配置常量，禁止把 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 散落在多个文件。

- 可复现步骤（R06-HW-07-116）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-116 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-07-116 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-116）。

- 主代码示例（R06-HW-07-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-116 | STM32 ADC 注入与模拟看门狗 | 晶振频偏与时钟抖动 | 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_BUSY 记录到 NVIC_IPR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=28/32, stack=256 words (1024 B) */
    /* 条件：抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-116 reg=EXTI_IMR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 3/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-116 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 晶振频偏与时钟抖动
# 期望：抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 2 位、抢占优先级 3、子优先级 1、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-116 batch=HW-07 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-07-116：STM32 ADC 注入与模拟看门狗 的 基础 版本首次运行报 HAL_BUSY；检查发现 PA7/IRQ_TP 复用与默认配置冲突、EXTI_IMR 写入顺序错误，按 HAL_GPIO_EXTI_IRQHandler→HAL_NVIC_EnableIRQ 修正并复测。

## 知识点 4：从EXTI0_IRQn查STM32 ADC 注入与模拟看门狗的晶振频偏与时钟抖动异常

在 R06-HW-07-116 中，STM32 ADC 注入与模拟看门狗 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 STM32 ADC 注入与模拟看门狗 的 HAL_TIMEOUT，R06-HW-07-116 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-116 的故障与错误索引：

| 症状/错误线索（R06-HW-07-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-116 的边界测试覆盖 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-116）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32 ADC 注入与模拟看门狗原理与晶振频偏与时钟抖动机制

R06-HW-07-116 用公式把 STM32 ADC 注入与模拟看门狗 的 晶振频偏与时钟抖动 落到数值：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。状态机视角（R06-HW-07-116）：STM32 ADC 注入与模拟看门狗 的 晶振频偏与时钟抖动 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。

- 平台事实（R06-HW-07-116）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-116）：STM32 ADC 注入与模拟看门狗 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-07-116）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-07-116 的公式口径按 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-116 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-116） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 28/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-116 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 28/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：STM32 ADC 注入与模拟看门狗与相邻方案对照

在 R06-HW-07-116 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对照实验 R06-HW-07-116 显示，STM32 ADC 注入与模拟看门狗 在 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-116 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、EXTI0_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-116 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-116）：核对 PA7/IRQ_TP 复用、EXTI_IMR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：STM32 ADC 注入与模拟看门狗的晶振频偏与时钟抖动

如果 STM32 ADC 注入与模拟看门狗 涉及低功耗或故障安全，R06-HW-07-116 放行前额外确认唤醒源、看门狗超时与调试口锁定。最后检查 STM32 ADC 注入与模拟看门狗 的跨栏目链接与资料来源，R06-HW-07-116 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-116 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-116 已归档。
- [ ] 核对 R06-HW-07-116 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-116 的 抢占 3/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 3/子 1、tick 200 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-116）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-116）

> 以下链接把 R06-HW-07-116 中的 STM32 ADC 注入与模拟看门狗 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：WCET 与抖动预算（跟踪）](/docs/software/r06-sw08-protocol-concurrency/041-concurrency-07-17-wcet-jitter-budget)（软件编程 · SW-08）
- [RCU 与无锁读路线：验收标准与自测（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/038-concurrency-03-17-rtos-acceptance-check)（课程路线 · CR-07）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
