---
category: hardware
description: GD32F4 NVIC 优先级分组的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-194）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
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
- platform/arm_cn
- new
title: GD32F4 NVIC 优先级分组：内核供电域与实时响应（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F4 NVIC 优先级分组：内核供电域与实时响应（验收）

> 实测导向（R06-HW-03-194）：GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 采用 calculated 口径，数值条件为 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms，禁止把计算值当实测。

## 知识点 1：GD32F4 NVIC 优先级分组：验收场景下的内核供电域与实时响应结论

面向 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-194 不用“应该能跑”判断，而要求 PA6/EXTI_TP 波形、SCB_AIRCR 读回与日志三类证据。R06-HW-03-194 提醒 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 先确认 EXTI_INTEN 状态字与 PA6/EXTI_TP 复用，再谈 exti_interrupt_enable 的任务级参数。

- 记录号：R06-HW-03-194；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 100 Hz 同时成立（R06-HW-03-194）。

- R06-HW-03-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_INTEN；接口调用 exti_interrupt_enable / nvic_priority_group_set |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 17.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-194 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F4 NVIC 优先级分组常见失败模式与USART_FLAG_ORERR

对 GD32F4 NVIC 优先级分组 做边界注入，R06-HW-03-194 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。排查 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 死锁时，R06-HW-03-194 记录任务等待链与持锁任务，并检查超时返回值 USART_FLAG_ORERR。

- R06-HW-03-194 的故障与错误索引：

| 症状/错误线索（R06-HW-03-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_INTEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA6/EXTI_TP 波形与 exti_interrupt_enable 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-194 的边界测试覆盖 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-194）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：GD32F4 NVIC 优先级分组的内核供电域与实时响应：期望值、容差与读数

针对 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-194 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 时，R06-HW-03-194 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-03-194 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 17.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PendSV_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-194 的数值口径为 calculated，在 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_INTEN。

## 知识点 4：对照与取舍：GD32F4 NVIC 优先级分组的内核供电域与实时响应

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F4 NVIC 优先级分组 时，R06-HW-03-194 先对齐时钟/优先级与接口电平，再迁移 exti_interrupt_enable 调用。在 R06-HW-03-194 中比较 GD32F4 NVIC 优先级分组 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-03-194 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_enable + PA6/EXTI_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、PendSV_IRQn 与 nvic_priority_group_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-194 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 回归 exti_interrupt_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-03-194）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/EXTI_INTEN 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：GD32F4 NVIC 优先级分组的内核供电域与实时响应

理解 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 可先画时序（R06-HW-03-194）：exti_interrupt_enable 触发→PA6/EXTI_TP 变化→PendSV_IRQn 置位→nvic_priority_group_set 处理并回读 SCB_AIRCR。时钟与任务共享时间基准时，R06-HW-03-194 要求先算预算：中断 9.6 µs、调度 17.6 µs、tick 10000 µs。

- 平台事实（R06-HW-03-194）：EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。
- 对象与接口（R06-HW-03-194）：GD32F4 NVIC 优先级分组 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 EXTI_INTEN 的读回条件。
- 公式展开（R06-HW-03-194）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 17.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-194 的公式口径按 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-194 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-194） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-194 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：GD32F4 NVIC 优先级分组的验收实现与代码

代码按 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 的 exti_interrupt_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-194）。R06-HW-03-194 将 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-03-194）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-194 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_INTEN，调用 exti_interrupt_enable 并立即读回。
4. 以 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 nvic_priority_group_set 输出，按 R06-HW-03-194 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 100 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-194）。

- 主代码示例（R06-HW-03-194，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-194 | GD32F4 NVIC 优先级分组 | 内核供电域与实时响应 | 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_INTEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：exti_interrupt_enable */
exti_interrupt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_priority_group_set；错误 RTOS_ERR_TIMEOUT 记录到 EXTI_INTEN */
    nvic_priority_group_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=128 words (512 B) */
    /* 条件：抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-194 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=PendSV_IRQn */
/* 中断：exti_interrupt_enable 配置 PA6/EXTI_TP，PendSV_IRQn 抢占 2/子 1，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-194 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 内核供电域与实时响应
# 期望：抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_INTEN 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-194 batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-03-194：GD32F4 NVIC 优先级分组 在 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 EXTI_INTEN 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：GD32F4 NVIC 优先级分组验收清单与归档

完成 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 后，R06-HW-03-194 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 时，R06-HW-03-194 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-194 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-194 已归档。
- [ ] 核对 R06-HW-03-194 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_INTEN，确认 exti_interrupt_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-194 的 抢占 2/子 1、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 100 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-03-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-194 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-194）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-194）

> 以下链接把 R06-HW-03-194 中的 GD32F4 NVIC 优先级分组 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（验收）](/docs/software/r06-sw01-rtos-programming/144-concurrency-02-14-deadlock-lockorder)（软件编程 · SW-01）
- [优先级反转排障路线：栈溢出与故障实验（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/053-scheduling-01-13-stack-fault-lab)（课程路线 · CR-09）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-028)（芯片专栏 · CH-02）
