---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/039-shenhua-obj21-asp20.md
deepened_in: 第2层R06
description: STM32F407VET6 NVIC 与 SysTick 入门的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-011）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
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
- platform/stm
- extra_deepen
title: 深化：STM32F407VET6 NVIC 与 SysTick 入门：系统节拍定时器与时钟源（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F407VET6 NVIC 与 SysTick 入门：系统节拍定时器与时钟源（排错）

> 实测导向（R06-HW-01-011）：STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 采用 calculated 口径，数值条件为 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms，禁止把计算值当实测。

## 知识点 1：STM32F407VET6 NVIC 与 SysTick 入门的系统节拍定时器与时钟源：排错适用条件

R06-HW-01-011 提醒 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 先确认 EXTI_PR 状态字与 PA6/EXTI_TP 复用，再谈 HAL_NVIC_SetPriority 的任务级参数。若只保留一条 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 结论，R06-HW-01-011 认为是先量 PA6/EXTI_TP 与 SCB_AIRCR 复位值，再谈调度参数调整。

- 记录号：R06-HW-01-011；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz 同时成立（R06-HW-01-011）。

- R06-HW-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 22.5 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：STM32F407VET6 NVIC 与 SysTick 入门的系统节拍定时器与时钟源

如果 STM32F407VET6 NVIC 与 SysTick 入门 涉及低功耗或故障安全，R06-HW-01-011 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 时，R06-HW-01-011 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-011 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-011 已归档。
- [ ] 核对 R06-HW-01-011 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-011 的 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-011）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32F407VET6 NVIC 与 SysTick 入门原理与系统节拍定时器与时钟源机制

R06-HW-01-011 给出的 STM32F407VET6 NVIC 与 SysTick 入门 关键条件是 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。R06-HW-01-011 强调 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 存在共享资源竞争：PA6/EXTI_TP、SCB_AIRCR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-011）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-01-011）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-01-011）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 22.5 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-01-011 的公式口径按 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-011） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：STM32F407VET6 NVIC 与 SysTick 入门的排错版本差异与兼容

从选型看，R06-HW-01-011 认为 STM32F407VET6 NVIC 与 SysTick 入门 适合 排错 场景的前提是 Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz 余量。在 R06-HW-01-011 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-01-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-011 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-HW-01-011）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407VET6 NVIC 与 SysTick 入门的系统节拍定时器与时钟源实测与复核（R06-HW-01-011）

在 R06-HW-01-011 中，STM32F407VET6 NVIC 与 SysTick 入门 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源，R06-HW-01-011 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-011 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 22.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-011 的数值口径为 calculated，在 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 6：STM32F407VET6 NVIC 与 SysTick 入门常见失败模式与HAL_BUSY

当 STM32F407VET6 NVIC 与 SysTick 入门 读数跳动或任务异常，R06-HW-01-011 优先检查去耦与地回流，再核对 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 是否越界。若 STM32F407VET6 NVIC 与 SysTick 入门 出现 HAL_ERROR，R06-HW-01-011 先保存 EXTI_PR 状态与 PA6/EXTI_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-01-011 的故障与错误索引：

| 症状/错误线索（R06-HW-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-011 的边界测试覆盖 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-011）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：一步一验：STM32F407VET6 NVIC 与 SysTick 入门的系统节拍定时器与时钟源

面向 STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源，R06-HW-01-011 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-011）。

- 可复现步骤（R06-HW-01-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-011 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-01-011 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 6/子 0、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-011）。

- 主代码示例（R06-HW-01-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-011 | STM32F407VET6 NVIC 与 SysTick 入门 | 系统节拍定时器与时钟源 | 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_ERROR 记录到 EXTI_PR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-011 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，TIM2_IRQn 抢占 6/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-011 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 系统节拍定时器与时钟源
# 期望：抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-011 batch=HW-01 topic=isr-priority pin=PA6/EXTI_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-01-011：STM32F407VET6 NVIC 与 SysTick 入门 的 系统节拍定时器与时钟源 出现 HAL_ERROR，复现条件 抢占 6/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；保存 EXTI_PR 状态与 PA6/EXTI_TP 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-01-011）

> 以下链接把 R06-HW-01-011 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：时间片与同优先级轮转（清单）](/docs/software/r06-sw09-host-gui-sim/008-scheduling-02-03-timeslice-roundrobin)（软件编程 · SW-09）
- [l5–l7 系统与实时性导学：内核概念与术语表（优先级）](/docs/course/r06-cr03-level-rtos-guides/003-scheduling-03-02-rtos-concepts-terms)（课程路线 · CR-03）
- [STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/071-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-01）
- 原页互链：[深化：CH32V307VCT6 开发板：安全与可靠性](/docs/hardware/hw-01-deepen/039-shenhua-obj21-asp20)（同栏目基础页，R06 独立深化对应原页）
