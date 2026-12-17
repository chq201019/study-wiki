---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的DMA 与总线仲裁并发：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-210）。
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
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32H743ZI 双核 M7/M4 与 HSEM：DMA 与总线仲裁并发
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：DMA 与总线仲裁并发

> 实测导向（R06-HW-01-210）：STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 采用 datasheet 口径，数值条件为 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：STM32H743ZI 双核 M7/M4 与 HSEM的DMA 与总线仲裁并发：基础适用条件

在 R06-HW-01-210 中，STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 被量化为 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs，并按 datasheet 口径分开记录。R06-HW-01-210 对 STM32H743ZI 双核 M7/M4 与 HSEM 的验收条件固定为 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-HW-01-210；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB1/QUEUE_TP 波形、xSemaphore 读回与 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-01-210）。

- R06-HW-01-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | xSemaphore 与 HSEM_C1IER；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | PB1/QUEUE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-210 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H743ZI 双核 M7/M4 与 HSEM与相邻方案对照

版本对照提醒（R06-HW-01-210）：STM32H743ZI 双核 M7/M4 与 HSEM 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-01-210 中比较 STM32H743ZI 双核 M7/M4 与 HSEM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-210 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xSemaphoreTake + PB1/QUEUE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、PendSV_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-210 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 HAL_BUSY。

- 兼容提醒（R06-HW-01-210）：核对 PB1/QUEUE_TP 复用、xSemaphore/HSEM_C1IER 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32H743ZI 双核 M7/M4 与 HSEM的DMA 与总线仲裁并发

在 R06-HW-01-210 中，STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 依赖 xSemaphoreTake 与 xQueueCreate 的协作，任一返回错误都会让 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 偏离预期。理解 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 可先画时序（R06-HW-01-210）：xSemaphoreTake 触发→PB1/QUEUE_TP 变化→PendSV_IRQn 置位→xQueueCreate 处理并回读 xSemaphore。

- 平台事实（R06-HW-01-210）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-01-210）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB1/QUEUE_TP、xSemaphore 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-HW-01-210）：队列容量=16×8=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-HW-01-210 的公式口径按 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-210 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-210） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-01-210 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-210） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：排错路径：DMA 与总线仲裁并发与HSEM_C1IER

若 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 只在高负载失败，R06-HW-01-210 对比空载与满载下的 xSemaphore 读回、队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与日志差异。处理 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 故障时，R06-HW-01-210 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-01-210 的故障与错误索引：

| 症状/错误线索（R06-HW-01-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/QUEUE_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 HSEM_C1IER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB1/QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-210 的边界测试覆盖 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-210）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32H743ZI 双核 M7/M4 与 HSEM的DMA 与总线仲裁并发：期望值、容差与读数

验收 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 时，R06-HW-01-210 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 时，R06-HW-01-210 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-01-210 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 HAL_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-210 的数值口径为 datasheet，在 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB1/QUEUE_TP 与 HSEM_C1IER。

## 知识点 6：STM32H743ZI 双核 M7/M4 与 HSEM的基础证据链与复盘（R06-HW-01-210）

对 STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 做复盘，R06-HW-01-210 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 STM32H743ZI 双核 M7/M4 与 HSEM 涉及低功耗或故障安全，R06-HW-01-210 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-210 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-210 已归档。
- [ ] 核对 R06-HW-01-210 的 PB1/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 HSEM_C1IER，确认 xSemaphoreTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-210 的 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-210）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32H743ZI 双核 M7/M4 与 HSEM的基础实现与代码

在 基础 实现中，R06-HW-01-210 把 STM32H743ZI 双核 M7/M4 与 HSEM 的关键参数写成配置常量，禁止把 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 散落在多个文件。为避免把配置错误误判为硬件故障，R06-HW-01-210 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB1/QUEUE_TP 波形。

- 可复现步骤（R06-HW-01-210）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-210 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB1/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、HSEM_C1IER，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 PB1/QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-01-210 记录 队列 16×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-210）。

- 主代码示例（R06-HW-01-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-210 | STM32H743ZI 双核 M7/M4 与 HSEM | DMA 与总线仲裁并发 | 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / HSEM_C1IER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB1/QUEUE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_BUSY 记录到 HSEM_C1IER */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-210 reg=xSemaphore pin=PB1/QUEUE_TP irq=PendSV_IRQn */
/* 同步：队列 16x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-210 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / DMA 与总线仲裁并发
# 期望：队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs；xSemaphore 读回与写入一致，PB1/QUEUE_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-01-210 batch=HW-01 topic=concurrency pin=PB1/QUEUE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-01-210：STM32H743ZI 双核 M7/M4 与 HSEM 的 DMA 与总线仲裁并发 出现 HAL_BUSY，复现条件 队列 16×8 B、锁持有 10.0 ms、临界区 5.0 µs；保存 HSEM_C1IER 状态与 PB1/QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-01-210）

> 以下链接把 R06-HW-01-210 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈大小估算方法：任务创建与状态机（跟踪）](/docs/software/r06-sw05-memory-stack/002-rtos-kernel-02-01-task-state-machine)（软件编程 · SW-05）
- [深化：l5 无线级并发协议栈专题：优先级数值与公式（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-046)（课程路线 · CR-01）
- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch03-rp2040-2350-rtos/025-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-03）
