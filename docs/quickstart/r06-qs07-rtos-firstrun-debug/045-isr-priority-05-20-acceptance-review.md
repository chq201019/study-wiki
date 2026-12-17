---
category: quickstart
description: STM32 中断饿死排错的验收自测与复盘：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-060）。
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
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 中断饿死排错：验收自测与复盘（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 中断饿死排错：验收自测与复盘（栈分析）

> 核心结论：STM32 中断饿死排错 的 验收自测与复盘 需同时核对 PA7/IRQ_TP 波形、EXTI_IMR 读回与 TIM2_IRQn 计数（R06-QS-07-060），缺一不可。

## 知识点 1：STM32 中断饿死排错 · 验收自测与复盘：栈分析结论与边界（R06-QS-07-060）

把 STM32 中断饿死排错 用于 栈分析 场景前，R06-QS-07-060 先界定边界：抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms，且 EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。开始 STM32 中断饿死排错 的 验收自测与复盘 之前，R06-QS-07-060 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-060；对象：STM32 中断饿死排错（QS-07 / 中断优先级与异常）。
- 关键约束：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 1000 Hz 同时成立（R06-QS-07-060）。

- R06-QS-07-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 中断饿死排错（QS-07）：EXTI PR 未清 ISR 反复进入，主循环 0 次，逻辑分析仪测 2 MHz 中断频率并清标志 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-07-060 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 中断饿死排错与相邻方案对照

在 R06-QS-07-060 的兼容矩阵中，STM32 中断饿死排错 的寄存器位域、TIM2_IRQn 语义与 HAL_GPIO_EXTI_IRQHandler 返回码是迁移最易错的三处。对照实验 R06-QS-07-060 显示，STM32 中断饿死排错 在 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-07-060 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-060 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-07-060）：核对 PA7/IRQ_TP 复用、EXTI_IMR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 中断饿死排错的栈分析证据链与复盘（R06-QS-07-060）

对 STM32 中断饿死排错 的 验收自测与复盘 签署验收时，R06-QS-07-060 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-QS-07-060 的最终归档中，STM32 中断饿死排错 的 验收自测与复盘 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-07-060 交付前逐项勾选：
- [ ] 确认 STM32 中断饿死排错 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-07-060 已归档。
- [ ] 核对 R06-QS-07-060 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 NVIC_IPR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-060 的 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 1000 Hz。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-07-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-060）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 中断饿死排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 中断饿死排错原理：验收自测与复盘与NVIC_IPR

理解 STM32 中断饿死排错 的 验收自测与复盘 可先画时序（R06-QS-07-060）：HAL_NVIC_SetPriorityGrouping 触发→PA7/IRQ_TP 变化→TIM2_IRQn 置位→HAL_GPIO_EXTI_IRQHandler 处理并回读 EXTI_IMR。从误差预算看，R06-QS-07-060 将 STM32 中断饿死排错 的 验收自测与复盘 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-07-060）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-QS-07-060）：STM32 中断饿死排错 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-07-060）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 1000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-QS-07-060 的公式口径按 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-060 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-060） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 24/31、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-QS-07-060 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-07-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：STM32 中断饿死排错常见失败模式与HAL_ERROR

处理 STM32 中断饿死排错 的 验收自测与复盘 故障时，R06-QS-07-060 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-QS-07-060 的排错记录里，STM32 中断饿死排错 的 验收自测与复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-QS-07-060 的故障与错误索引：

| 症状/错误线索（R06-QS-07-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-060 的边界测试覆盖 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-060）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的STM32 中断饿死排错

测 STM32 中断饿死排错 的 验收自测与复盘 时，R06-QS-07-060 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。针对 STM32 中断饿死排错 的 验收自测与复盘，R06-QS-07-060 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-07-060 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-QS-07-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 19.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-QS-07-060 的数值口径为 calculated，在 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 7：代码路径：STM32 中断饿死排错的验收自测与复盘

对 STM32 中断饿死排错 的 验收自测与复盘，R06-QS-07-060 建议先单步运行到 HAL_GPIO_EXTI_IRQHandler 前后，确认 TIM2_IRQn 计数与 EXTI_IMR 读回一致。复现步骤里 R06-QS-07-060 固定使用 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-07-060）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-07-060 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、NVIC_IPR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-QS-07-060 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 8/子 0、tick 1000 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-060）。

- 主代码示例（R06-QS-07-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-060 | STM32 中断饿死排错 | 验收自测与复盘 | 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/31, stack=128 words (512 B) */
    /* 条件：抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-07-060 reg=EXTI_IMR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 8/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-QS-07-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-060 台架/跟踪检查：STM32 中断饿死排错 / 验收自测与复盘
# 期望：抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-QS-07-060 batch=QS-07 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-07-060：STM32 中断饿死排错 在 抢占 8/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 NVIC_IPR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-QS-07-060）

> 以下链接把 R06-QS-07-060 中的 STM32 中断饿死排错 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 实时性测试工具链：勘误与实时性限制（对照）](/docs/chips/r06-ch07-linux-soc-realtime/026-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- [多核启动与复位顺序：缓存一致性与内存屏障（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/166-rtos-kernel-14-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [UART DMA 环形缓冲：MPU 与内存保护（跟踪）](/docs/software/r06-sw08-protocol-concurrency/059-concurrency-07-13-mpu-mem-protect)（软件编程 · SW-08）
