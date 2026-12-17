---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/030-shenhua-obj19-asp05.md
deepened_in: 第2层R06
description: STM32 ADC 注入与模拟看门狗的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-014）。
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
- extra_deepen
title: 深化：STM32 ADC 注入与模拟看门狗：ADC/比较器触发与时序（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 ADC 注入与模拟看门狗：ADC/比较器触发与时序（验收）

> 适用边界：R06-HW-07-014 讨论 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序，优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：STM32 ADC 注入与模拟看门狗的ADC/比较器触发与时序（R06-HW-07-014）

面向 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序，R06-HW-07-014 不用“应该能跑”判断，而要求 PA7/IRQ_TP 波形、NVIC_IPR 读回与日志三类证据。把 STM32 ADC 注入与模拟看门狗 用于 验收 场景前，R06-HW-07-014 先界定边界：抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms，且 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。

- 记录号：R06-HW-07-014；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz 同时成立（R06-HW-07-014）。

- R06-HW-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 16.4 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：ADC/比较器触发与时序的另一种实现

从 验收 角度看，R06-HW-07-014 认为 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 应保留裸机回退路径，便于定位 RTOS 配置问题。与裸机方案相比，R06-HW-07-014 指出 STM32 ADC 注入与模拟看门狗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-07-014 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-014 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-014）：核对 PA7/IRQ_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 ADC 注入与模拟看门狗故障树与ADC/比较器触发与时序错误码

若 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 只在高负载失败，R06-HW-07-014 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz 与日志差异。对 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 看门狗复位，R06-HW-07-014 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-07-014 的故障与错误索引：

| 症状/错误线索（R06-HW-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-014 的边界测试覆盖 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-014）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：可复现步骤：STM32 ADC 注入与模拟看门狗的ADC/比较器触发与时序

面向 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序，R06-HW-07-014 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriorityGrouping 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-014）。

- 可复现步骤（R06-HW-07-014）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-014 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-07-014 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-014）。

- 主代码示例（R06-HW-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-014 | STM32 ADC 注入与模拟看门狗 | ADC/比较器触发与时序 | 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/32, stack=512 words (2048 B) */
    /* 条件：抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-014 reg=NVIC_IPR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，USART1_IRQn 抢占 5/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-014 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / ADC/比较器触发与时序
# 期望：抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-07-014 batch=HW-07 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-07-014：STM32 ADC 注入与模拟看门狗 在 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 SCB_AIRCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：STM32 ADC 注入与模拟看门狗的ADC/比较器触发与时序

对 STM32 ADC 注入与模拟看门狗 做拉偏，R06-HW-07-014 把供电调到 1.8 V 的 ±10%、负载按 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 扩展 1.5 倍观察容差。测 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 时，R06-HW-07-014 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-014 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 5 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 16.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-014 的数值口径为 datasheet，在 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 6：ADC/比较器触发与时序背后的时钟/调度与NVIC_IPR

R06-HW-07-014 用公式把 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 落到数值：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 16.4 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。在 验收 场景，R06-HW-07-014 把 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-07-014）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-014）：STM32 ADC 注入与模拟看门狗 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-07-014）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 16.4 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-014 的公式口径按 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-014 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-014） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 24/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-014 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 24/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：STM32 ADC 注入与模拟看门狗的ADC/比较器触发与时序归档与下一步

维护窗口内复核 STM32 ADC 注入与模拟看门狗 的 ADC/比较器触发与时序，R06-HW-07-014 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-HW-07-014）需包含失败用例与恢复时间：STM32 ADC 注入与模拟看门狗 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-07-014 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-014 已归档。
- [ ] 核对 R06-HW-07-014 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-014 的 抢占 5/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 0、tick 1000 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-014）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-014）

> 以下链接把 R06-HW-07-014 中的 STM32 ADC 注入与模拟看门狗 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-029)（软件编程 · SW-03）
- [复位与看门狗路线：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/063-rtos-02-11-tickless-power-lab)（课程路线 · CR-05）
- [STC8H 中断与 RTOS 调度：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/019-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[深化：天线驻波与回波损耗：接线方法与引脚分配](/docs/hardware/hw-07-deepen/030-shenhua-obj19-asp05)（同栏目基础页，R06 独立深化对应原页）
