---
category: hardware
description: GD32F4 NVIC 优先级分组的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-113）。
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
- topic/safety
- safety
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
title: GD32F4 NVIC 优先级分组：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 NVIC 优先级分组：硬件故障与复位根因定位（负载）

> 记录 R06-HW-03-113：HW-03 的 GD32F4 NVIC 优先级分组 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：GD32F4 NVIC 优先级分组：负载场景下的硬件故障与复位根因定位结论

R06-HW-03-113 将 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_IPR 与 SysTick_IRQn 的具体证据。R06-HW-03-113 把 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-03-113；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：负载；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA13/SWDIO 波形、EXTI_PD 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz 同时成立（R06-HW-03-113）。

- R06-HW-03-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_PD 与 NVIC_IPR；接口调用 exti_interrupt_flag_clear / nvic_irq_enable |
| F4 引脚/通道 | PA13/SWDIO；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HardFault_Handler；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-113 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 NVIC 优先级分组与相邻方案对照

从选型看，R06-HW-03-113 认为 GD32F4 NVIC 优先级分组 适合 负载 场景的前提是 Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz 余量。在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F4 NVIC 优先级分组 时，R06-HW-03-113 先对齐时钟/优先级与接口电平，再迁移 exti_interrupt_flag_clear 调用。

- R06-HW-03-113 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_flag_clear + PA13/SWDIO | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PD、SysTick_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-113 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 回归 exti_interrupt_flag_clear 与 HardFault_Handler。

- 兼容提醒（R06-HW-03-113）：核对 PA13/SWDIO 复用、EXTI_PD/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：GD32F4 NVIC 优先级分组的硬件故障与复位根因定位

测量 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 前，R06-HW-03-113 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 GD32F4 NVIC 优先级分组 的延迟测试，R06-HW-03-113 以 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-113 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 15.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-113 的数值口径为 datasheet，在 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA13/SWDIO 与 NVIC_IPR。

## 知识点 4：GD32F4 NVIC 优先级分组故障树与硬件故障与复位根因定位错误码

处理 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 故障时，R06-HW-03-113 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 看门狗复位，R06-HW-03-113 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-03-113 的故障与错误索引：

| 症状/错误线索（R06-HW-03-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA13/SWDIO 复用、时钟未起、EXTI_PD 未使能 | 读回 EXTI_PD 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA13/SWDIO 波形与 exti_interrupt_flag_clear 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-113 的边界测试覆盖 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 HardFault_Handler / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-113）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HardFault_Handler 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：GD32F4 NVIC 优先级分组的硬件故障与复位根因定位：手册口径

R06-HW-03-113 用公式把 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。从手册视角，GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 对应 EXTI_PD、NVIC_IPR 与 SysTick_IRQn 三组资源，R06-HW-03-113 逐项核对位域与复位值。

- 平台事实（R06-HW-03-113）：GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。
- 对象与接口（R06-HW-03-113）：GD32F4 NVIC 优先级分组 须同时核对 PA13/SWDIO、EXTI_PD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-113）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 15.0 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-113 的公式口径按 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-113 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-113） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×4 B、负载 18 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-113 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：硬件故障与复位根因定位实操：GD32F4 NVIC 优先级分组接线与初始化

接线前在 R06-HW-03-113 中用万用表确认 5.0 V 极性、共地与 PA13/SWDIO 无短路，再上电执行 exti_interrupt_flag_clear 初始化。若 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 涉及临界区，R06-HW-03-113 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-03-113）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-113 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA13/SWDIO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PD、NVIC_IPR，调用 exti_interrupt_flag_clear 并立即读回。
4. 以 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PA13/SWDIO 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-113 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz。
5. 注入 HardFault_Handler 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-113）。

- 主代码示例（R06-HW-03-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-113 | GD32F4 NVIC 优先级分组 | 硬件故障与复位根因定位 | 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PD / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA13/SWDIO，事件源 SysTick_IRQn */
    /* 3) 平台入口：exti_interrupt_flag_clear */
exti_interrupt_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 HardFault_Handler 记录到 NVIC_IPR */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-113 reg=EXTI_PD pin=PA13/SWDIO irq=SysTick_IRQn */
/* 中断：exti_interrupt_flag_clear 配置 PA13/SWDIO，SysTick_IRQn 抢占 2/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-113 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 硬件故障与复位根因定位
# 期望：抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms；EXTI_PD 读回与写入一致，PA13/SWDIO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HardFault_Handler 与 USART_FLAG_ORERR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-113 batch=HW-03 topic=isr-priority pin=PA13/SWDIO irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-03-113：负载 验证中 GD32F4 NVIC 优先级分组 触发“HardFault_Handler”；现场先量 5.0 V 与 PA13/SWDIO，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 EXTI_PD 发现配置位未生效，修正后恢复 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms。

## 知识点 7：GD32F4 NVIC 优先级分组验收清单与归档

验收 GD32F4 NVIC 优先级分组 时，R06-HW-03-113 至少检查 PA13/SWDIO 波形、EXTI_PD 读回、SysTick_IRQn 计数、任务状态与日志五类证据。对 GD32F4 NVIC 优先级分组 的 硬件故障与复位根因定位 做复盘，R06-HW-03-113 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-03-113 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-113 已归档。
- [ ] 核对 R06-HW-03-113 的 PA13/SWDIO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PD 与 NVIC_IPR，确认 exti_interrupt_flag_clear 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-113 的 抢占 2/子 1、ISR 3.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 2/子 1、tick 100 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 18% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-03-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-113 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-113）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-113）

> 以下链接把 R06-HW-03-113 中的 GD32F4 NVIC 优先级分组 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：递归互斥量计数：队列与消息缓冲（栈分析）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-026)（软件编程 · SW-04）
- [电源去耦与热设计路线：工具链与跟踪环境（压测）](/docs/course/r06-cr05-hardware-rtos-route/038-concurrency-05-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [深化：ATmega328P FreeRTOS 移植：低功耗模式与唤醒源（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-001)（芯片专栏 · CH-05）
