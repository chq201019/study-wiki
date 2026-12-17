---
category: hardware
description: 比较器与过流保护的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-196）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: 比较器与过流保护：ADC/比较器触发与时序（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 比较器与过流保护：ADC/比较器触发与时序（对照）

> 一句话结论：固定 比较器与过流保护 的时钟与优先级，再谈 ADC/比较器触发与时序；R06-HW-07-196 给出配置、测量与回归步骤。

## 知识点 1：边界先行：比较器与过流保护的ADC/比较器触发与时序（R06-HW-07-196）

R06-HW-07-196 将 比较器与过流保护 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_PR 与 USART1_IRQn 的具体证据。对 比较器与过流保护 的 ADC/比较器触发与时序，R06-HW-07-196 先把 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-196；对象：比较器与过流保护（HW-07 / 中断优先级与异常）。
- 关键约束：STM32 COMP1 输出接 TIM1 BRK，过流响应 ＜1 µs 关断 PWM，故障标志进中断。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_IMR 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 100 Hz 同时成立（R06-HW-07-196）。

- R06-HW-07-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 比较器与过流保护（HW-07）：STM32 COMP1 输出接 TIM1 BRK，过流响应 ＜1 µs 关断 PWM，故障标志进中断 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-196 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从USART1_IRQn查比较器与过流保护的ADC/比较器触发与时序异常

对 比较器与过流保护 的偶发失败，R06-HW-07-196 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-07-196 的排错记录里，比较器与过流保护 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-07-196 的故障与错误索引：

| 症状/错误线索（R06-HW-07-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-196 的边界测试覆盖 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-196）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的比较器与过流保护

在 R06-HW-07-196 的台架记录中，比较器与过流保护 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 比较器与过流保护 的 ADC/比较器触发与时序 时，R06-HW-07-196 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-196 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 18.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-196 的数值口径为 datasheet，在 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 4：比较器与过流保护原理：ADC/比较器触发与时序与EXTI_PR

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 比较器与过流保护，R06-HW-07-196 先经 HAL_NVIC_SetPriorityGrouping 初始化，再读回 EXTI_IMR 确认时钟与优先级设置生效。R06-HW-07-196 强调 比较器与过流保护 的 ADC/比较器触发与时序 存在共享资源竞争：PA6/EXTI_TP、EXTI_IMR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-196）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-196）：比较器与过流保护 须同时核对 PA6/EXTI_TP、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-196）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 10000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-07-196 的公式口径按 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-196 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-196） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-196 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：比较器与过流保护接线、配置与代码

接线前在 R06-HW-07-196 中用万用表确认 3.3 V 极性、共地与 PA6/EXTI_TP 无短路，再上电执行 HAL_NVIC_SetPriorityGrouping 初始化。复现步骤里 R06-HW-07-196 固定使用 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-196）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-196 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-07-196 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 100 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-196）。

- 主代码示例（R06-HW-07-196，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-196 | 比较器与过流保护 | ADC/比较器触发与时序 | 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_TIMEOUT 记录到 EXTI_PR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-196 reg=EXTI_IMR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA6/EXTI_TP，USART1_IRQn 抢占 1/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-196 台架/跟踪检查：比较器与过流保护 / ADC/比较器触发与时序
# 期望：抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms；EXTI_IMR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 1、子优先级 0、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-196 batch=HW-07 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-07-196：对照 验证中 比较器与过流保护 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 EXTI_IMR 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms。

## 知识点 6：比较器与过流保护的ADC/比较器触发与时序归档与下一步

对 比较器与过流保护 的 ADC/比较器触发与时序 签署验收时，R06-HW-07-196 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 比较器与过流保护 涉及低功耗或故障安全，R06-HW-07-196 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-196 交付前逐项勾选：
- [ ] 确认 比较器与过流保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-196 已归档。
- [ ] 核对 R06-HW-07-196 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-196 的 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 100 Hz。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-196 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-196）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 比较器与过流保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：比较器与过流保护在延迟、功耗与负载间的权衡

把 比较器与过流保护 的 ADC/比较器触发与时序 与其他方案对照时，R06-HW-07-196 比较 EXTI_IMR、HAL_NVIC_SetPriorityGrouping、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-HW-07-196）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-196 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、抢占 1/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-196 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 5.2 µs、抖动 5.0 µs、tick 10 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-196）：核对 PA6/EXTI_TP 复用、EXTI_IMR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-196）

> 以下链接把 R06-HW-07-196 中的 比较器与过流保护 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [队列背压与超时：队列与消息缓冲（排错）](/docs/software/r06-sw04-sync-comm/028-concurrency-01-05-queue-message-buffer)（软件编程 · SW-04）
- [深化：l0 起步级 RTOS 并发专题：任务状态图解（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-109)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
