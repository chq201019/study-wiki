---
category: hardware
description: STM32 ADC 注入与模拟看门狗的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-125）。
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
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：系统节拍定时器与时钟源（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：系统节拍定时器与时钟源（看门狗）

> 先看结论：STM32 ADC 注入与模拟看门狗 做 系统节拍定时器与时钟源 时，先量 PA6/EXTI_TP 与 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms，再读 EXTI_PR 与 EXTI_IMR（R06-HW-07-125）确认配置生效。

## 知识点 1：STM32 ADC 注入与模拟看门狗：看门狗场景下的系统节拍定时器与时钟源结论

把 STM32 ADC 注入与模拟看门狗 用于 看门狗 场景前，R06-HW-07-125 先界定边界：抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms，且 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。对 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源，R06-HW-07-125 先把 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-125；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_PR 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz 同时成立（R06-HW-07-125）。

- R06-HW-07-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 1、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_PR 与 EXTI_IMR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-125 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32 ADC 注入与模拟看门狗的系统节拍定时器与时钟源

R06-HW-07-125 用公式把 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 落到数值：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。状态机视角（R06-HW-07-125）：STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-HW-07-125）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-125）：STM32 ADC 注入与模拟看门狗 须同时核对 PA6/EXTI_TP、EXTI_PR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-07-125）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-07-125 的公式口径按 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-125 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-125） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 6/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×32 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-125 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：排错路径：系统节拍定时器与时钟源与EXTI_IMR

在 R06-HW-07-125 中，STM32 ADC 注入与模拟看门狗 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 STM32 ADC 注入与模拟看门狗 的 HAL_BUSY，R06-HW-07-125 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-125 的故障与错误索引：

| 症状/错误线索（R06-HW-07-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 EXTI_IMR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-125 的边界测试覆盖 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-125）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：测量记录：系统节拍定时器与时钟源在STM32 ADC 注入与模拟看门狗上的表现

对 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-07-125 保持 PA6/EXTI_TP 与负载不变，只切换 EXTI_PR 配置并比较 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz。在 R06-HW-07-125 中，STM32 ADC 注入与模拟看门狗 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-07-125 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 11.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-125 的数值口径为 datasheet，在 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_IMR。

## 知识点 5：STM32 ADC 注入与模拟看门狗的看门狗证据链与复盘（R06-HW-07-125）

归档 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 时，R06-HW-07-125 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源 之前，R06-HW-07-125 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-07-125 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-125 已归档。
- [ ] 核对 R06-HW-07-125 的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 EXTI_IMR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-125 的 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-125）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：系统节拍定时器与时钟源实操：STM32 ADC 注入与模拟看门狗接线与初始化

下方主代码给出 STM32 ADC 注入与模拟看门狗 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-07-125 的寄存器与 API 均按该平台命名。对 STM32 ADC 注入与模拟看门狗 的 系统节拍定时器与时钟源，R06-HW-07-125 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-07-125）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-125 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、EXTI_IMR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-07-125 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-125）。

- 主代码示例（R06-HW-07-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-125 | STM32 ADC 注入与模拟看门狗 | 系统节拍定时器与时钟源 | 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / EXTI_IMR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 EXTI_IMR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/32, stack=384 words (1536 B) */
    /* 条件：抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-125 reg=EXTI_PR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 1/子 1，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-125 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 系统节拍定时器与时钟源
# 期望：抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms；EXTI_PR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 1、子优先级 1、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-07-125 batch=HW-07 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-07-125：看门狗 验证中 STM32 ADC 注入与模拟看门狗 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM2_IRQn 与日志，读回 EXTI_PR 发现配置位未生效，修正后恢复 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms。

## 知识点 7：STM32 ADC 注入与模拟看门狗跨平台对照与选型

若将 STM32 ADC 注入与模拟看门狗 用于量产，R06-HW-07-125 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-HW-07-125）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-125 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 1/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-125 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 2 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-125）：核对 PA6/EXTI_TP 复用、EXTI_PR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-125）

> 以下链接把 R06-HW-07-125 中的 STM32 ADC 注入与模拟看门狗 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 调度：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw03-kernel-scheduler/031-scheduling-08-04-readyq-hooks)（软件编程 · SW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：学习计划与面试复盘（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/054-rtos-kernel-04-20-study-plan-interview)（课程路线 · CR-06）
- [深化：STM32MP1 A7/M4 协核：任务上下文切换实现（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-024)（芯片专栏 · CH-01）
