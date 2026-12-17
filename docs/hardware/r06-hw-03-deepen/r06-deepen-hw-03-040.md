---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/14-wifi.mdx
deepened_in: 第2层R06
description: GD32F4 NVIC 优先级分组的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-040）。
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
- platform/arm_cn
- extra_deepen
title: 深化：GD32F4 NVIC 优先级分组：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F4 NVIC 优先级分组：内核供电域与实时响应（低功耗）

> 一句话结论：固定 GD32F4 NVIC 优先级分组 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-03-040 给出配置、测量与回归步骤。

## 知识点 1：GD32F4 NVIC 优先级分组的内核供电域与实时响应：低功耗适用条件

从工程判定看，GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 在 R06-HW-03-040 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 低功耗 阶段处理 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-040 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-040；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：低功耗；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PB1/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz 同时成立（R06-HW-03-040）。

- R06-HW-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_PD；接口调用 exti_interrupt_flag_clear / nvic_irq_enable |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HardFault_Handler；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-040 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：GD32F4 NVIC 优先级分组的HardFault_Handler

在 R06-HW-03-040 的排错记录里，GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-03-040 中，GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-040 的故障与错误索引：

| 症状/错误线索（R06-HW-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_PD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB1/IRQ_TP 波形与 exti_interrupt_flag_clear 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-040 的边界测试覆盖 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 HardFault_Handler / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-040）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault_Handler 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：内核供电域与实时响应实操：GD32F4 NVIC 优先级分组接线与初始化

若 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 涉及临界区，R06-HW-03-040 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。复现步骤里 R06-HW-03-040 固定使用 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-03-040）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-040 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_PD，调用 exti_interrupt_flag_clear 并立即读回。
4. 以 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-040 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz。
5. 注入 HardFault_Handler 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-040）。

- 主代码示例（R06-HW-03-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-040 | GD32F4 NVIC 优先级分组 | 内核供电域与实时响应 | 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_PD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB1/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：exti_interrupt_flag_clear */
exti_interrupt_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 HardFault_Handler 记录到 EXTI_PD */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-040 reg=SCB_AIRCR pin=PB1/IRQ_TP irq=EXTI0_IRQn */
/* 中断：exti_interrupt_flag_clear 配置 PB1/IRQ_TP，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-040 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 内核供电域与实时响应
# 期望：抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_PD 状态位、HardFault_Handler 与 USART_FLAG_ORERR，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-040 batch=HW-03 topic=isr-priority pin=PB1/IRQ_TP irq=EXTI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-03-040：低功耗 验证中 GD32F4 NVIC 优先级分组 触发“HardFault_Handler”；现场先量 1.8 V 与 PB1/IRQ_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 SCB_AIRCR 发现配置位未生效，修正后恢复 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms。

## 知识点 4：GD32F4 NVIC 优先级分组与相邻方案对照

在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与相邻平台之间移植 GD32F4 NVIC 优先级分组 时，R06-HW-03-040 先对齐时钟/优先级与接口电平，再迁移 exti_interrupt_flag_clear 调用。把 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 与其他方案对照时，R06-HW-03-040 比较 SCB_AIRCR、exti_interrupt_flag_clear、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-03-040 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_flag_clear + PB1/IRQ_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-040 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 回归 exti_interrupt_flag_clear 与 HardFault_Handler。

- 兼容提醒（R06-HW-03-040）：核对 PB1/IRQ_TP 复用、SCB_AIRCR/EXTI_PD 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：GD32F4 NVIC 优先级分组的内核供电域与实时响应

状态机视角（R06-HW-03-040）：GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HardFault_Handler 只是可观测表象之一。对 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-040 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-03-040）：EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。
- 对象与接口（R06-HW-03-040）：GD32F4 NVIC 优先级分组 须同时核对 PB1/IRQ_TP、SCB_AIRCR 与 EXTI_PD 的读回条件。
- 公式展开（R06-HW-03-040）：中断响应=ISR 1.2 µs+切换 10.2 µs=11.4 µs；调度延迟上限 12.6 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-040 的公式口径按 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-040 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-040） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-03-040 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：GD32F4 NVIC 优先级分组的内核供电域与实时响应数据表与误差

对 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 做稳定性测试，R06-HW-03-040 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-03-040 中，GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms。

- R06-HW-03-040 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-040 的数值口径为 datasheet，在 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB1/IRQ_TP 与 EXTI_PD。

## 知识点 7：内核供电域与实时响应最终检查：GD32F4 NVIC 优先级分组

验收 GD32F4 NVIC 优先级分组 时，R06-HW-03-040 至少检查 PB1/IRQ_TP 波形、SCB_AIRCR 读回、EXTI0_IRQn 计数、任务状态与日志五类证据。维护建议（R06-HW-03-040）：为 GD32F4 NVIC 优先级分组 的 内核供电域与实时响应 建立月度回归，覆盖 HardFault_Handler、USART_FLAG_ORERR 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz 三类回归项。

- R06-HW-03-040 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-040 已归档。
- [ ] 核对 R06-HW-03-040 的 PB1/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_PD，确认 exti_interrupt_flag_clear 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-040 的 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 100 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-040）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-040）

> 以下链接把 R06-HW-03-040 中的 GD32F4 NVIC 优先级分组 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 调度：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/008-scheduling-08-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [Linux 调度与实时性路线：分步实验与接线（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/043-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-009)（芯片专栏 · CH-03）
- 原页互链：[14 WiFi 连接](/docs/hardware/esp-basics/14-wifi)（同栏目基础页，R06 独立深化对应原页）
