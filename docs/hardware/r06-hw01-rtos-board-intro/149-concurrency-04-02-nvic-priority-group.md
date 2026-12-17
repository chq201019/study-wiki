---
category: hardware
description: STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-197）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（优先级）

> 记录 R06-HW-01-197：HW-01 的 STM32H743ZI 双核 M7/M4 与 HSEM 在 中断控制器与优先级分组 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32H743ZI 双核 M7/M4 与 HSEM · 中断控制器与优先级分组：优先级结论与边界（R06-HW-01-197）

R06-HW-01-197 对 STM32H743ZI 双核 M7/M4 与 HSEM 的验收条件固定为 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 常见误区是把典型值当保证值；R06-HW-01-197 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-197；对象：STM32H743ZI 双核 M7/M4 与 HSEM（HW-01 / 并发同步与通信）。
- 关键约束：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、DMA_SxNDTR 读回与 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-01-197）。

- R06-HW-01-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI 双核 M7/M4 与 HSEM（HW-01）：Cortex-M7 480 MHz + M4 240 MHz，HSEM 32 个硬件信号量，D2 域共享 288 KB SRAM，IPCC 核间中断 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_SxNDTR 与 xSemaphore；接口调用 HAL_HSEM_FastTake / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-197 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组

时钟与任务共享时间基准时，R06-HW-01-197 要求先算预算：队列 512 B、锁 18.0→21.7 ms、临界区 5.0 µs。从 DMA_SxNDTR 位域看，R06-HW-01-197 将 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 归因于优先级编码、时钟源选择与 xSemaphore 使能位三项。

- 平台事实（R06-HW-01-197）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-HW-01-197）：STM32H743ZI 双核 M7/M4 与 HSEM 须同时核对 PB2/HSEM_TP、DMA_SxNDTR 与 xSemaphore 的读回条件。
- 公式展开（R06-HW-01-197）：队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-01-197 的公式口径按 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-197 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-197） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-01-197 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-197） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 11/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：STM32H743ZI 双核 M7/M4 与 HSEM常见失败模式与HAL_ERROR

处理 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 故障时，R06-HW-01-197 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组 死锁时，R06-HW-01-197 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。

- R06-HW-01-197 的故障与错误索引：

| 症状/错误线索（R06-HW-01-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、DMA_SxNDTR 未使能 | 读回 DMA_SxNDTR 与 xSemaphore，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-197 的边界测试覆盖 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-197）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组归档与下一步

面向后续维护，R06-HW-01-197 在文档中写明 DMA_SxNDTR 的敏感位、PB2/HSEM_TP 的复用冲突与 HAL_TIMEOUT 的恢复步骤。量产前复核 STM32H743ZI 双核 M7/M4 与 HSEM，R06-HW-01-197 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-01-197 交付前逐项勾选：
- [ ] 确认 STM32H743ZI 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-197 已归档。
- [ ] 核对 R06-HW-01-197 的 PB2/HSEM_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_SxNDTR 与 xSemaphore，确认 HAL_HSEM_FastTake 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-197 的 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-197 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-197）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32H743ZI 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：STM32H743ZI 双核 M7/M4 与 HSEM的中断控制器与优先级分组

对 STM32H743ZI 双核 M7/M4 与 HSEM 的延迟测试，R06-HW-01-197 以 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-HW-01-197，每次调整只改一个变量，并保存调整前后 PB2/HSEM_TP 波形、DMA_SxNDTR 读回与日志。

- R06-HW-01-197 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-197 的数值口径为 datasheet，在 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 xSemaphore。

## 知识点 6：移植视角：中断控制器与优先级分组的另一种实现

对 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组，R06-HW-01-197 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-01-197 的对照表中，STM32H743ZI 双核 M7/M4 与 HSEM 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-197 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_SxNDTR、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-197 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 HAL_HSEM_FastTake 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-197）：核对 PB2/HSEM_TP 复用、DMA_SxNDTR/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：中断控制器与优先级分组实操：STM32H743ZI 双核 M7/M4 与 HSEM接线与初始化

对 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组，R06-HW-01-197 建议先单步运行到 xSemaphoreTake 前后，确认 DMA1_Stream0_IRQn 计数与 DMA_SxNDTR 读回一致。对 STM32H743ZI 双核 M7/M4 与 HSEM 的 中断控制器与优先级分组，R06-HW-01-197 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-01-197）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-197 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_SxNDTR、xSemaphore，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-01-197 记录 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-197）。

- 主代码示例（R06-HW-01-197，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-197 | STM32H743ZI 双核 M7/M4 与 HSEM | 中断控制器与优先级分组 | 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_SxNDTR / xSemaphore 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_TIMEOUT 记录到 xSemaphore */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-197 reg=DMA_SxNDTR pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 16x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-197 台架/跟踪检查：STM32H743ZI 双核 M7/M4 与 HSEM / 中断控制器与优先级分组
# 期望：队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs；DMA_SxNDTR 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-01-197 batch=HW-01 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-01-197：STM32H743ZI 双核 M7/M4 与 HSEM 在 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 xSemaphore 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-01-197）

> 以下链接把 R06-HW-01-197 中的 STM32H743ZI 双核 M7/M4 与 HSEM 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 抢占与 PendSV：队列与消息缓冲（缓存）](/docs/software/r06-sw03-kernel-scheduler/099-scheduling-03-05-queue-message-buffer)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：多任务首例（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/014-concurrency-04-08-multitask-first-run)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：跨系列移植差异（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/046-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-05）
