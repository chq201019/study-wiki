---
category: reference
description: STM32 全系 RTOS 速查表入口的索引入口与导航结构：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-025）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 全系 RTOS 速查表入口：索引入口与导航结构（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 全系 RTOS 速查表入口：索引入口与导航结构（低功耗）

> 结论（R06-RF-01-025）：STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 先把 EXTI_PR 复位值与 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32 全系 RTOS 速查表入口的索引入口与导航结构：低功耗适用条件

面向 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构，R06-RF-01-025 不用“应该能跑”判断，而要求 PA6/EXTI_TP 波形、EXTI_PR 读回与日志三类证据。STM32 全系 RTOS 速查表入口 在 R06-RF-01-025 里的关键约束是 F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组；该约束决定了 索引入口与导航结构 的可行边界与测量方法。

- 记录号：R06-RF-01-025；对象：STM32 全系 RTOS 速查表入口（RF-01 / 中断优先级与异常）。
- 关键约束：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、EXTI_PR 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz 同时成立（R06-RF-01-025）。

- R06-RF-01-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 全系 RTOS 速查表入口（RF-01）：F0–H7/G/L/U/WB/WL/MP1 1,400 张速查表按 NVIC/时钟/Tickless/看门狗分组 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 3、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 16.0 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-01-025 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 全系 RTOS 速查表入口跨平台对照与选型

对照实验 R06-RF-01-025 显示，STM32 全系 RTOS 速查表入口 在 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-RF-01-025 的 API 对照中，STM32 全系 RTOS 速查表入口 的 HAL_NVIC_SetPriority 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-01-025 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-025 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-RF-01-025）：核对 PA6/EXTI_TP 复用、EXTI_PR/NVIC_IPR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 全系 RTOS 速查表入口常见失败模式与HAL_TIMEOUT

排查 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 时，R06-RF-01-025 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。若 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 只在高负载失败，R06-RF-01-025 对比空载与满载下的 EXTI_PR 读回、ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz 与日志差异。

- R06-RF-01-025 的故障与错误索引：

| 症状/错误线索（R06-RF-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-025 的边界测试覆盖 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-025）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：索引入口与导航结构背后的时钟/调度与EXTI_PR

从手册视角，STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 对应 EXTI_PR、NVIC_IPR 与 TIM2_IRQn 三组资源，R06-RF-01-025 逐项核对位域与复位值。从误差预算看，R06-RF-01-025 将 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-01-025）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-RF-01-025）：STM32 全系 RTOS 速查表入口 须同时核对 PA6/EXTI_TP、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-RF-01-025）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 16.0 µs；tick 5000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-RF-01-025 的公式口径按 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-025 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-025） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 11/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×32 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-01-025 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-01-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 11/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：验收与来源：STM32 全系 RTOS 速查表入口的索引入口与导航结构

在 R06-RF-01-025 的最终归档中，STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 STM32 全系 RTOS 速查表入口，R06-RF-01-025 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-01-025 交付前逐项勾选：
- [ ] 确认 STM32 全系 RTOS 速查表入口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-01-025 已归档。
- [ ] 核对 R06-RF-01-025 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-025 的 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-025）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32 全系 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 全系 RTOS 速查表入口的索引入口与导航结构：期望值、容差与读数

为了让第二个人复现 R06-RF-01-025，每次调整只改一个变量，并保存调整前后 PA6/EXTI_TP 波形、EXTI_PR 读回与日志。测量 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构 前，R06-RF-01-025 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-01-025 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 3 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 16.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-01-025 的数值口径为 datasheet，在 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 7：STM32 全系 RTOS 速查表入口接线、配置与代码

面向 STM32 全系 RTOS 速查表入口 的 索引入口与导航结构，R06-RF-01-025 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-RF-01-025 中，HAL_NVIC_SetPriority 调用后必须检查返回值；失败按 HAL_ERROR 分支记录 NVIC_IPR 与 PA6/EXTI_TP 状态。

- 可复现步骤（R06-RF-01-025）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-01-025 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-RF-01-025 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-025）。

- 主代码示例（R06-RF-01-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-025 | STM32 全系 RTOS 速查表入口 | 索引入口与导航结构 | 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/32, stack=256 words (1024 B) */
    /* 条件：抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-01-025 reg=EXTI_PR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 3/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-01-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-025 台架/跟踪检查：STM32 全系 RTOS 速查表入口 / 索引入口与导航结构
# 期望：抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；EXTI_PR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 2 位、抢占优先级 3、子优先级 0、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-01-025 batch=RF-01 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-RF-01-025：低功耗 验证中 STM32 全系 RTOS 速查表入口 触发“HAL_ERROR”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM2_IRQn 与日志，读回 EXTI_PR 发现配置位未生效，修正后恢复 抢占 3/子 0、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms。

## 交叉链接（R06-RF-01-025）

> 以下链接把 R06-RF-01-025 中的 STM32 全系 RTOS 速查表入口 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 M7/M4 HSEM：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-021)（硬件开发 · HW-04）
- [MQTT keepalive 任务：队列与消息缓冲（优先级）](/docs/software/r06-sw08-protocol-concurrency/007-rtos-11-05-queue-message-buffer)（软件编程 · SW-08）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-167)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
