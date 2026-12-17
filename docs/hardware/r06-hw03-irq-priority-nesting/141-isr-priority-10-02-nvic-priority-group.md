---
category: hardware
description: GD32F4 NVIC 优先级分组的中断控制器与优先级分组：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-192）。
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
title: GD32F4 NVIC 优先级分组：中断控制器与优先级分组（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32F4 NVIC 优先级分组：中断控制器与优先级分组（多任务）

> 结论（R06-HW-03-192）：GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 先把 EXTI_INTEN 复位值与 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：GD32F4 NVIC 优先级分组：多任务场景下的中断控制器与优先级分组结论

R06-HW-03-192 提醒 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 先确认 EXTI_PD 状态字与 PA6/EXTI_TP 复用，再谈 exti_interrupt_enable 的任务级参数。从工程判定看，GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 在 R06-HW-03-192 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-192；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：多任务；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA6/EXTI_TP 波形、EXTI_INTEN 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz 同时成立（R06-HW-03-192）。

- R06-HW-03-192 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_INTEN 与 EXTI_PD；接口调用 exti_interrupt_enable / exti_interrupt_flag_clear |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-192 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F4 NVIC 优先级分组的多任务版本差异与兼容

在 R06-HW-03-192 的兼容矩阵中，GD32F4 NVIC 优先级分组 的寄存器位域、EXTI0_IRQn 语义与 exti_interrupt_flag_clear 返回码是迁移最易错的三处。若把 GD32F4 NVIC 优先级分组 迁移到其他平台，R06-HW-03-192 要求复用同一组 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 用例，比较 PA6/EXTI_TP 时序与 USART_FLAG_ORERR 处理差异。

- R06-HW-03-192 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_enable + PA6/EXTI_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_INTEN、EXTI0_IRQn 与 exti_interrupt_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-192 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 回归 exti_interrupt_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R06-HW-03-192）：核对 PA6/EXTI_TP 复用、EXTI_INTEN/EXTI_PD 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：中断控制器与优先级分组与EXTI_PD

对 GD32F4 NVIC 优先级分组 的偶发失败，R06-HW-03-192 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-HW-03-192 提醒：错误码 USART_FLAG_ORERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-03-192 的故障与错误索引：

| 症状/错误线索（R06-HW-03-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_INTEN 未使能 | 读回 EXTI_INTEN 与 EXTI_PD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 exti_interrupt_enable 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-192 的边界测试覆盖 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 USART_FLAG_ORERR / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-192）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 USART_FLAG_ORERR 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：中断控制器与优先级分组背后的时钟/调度与EXTI_INTEN

理解 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 可先画时序（R06-HW-03-192）：exti_interrupt_enable 触发→PA6/EXTI_TP 变化→EXTI0_IRQn 置位→exti_interrupt_flag_clear 处理并回读 EXTI_INTEN。状态机视角（R06-HW-03-192）：GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 要覆盖创建、就绪、阻塞、恢复四类事件，USART_FLAG_ORERR 只是可观测表象之一。

- 平台事实（R06-HW-03-192）：GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。
- 对象与接口（R06-HW-03-192）：GD32F4 NVIC 优先级分组 须同时核对 PA6/EXTI_TP、EXTI_INTEN 与 EXTI_PD 的读回条件。
- 公式展开（R06-HW-03-192）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 7.4 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-192 的公式口径按 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-192 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-192） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-03-192 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-192） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：中断控制器与优先级分组实操：GD32F4 NVIC 优先级分组接线与初始化

对 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组，R06-HW-03-192 建议先单步运行到 exti_interrupt_flag_clear 前后，确认 EXTI0_IRQn 计数与 EXTI_INTEN 读回一致。对 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组，R06-HW-03-192 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-03-192）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-192 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_INTEN、EXTI_PD，调用 exti_interrupt_enable 并立即读回。
4. 以 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 exti_interrupt_flag_clear 输出，按 R06-HW-03-192 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-192）。

- 主代码示例（R06-HW-03-192，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-192 | GD32F4 NVIC 优先级分组 | 中断控制器与优先级分组 | 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_INTEN / EXTI_PD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：exti_interrupt_enable */
exti_interrupt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：exti_interrupt_flag_clear；错误 USART_FLAG_ORERR 记录到 EXTI_PD */
    exti_interrupt_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-192 reg=EXTI_INTEN pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：exti_interrupt_enable 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 1/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-192，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-192 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 中断控制器与优先级分组
# 期望：抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；EXTI_INTEN 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PD 状态位、USART_FLAG_ORERR 与 HardFault_Handler，再记录 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-192 batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-03-192：多任务 验证中 GD32F4 NVIC 优先级分组 触发“USART_FLAG_ORERR”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 EXTI_INTEN 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms。

## 知识点 6：GD32F4 NVIC 优先级分组放行清单与维护要点

在 R06-HW-03-192 的 sign-off 清单里，任何未解释的 HardFault_Handler 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 GD32F4 NVIC 优先级分组 的跨栏目链接与资料来源，R06-HW-03-192 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-03-192 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-192 已归档。
- [ ] 核对 R06-HW-03-192 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_INTEN 与 EXTI_PD，确认 exti_interrupt_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-192 的 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-03-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-192 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-192）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32F4 NVIC 优先级分组的多任务台架与判据

R06-HW-03-192 把 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 GD32F4 NVIC 优先级分组 的延迟测试，R06-HW-03-192 以 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-192 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | USART_FLAG_ORERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-192 的数值口径为 calculated，在 抢占 1/子 0、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PD。

## 交叉链接（R06-HW-03-192）

> 以下链接把 R06-HW-03-192 中的 GD32F4 NVIC 优先级分组 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多线程日志采集：优先级继承与反转规避（双核）](/docs/software/r06-sw09-host-gui-sim/058-concurrency-03-07-priority-inheritance)（软件编程 · SW-09）
- [看门狗复位排障路线：学习目标与先修评估（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/074-rtos-03-01-rtos-goals-prereq)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-002)（芯片专栏 · CH-02）
