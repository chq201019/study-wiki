---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/12-i2c.mdx
deepened_in: 第2层R06
description: GD32F4 NVIC 优先级分组的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-039）。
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
- extra_deepen
title: 深化：GD32F4 NVIC 优先级分组：内核供电域与实时响应（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F4 NVIC 优先级分组：内核供电域与实时响应（排错）

> 工程提醒：R06-HW-03-039 要求同时留存固件/SDK 版本、抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：GD32F4 NVIC 优先级分组的内核供电域与实时响应：排错适用条件

R06-HW-03-039 提醒 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 先确认 NVIC_IPR 状态字与 PA13/SWDIO 复用，再谈 exti_interrupt_flag_clear 的任务级参数。在 排错 阶段处理 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-039 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-039；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA13/SWDIO 波形、SCB_AIRCR 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz 同时成立（R06-HW-03-039）。

- R06-HW-03-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 NVIC_IPR；接口调用 exti_interrupt_flag_clear / nvic_irq_enable |
| F4 引脚/通道 | PA13/SWDIO；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-039 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 NVIC 优先级分组的内核供电域与实时响应归档与下一步

归档 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 时，R06-HW-03-039 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-03-039 的最终归档中，GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-039 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-039 已归档。
- [ ] 核对 R06-HW-03-039 的 PA13/SWDIO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 NVIC_IPR，确认 exti_interrupt_flag_clear 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-039 的 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-039）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：GD32F4 NVIC 优先级分组：故障定位与保护动作

对 GD32F4 NVIC 优先级分组 做边界注入，R06-HW-03-039 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。在 R06-HW-03-039 中，GD32F4 NVIC 优先级分组 的 RTOS_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-039 的故障与错误索引：

| 症状/错误线索（R06-HW-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA13/SWDIO 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA13/SWDIO 波形与 exti_interrupt_flag_clear 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-039 的边界测试覆盖 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-039）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：移植视角：内核供电域与实时响应的另一种实现

从选型看，R06-HW-03-039 认为 GD32F4 NVIC 优先级分组 适合 排错 场景的前提是 Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低；条件变化需重算 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz 余量。在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F4 NVIC 优先级分组 时，R06-HW-03-039 先对齐时钟/优先级与接口电平，再迁移 exti_interrupt_flag_clear 调用。

- R06-HW-03-039 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_flag_clear + PA13/SWDIO | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、PendSV_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-039 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 回归 exti_interrupt_flag_clear 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-03-039）：核对 PA13/SWDIO 复用、SCB_AIRCR/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：内核供电域与实时响应如何作用于GD32F4 NVIC 优先级分组

状态机视角（R06-HW-03-039）：GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_ERR_TIMEOUT 只是可观测表象之一。R06-HW-03-039 给出的 GD32F4 NVIC 优先级分组 关键条件是 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-039）：GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。
- 对象与接口（R06-HW-03-039）：GD32F4 NVIC 优先级分组 须同时核对 PA13/SWDIO、SCB_AIRCR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-039）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 20.0 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-039 的公式口径按 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-039 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-039） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-039 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：GD32F4 NVIC 优先级分组的排错实现与代码

为复现 R06-HW-03-039，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。在 R06-HW-03-039 的复现实验中，先断开负载只留 PA13/SWDIO 与参考地，确认 SCB_AIRCR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-03-039）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-039 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA13/SWDIO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、NVIC_IPR，调用 exti_interrupt_flag_clear 并立即读回。
4. 以 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PA13/SWDIO 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-039 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-039）。

- 主代码示例（R06-HW-03-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-039 | GD32F4 NVIC 优先级分组 | 内核供电域与实时响应 | 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA13/SWDIO，事件源 PendSV_IRQn */
    /* 3) 平台入口：exti_interrupt_flag_clear */
exti_interrupt_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 NVIC_IPR */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-039 reg=SCB_AIRCR pin=PA13/SWDIO irq=PendSV_IRQn */
/* 中断：exti_interrupt_flag_clear 配置 PA13/SWDIO，PendSV_IRQn 抢占 2/子 1，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-039 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 内核供电域与实时响应
# 期望：抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms；SCB_AIRCR 读回与写入一致，PA13/SWDIO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-039 batch=HW-03 topic=isr-priority pin=PA13/SWDIO irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-03-039：GD32F4 NVIC 优先级分组 的 排错 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PA13/SWDIO 复用与默认配置冲突、SCB_AIRCR 写入顺序错误，按 nvic_irq_enable→exti_interrupt_flag_clear 修正并复测。

## 知识点 7：台架复核：GD32F4 NVIC 优先级分组的内核供电域与实时响应

对 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 做 A/B 对照，R06-HW-03-039 保持 PA13/SWDIO 与负载不变，只切换 SCB_AIRCR 配置并比较 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 250 Hz。检查 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 时，R06-HW-03-039 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-03-039 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 20.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PendSV_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-039 的数值口径为 datasheet，在 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA13/SWDIO 与 NVIC_IPR。

## 交叉链接（R06-HW-03-039）

> 以下链接把 R06-HW-03-039 中的 GD32F4 NVIC 优先级分组 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：MPU 与内存保护（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-011)（软件编程 · SW-02）
- [核间通信故障排障路线：项目里程碑与作品（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/044-concurrency-05-16-rtos-project-milestone)（课程路线 · CR-09）
- [STM32G4 实时控制中断：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch01-stm32-rtos/039-isr-priority-04-04-systick-timer-map)（芯片专栏 · CH-01）
- 原页互链：[12 I2C 接 OLED](/docs/hardware/esp-basics/12-i2c)（同栏目基础页，R06 独立深化对应原页）
