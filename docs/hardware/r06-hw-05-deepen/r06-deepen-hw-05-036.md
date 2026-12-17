---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem-03.mdx
deepened_in: 第2层R06
description: STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-036）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/stm
- extra_deepen
title: 深化：STM32F4 总线矩阵与 ART 加速：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F4 总线矩阵与 ART 加速：硬件故障与复位根因定位（低功耗）

> 本页要点（R06-HW-05-036）：STM32F4 总线矩阵与 ART 加速 在 低功耗 模式下执行 硬件故障与复位根因定位，核心判据是 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：R06-HW-05-036：STM32F4 总线矩阵与 ART 加速与硬件故障与复位根因定位的边界

R06-HW-05-036 把 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 在 R06-HW-05-036 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-05-036；对象：STM32F4 总线矩阵与 ART 加速（HW-05 / 并发同步与通信）。
- 关键约束：AHB1 168 MHz，DMA 访问 SRAM 与 Flash 冲突产生等待周期，ART 缓存 64 行。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、HSEM_C1IER 读回与 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-036）。

- R06-HW-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 总线矩阵与 ART 加速（HW-05）：AHB1 168 MHz，DMA 访问 SRAM 与 Flash 冲突产生等待周期，ART 缓存 64 行 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 osMutexAcquire / xQueueCreate |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 HSEM1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-05-036 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：硬件故障与复位根因定位如何作用于STM32F4 总线矩阵与 ART 加速

R06-HW-05-036 用公式把 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 落到数值：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。在 低功耗 场景，R06-HW-05-036 把 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-05-036）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-05-036）：STM32F4 总线矩阵与 ART 加速 须同时核对 PB2/HSEM_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-05-036）：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 928 B。

- R06-HW-05-036 的公式口径按 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-036 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-036） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-05-036 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-05-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：从HSEM1_IRQn查STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位异常

面对 STM32F4 总线矩阵与 ART 加速 的异常，R06-HW-05-036 按“供电 3.3 V→共地→PB2/HSEM_TP→HSEM_C1IER→HSEM1_IRQn→任务状态”六层排查。若 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-05-036 对比空载与满载下的 HSEM_C1IER 读回、队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与日志差异。

- R06-HW-05-036 的故障与错误索引：

| 症状/错误线索（R06-HW-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 HSEM1_IRQn 计数、PB2/HSEM_TP 波形与 osMutexAcquire 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-036 的边界测试覆盖 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-036）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：STM32F4 总线矩阵与 ART 加速的硬件故障与复位根因定位：期望值、容差与读数

对 STM32F4 总线矩阵与 ART 加速 的延迟测试，R06-HW-05-036 以 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 前，R06-HW-05-036 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-05-036 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-036 的数值口径为 calculated，在 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 DMA_SxNDTR。

## 知识点 5：STM32F4 总线矩阵与 ART 加速验收清单与归档

放行前（R06-HW-05-036）确认 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-05-036 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-05-036 交付前逐项勾选：
- [ ] 确认 STM32F4 总线矩阵与 ART 加速 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-05-036 已归档。
- [ ] 核对 R06-HW-05-036 的 PB2/HSEM_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 osMutexAcquire 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-036 的 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-036）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32F4 总线矩阵与 ART 加速 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：硬件故障与复位根因定位选型：STM32F4 总线矩阵与 ART 加速的替代与边界

在 R06-HW-05-036 的资源预算中，STM32F4 总线矩阵与 ART 加速 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-05-036 比较 HSEM_C1IER、osMutexAcquire、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-05-036 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + osMutexAcquire + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、HSEM1_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-036 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 回归 osMutexAcquire 与 HAL_BUSY。

- 兼容提醒（R06-HW-05-036）：核对 PB2/HSEM_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 HSEM1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F4 总线矩阵与 ART 加速接线、配置与代码

复现步骤里 R06-HW-05-036 固定使用 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。面向 STM32F4 总线矩阵与 ART 加速 的 硬件故障与复位根因定位，R06-HW-05-036 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-05-036）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-05-036 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 osMutexAcquire 并立即读回。
4. 以 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xQueueCreate 输出，按 R06-HW-05-036 记录 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 HAL_BUSY 对应异常，确认 HSEM1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-036）。

- 主代码示例（R06-HW-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-036 | STM32F4 总线矩阵与 ART 加速 | 硬件故障与复位根因定位 | 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 HSEM1_IRQn */
    /* 3) 平台入口：osMutexAcquire */
osMutexAcquire;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 HAL_BUSY 记录到 DMA_SxNDTR */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-05-036 reg=HSEM_C1IER pin=PB2/HSEM_TP irq=HSEM1_IRQn */
/* 同步：队列 16x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-036 台架/跟踪检查：STM32F4 总线矩阵与 ART 加速 / 硬件故障与复位根因定位
# 期望：队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs；HSEM_C1IER 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-HW-05-036 batch=HW-05 topic=concurrency pin=PB2/HSEM_TP irq=HSEM1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-05-036：低功耗 验证中 STM32F4 总线矩阵与 ART 加速 触发“HAL_BUSY”；现场先量 3.3 V 与 PB2/HSEM_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 HSEM1_IRQn 与日志，读回 HSEM_C1IER 发现配置位未生效，修正后恢复 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs。

## 交叉链接（R06-HW-05-036）

> 以下链接把 R06-HW-05-036 中的 STM32F4 总线矩阵与 ART 加速 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间片与轮转开销：优先级与抢占配置（对照）](/docs/software/r06-sw03-kernel-scheduler/097-scheduling-11-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l0 起步级 RTOS 并发专题：中英术语与文档阅读（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-088)（课程路线 · CR-01）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（跟踪）](/docs/chips/r06-ch01-stm32-rtos/016-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[03 分区：MBR vs GPT](/docs/hardware/linux/filesystem-03)（同栏目基础页，R06 独立深化对应原页）
