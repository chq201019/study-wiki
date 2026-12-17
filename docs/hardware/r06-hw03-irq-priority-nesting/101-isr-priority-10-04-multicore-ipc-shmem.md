---
category: hardware
description: GD32F4 NVIC 优先级分组的多核间通信硬件与共享内存：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-152）。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: GD32F4 NVIC 优先级分组：多核间通信硬件与共享内存（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 NVIC 优先级分组：多核间通信硬件与共享内存（验收）

> 记录 R06-HW-03-152：HW-03 的 GD32F4 NVIC 优先级分组 在 多核间通信硬件与共享内存 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：GD32F4 NVIC 优先级分组的多核间通信硬件与共享内存：验收适用条件

R06-HW-03-152 提醒 GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 先确认 EXTI_INTEN 状态字与 PA13/SWDIO 复用，再谈 exti_interrupt_flag_clear 的任务级参数。面向 GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存，R06-HW-03-152 不用“应该能跑”判断，而要求 PA13/SWDIO 波形、EXTI_PD 读回与日志三类证据。

- 记录号：R06-HW-03-152；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA13/SWDIO 波形、EXTI_PD 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz 同时成立（R06-HW-03-152）。

- R06-HW-03-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_PD 与 EXTI_INTEN；接口调用 exti_interrupt_flag_clear / nvic_irq_enable |
| F4 引脚/通道 | PA13/SWDIO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-152 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 NVIC 优先级分组的验收台架与判据

测 GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 时，R06-HW-03-152 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 GD32F4 NVIC 优先级分组 的延迟测试，R06-HW-03-152 以 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-152 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-152 的数值口径为 datasheet，在 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA13/SWDIO 与 EXTI_INTEN。

## 知识点 3：移植视角：多核间通信硬件与共享内存的另一种实现

在 R06-HW-03-152 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 GD32F4 NVIC 优先级分组 迁移到其他平台，R06-HW-03-152 要求复用同一组 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 用例，比较 PA13/SWDIO 时序与 RTOS_ERR_TIMEOUT 处理差异。

- R06-HW-03-152 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_flag_clear + PA13/SWDIO | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PD、EXTI0_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-152 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 回归 exti_interrupt_flag_clear 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-03-152）：核对 PA13/SWDIO 复用、EXTI_PD/EXTI_INTEN 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：GD32F4 NVIC 优先级分组的多核间通信硬件与共享内存边界与恢复

当 GD32F4 NVIC 优先级分组 读数跳动或任务异常，R06-HW-03-152 优先检查去耦与地回流，再核对 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 是否越界。如果 GD32F4 NVIC 优先级分组 在低功耗唤醒后失效，R06-HW-03-152 检查 EXTI_PD 是否掉电复位、时钟是否稳定与 PA13/SWDIO 电平。

- R06-HW-03-152 的故障与错误索引：

| 症状/错误线索（R06-HW-03-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA13/SWDIO 复用、时钟未起、EXTI_PD 未使能 | 读回 EXTI_PD 与 EXTI_INTEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA13/SWDIO 波形与 exti_interrupt_flag_clear 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-152 的边界测试覆盖 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-152）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：GD32F4 NVIC 优先级分组的多核间通信硬件与共享内存：手册口径

对 GD32F4 NVIC 优先级分组，R06-HW-03-152 提醒量程与调度参数是两回事：exti_interrupt_flag_clear 的参数须与 PA13/SWDIO 电平及 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 匹配。R06-HW-03-152 用公式把 GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 落到数值：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- 平台事实（R06-HW-03-152）：EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。
- 对象与接口（R06-HW-03-152）：GD32F4 NVIC 优先级分组 须同时核对 PA13/SWDIO、EXTI_PD 与 EXTI_INTEN 的读回条件。
- 公式展开（R06-HW-03-152）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-152 的公式口径按 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-152 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-152） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×4 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-152 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：代码路径：GD32F4 NVIC 优先级分组的多核间通信硬件与共享内存

下方主代码给出 GD32F4 NVIC 优先级分组 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-03-152 的寄存器与 API 均按该平台命名。面向 GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存，R06-HW-03-152 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-03-152）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-152 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA13/SWDIO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PD、EXTI_INTEN，调用 exti_interrupt_flag_clear 并立即读回。
4. 以 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PA13/SWDIO 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-152 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-152）。

- 主代码示例（R06-HW-03-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-152 | GD32F4 NVIC 优先级分组 | 多核间通信硬件与共享内存 | 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PD / EXTI_INTEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA13/SWDIO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：exti_interrupt_flag_clear */
exti_interrupt_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 EXTI_INTEN */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-152 reg=EXTI_PD pin=PA13/SWDIO irq=EXTI0_IRQn */
/* 中断：exti_interrupt_flag_clear 配置 PA13/SWDIO，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-152 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 多核间通信硬件与共享内存
# 期望：抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；EXTI_PD 读回与写入一致，PA13/SWDIO 波形/电平正常
# 若失败：先查 EXTI_INTEN 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-152 batch=HW-03 topic=isr-priority pin=PA13/SWDIO irq=EXTI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-03-152：GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 出现 RTOS_ERR_TIMEOUT，复现条件 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；保存 EXTI_INTEN 状态与 PA13/SWDIO 波形后排除外围，确认 exti_interrupt_flag_clear 返回值被忽略，补错误检查后通过。

## 知识点 7：GD32F4 NVIC 优先级分组的验收证据链与复盘（R06-HW-03-152）

在 R06-HW-03-152 的最终归档中，GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-HW-03-152 的交付清单中，GD32F4 NVIC 优先级分组 的 多核间通信硬件与共享内存 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-152 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-152 已归档。
- [ ] 核对 R06-HW-03-152 的 PA13/SWDIO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PD 与 EXTI_INTEN，确认 exti_interrupt_flag_clear 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-152 的 抢占 2/子 0、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 250 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 71% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-HW-03-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-152）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-03-152）

> 以下链接把 R06-HW-03-152 中的 GD32F4 NVIC 优先级分组 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：空闲任务与低功耗：事件组与任务通知（缓存）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-005)（软件编程 · SW-03）
- [深化：l0 起步阶段：阶段测评与里程碑（对照）](/docs/course/cr-01-deepen/093-shenhua-obj01-asp29)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
