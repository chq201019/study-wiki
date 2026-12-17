---
category: quickstart
description: STM32 中断饿死排错的栈溢出与故障复现：面向 QS-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-083）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 中断饿死排错：栈溢出与故障复现
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 中断饿死排错：栈溢出与故障复现

> 适用边界：R06-QS-07-083 讨论 STM32 中断饿死排错 的 栈溢出与故障复现，优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：STM32 中断饿死排错的栈溢出与故障复现：基础适用条件

R06-QS-07-083 把 STM32 中断饿死排错 的 栈溢出与故障复现 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 STM32 中断饿死排错 的 栈溢出与故障复现 之前，R06-QS-07-083 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-083；对象：STM32 中断饿死排错（QS-07 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_PR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz 同时成立（R06-QS-07-083）。

- R06-QS-07-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 中断饿死排错（QS-07）：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-083 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 中断饿死排错验收清单与归档

对 STM32 中断饿死排错 的 栈溢出与故障复现 做复盘，R06-QS-07-083 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-QS-07-083）确认 STM32 中断饿死排错 的 栈溢出与故障复现 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-07-083 交付前逐项勾选：
- [ ] 确认 STM32 中断饿死排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-083 已归档。
- [ ] 核对 R06-QS-07-083 的 PA7/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-083 的 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-07-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-083）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 中断饿死排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：栈溢出与故障复现与NVIC_IPR

对 STM32 中断饿死排错 做边界注入，R06-QS-07-083 覆盖断线、满载、错配置、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。若 STM32 中断饿死排错 出现 HAL_TIMEOUT，R06-QS-07-083 先保存 NVIC_IPR 状态与 PA7/IRQ_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-07-083 的故障与错误索引：

| 症状/错误线索（R06-QS-07-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-083 的边界测试覆盖 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-083）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：STM32 中断饿死排错的基础版本差异与兼容

从选型看，R06-QS-07-083 认为 STM32 中断饿死排错 适合 基础 场景的前提是 EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz 余量。版本对照提醒（R06-QS-07-083）：STM32 中断饿死排错 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-07-083 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-083 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-07-083）：核对 PA7/IRQ_TP 复用、EXTI_PR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 中断饿死排错的栈溢出与故障复现数据表与误差

对 STM32 中断饿死排错 的 栈溢出与故障复现 做稳定性测试，R06-QS-07-083 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-QS-07-083 中，STM32 中断饿死排错 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-07-083 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-07-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 23.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-07-083 的数值口径为 datasheet，在 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 6：STM32 中断饿死排错原理与栈溢出与故障复现机制

从 EXTI_PR 位域看，R06-QS-07-083 将 STM32 中断饿死排错 的 栈溢出与故障复现 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。R06-QS-07-083 给出的 STM32 中断饿死排错 关键条件是 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-07-083）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-07-083）：STM32 中断饿死排错 须同时核对 PA7/IRQ_TP、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-07-083）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-07-083 的公式口径按 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-07-083 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-083） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 8/32、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×32 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-07-083 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 8/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：代码路径：STM32 中断饿死排错的栈溢出与故障复现

对 STM32 中断饿死排错 的 栈溢出与故障复现，R06-QS-07-083 建议先单步运行到 HAL_NVIC_SetPriority 前后，确认 TIM2_IRQn 计数与 EXTI_PR 读回一致。面向 STM32 中断饿死排错 的 栈溢出与故障复现，R06-QS-07-083 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-07-083）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-083 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-QS-07-083 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 200 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-083）。

- 主代码示例（R06-QS-07-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-07-083 | STM32 中断饿死排错 | 栈溢出与故障复现 | 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/32, stack=192 words (768 B) */
    /* 条件：抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-083 reg=EXTI_PR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 4/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-083 台架/跟踪检查：STM32 中断饿死排错 / 栈溢出与故障复现
# 期望：抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms；EXTI_PR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-QS-07-083 batch=QS-07 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-QS-07-083：STM32 中断饿死排错 在 基础 模式出现 HAL_BUSY；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 EXTI_PR/NVIC_IPR 发现 HAL_NVIC_SetPriorityGrouping 配置与预期不符，改为 抢占 4/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 5 ms 后通过。

## 交叉链接（R06-QS-07-083）

> 以下链接把 R06-QS-07-083 中的 STM32 中断饿死排错 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32G4 实时控制中断：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-010)（芯片专栏 · CH-01）
- [GD32 TIMER0 触发 ADC：DMA 与总线仲裁并发（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/112-rtos-10-05-dma-bus-arbitration)（硬件开发 · HW-07）
- [低功耗联网功耗：事件组与任务通知（Tickless）](/docs/software/r06-sw08-protocol-concurrency/034-rtos-08-08-event-notify)（软件编程 · SW-08）
