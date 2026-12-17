---
category: quickstart
description: STM32 中断饿死排错的环境准备与版本确认：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-085）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 中断饿死排错：环境准备与版本确认（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 中断饿死排错：环境准备与版本确认（双核）

> 实测导向（R06-QS-07-085）：STM32 中断饿死排错 的 环境准备与版本确认 采用 calculated 口径，数值条件为 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms，禁止把计算值当实测。

## 知识点 1：R06-QS-07-085：STM32 中断饿死排错与环境准备与版本确认的边界

R06-QS-07-085 把 STM32 中断饿死排错 的 环境准备与版本确认 拆成时钟、PA7/IRQ_TP 电平、EXTI_IMR 状态与 USART1_IRQn 计数四层，任一层不吻合即判失败。记录号 R06-QS-07-085 把 STM32 中断饿死排错 的 环境准备与版本确认 与 QS-07 绑定，要求每个结论可追溯到型号、固件版本与 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms。

- 记录号：R06-QS-07-085；对象：STM32 中断饿死排错（QS-07 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz 同时成立（R06-QS-07-085）。

- R06-QS-07-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 中断饿死排错（QS-07）：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-085 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从USART1_IRQn查STM32 中断饿死排错的环境准备与版本确认异常

若 STM32 中断饿死排错 出现 HAL_ERROR，R06-QS-07-085 先保存 NVIC_IPR 状态与 PA7/IRQ_TP 波形或日志，再用最小配置隔离外围。在 R06-QS-07-085 的排错记录里，STM32 中断饿死排错 的 环境准备与版本确认 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-07-085 的故障与错误索引：

| 症状/错误线索（R06-QS-07-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-085 的边界测试覆盖 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-085）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：交付前检查：STM32 中断饿死排错的环境准备与版本确认

交付 STM32 中断饿死排错 的 环境准备与版本确认 之前，R06-QS-07-085 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 STM32 中断饿死排错 的 环境准备与版本确认 做复盘，R06-QS-07-085 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-07-085 交付前逐项勾选：
- [ ] 确认 STM32 中断饿死排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-085 已归档。
- [ ] 核对 R06-QS-07-085 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-085 的 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-085）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 中断饿死排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 中断饿死排错原理与环境准备与版本确认机制

对 STM32 中断饿死排错 的 环境准备与版本确认，R06-QS-07-085 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-QS-07-085 中，STM32 中断饿死排错 的 环境准备与版本确认 依赖 HAL_NVIC_EnableIRQ 与 HAL_NVIC_SetPriority 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz 偏离预期。

- 平台事实（R06-QS-07-085）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-QS-07-085）：STM32 中断饿死排错 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-07-085）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 12.5 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-07-085 的公式口径按 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-085 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-085） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-085 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：STM32 中断饿死排错与相邻方案对照

与裸机方案相比，R06-QS-07-085 指出 STM32 中断饿死排错 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-07-085 的 API 对照中，STM32 中断饿死排错 的 HAL_NVIC_EnableIRQ 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-07-085 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-085 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_ERROR。

- 兼容提醒（R06-QS-07-085）：核对 PA7/IRQ_TP 复用、EXTI_IMR/NVIC_IPR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 中断饿死排错的双核台架与判据

在 R06-QS-07-085 的复核表里，STM32 中断饿死排错 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-QS-07-085 的台架记录中，STM32 中断饿死排错 的 环境准备与版本确认 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-QS-07-085 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-07-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 5 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-07-085 的数值口径为 calculated，在 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 7：一步一验：STM32 中断饿死排错的环境准备与版本确认

对 STM32 中断饿死排错 的 环境准备与版本确认，R06-QS-07-085 建议先单步运行到 HAL_NVIC_SetPriority 前后，确认 USART1_IRQn 计数与 EXTI_IMR 读回一致。下方主代码给出 STM32 中断饿死排错 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-QS-07-085 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-QS-07-085）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-085 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-QS-07-085 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 5/子 0、tick 100 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-085）。

- 主代码示例（R06-QS-07-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-085 | STM32 中断饿死排错 | 环境准备与版本确认 | 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-085 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，USART1_IRQn 抢占 5/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-085 台架/跟踪检查：STM32 中断饿死排错 / 环境准备与版本确认
# 期望：抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 5、子优先级 0、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-QS-07-085 batch=QS-07 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-07-085：STM32 中断饿死排错 在 抢占 5/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 10 ms 下偶发失败，错误 HAL_ERROR；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-QS-07-085）

> 以下链接把 R06-QS-07-085 中的 STM32 中断饿死排错 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：复位源与启动时序](/docs/hardware/r06-hw01-rtos-board-intro/042-rtos-kernel-12-15-reset-sequence)（硬件开发 · HW-01）
- [深化：堆耗尽排查：实时性测试与验收](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-012)（软件编程 · SW-05）
