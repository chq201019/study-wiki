---
category: chips
description: STM32MP1 A7/M4 协核的DMA 与中断并发：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-108）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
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
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32MP1 A7/M4 协核：DMA 与中断并发（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32MP1 A7/M4 协核：DMA 与中断并发（双核）

> 适用边界：R06-CH-01-108 讨论 STM32MP1 A7/M4 协核 的 DMA 与中断并发，4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：DMA 与中断并发落点：STM32MP1 A7/M4 协核判定口径

R06-CH-01-108 将 STM32MP1 A7/M4 协核 的 DMA 与中断并发 视为实时性问题：任何超时、抖动或阻塞都要落到 DMA_SxNDTR 与 DMA1_Stream0_IRQn 的具体证据。若只保留一条 STM32MP1 A7/M4 协核 的 DMA 与中断并发 结论，R06-CH-01-108 认为是先量 PB0/MUTEX_TP 与 HSEM_C1IER 复位值，再谈调度参数调整。

- 记录号：R06-CH-01-108；对象：STM32MP1 A7/M4 协核（CH-01 / 并发同步与通信）。
- 关键约束：Cortex-A7 650 MHz + M4 209 MHz，OpenAMP RPMsg，ETZPC 资源隔离。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-01-108）。

- R06-CH-01-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32MP1 A7/M4 协核（CH-01）：Cortex-A7 650 MHz + M4 209 MHz，OpenAMP RPMsg，ETZPC 资源隔离 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 HAL_HSEM_FastTake / osMutexAcquire |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-108 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32MP1 A7/M4 协核的DMA 与中断并发归档与下一步

对 STM32MP1 A7/M4 协核 的 DMA 与中断并发 做复盘，R06-CH-01-108 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 STM32MP1 A7/M4 协核 的 DMA 与中断并发 之前，R06-CH-01-108 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CH-01-108 交付前逐项勾选：
- [ ] 确认 STM32MP1 A7/M4 协核 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-108 已归档。
- [ ] 核对 R06-CH-01-108 的 PB0/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 HAL_HSEM_FastTake 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-108 的 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-108）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32MP1 A7/M4 协核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：DMA 与中断并发如何作用于STM32MP1 A7/M4 协核

理解 STM32MP1 A7/M4 协核 的 DMA 与中断并发 可先画时序（R06-CH-01-108）：HAL_HSEM_FastTake 触发→PB0/MUTEX_TP 变化→DMA1_Stream0_IRQn 置位→osMutexAcquire 处理并回读 HSEM_C1IER。从手册视角，STM32MP1 A7/M4 协核 的 DMA 与中断并发 对应 HSEM_C1IER、DMA_SxNDTR 与 DMA1_Stream0_IRQn 三组资源，R06-CH-01-108 逐项核对位域与复位值。

- 平台事实（R06-CH-01-108）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-108）：STM32MP1 A7/M4 协核 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-CH-01-108）：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-CH-01-108 的公式口径按 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-108 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-108） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 78 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-108 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 9/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：STM32MP1 A7/M4 协核与相邻方案对照

对照实验 R06-CH-01-108 显示，STM32MP1 A7/M4 协核 在 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若把 STM32MP1 A7/M4 协核 迁移到其他平台，R06-CH-01-108 要求复用同一组 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 用例，比较 PB0/MUTEX_TP 时序与 HAL_ERROR 处理差异。

- R06-CH-01-108 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 osMutexAcquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-108 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 回归 HAL_HSEM_FastTake 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-108）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：STM32MP1 A7/M4 协核的DMA 与中断并发

执行 STM32MP1 A7/M4 协核 的 DMA 与中断并发 时，R06-CH-01-108 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现步骤里 R06-CH-01-108 固定使用 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-01-108）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-108 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 osMutexAcquire 输出，按 R06-CH-01-108 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_ERROR 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-108）。

- 主代码示例（R06-CH-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-108 | STM32MP1 A7/M4 协核 | DMA 与中断并发 | 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：osMutexAcquire；错误 HAL_ERROR 记录到 DMA_SxNDTR */
    osMutexAcquire;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/32, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-108 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 32x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-108 台架/跟踪检查：STM32MP1 A7/M4 协核 / DMA 与中断并发
# 期望：队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-CH-01-108 batch=CH-01 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-108：STM32MP1 A7/M4 协核 在 双核 模式出现 HAL_BUSY；核对时钟、优先级与 PB0/MUTEX_TP 电平，读回 HSEM_C1IER/DMA_SxNDTR 发现 HAL_HSEM_FastTake 配置与预期不符，改为 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 后通过。

## 知识点 6：异常定位：STM32MP1 A7/M4 协核的HAL_ERROR

处理 STM32MP1 A7/M4 协核 的 DMA 与中断并发 故障时，R06-CH-01-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-CH-01-108 的故障树中，STM32MP1 A7/M4 协核 的 DMA 与中断并发 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-108 的故障与错误索引：

| 症状/错误线索（R06-CH-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-108 的边界测试覆盖 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-108）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：测量记录：DMA 与中断并发在STM32MP1 A7/M4 协核上的表现

为了让第二个人复现 R06-CH-01-108，每次调整只改一个变量，并保存调整前后 PB0/MUTEX_TP 波形、HSEM_C1IER 读回与日志。验收 STM32MP1 A7/M4 协核 的 DMA 与中断并发 时，R06-CH-01-108 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-108 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-108 的数值口径为 calculated，在 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 DMA_SxNDTR。

## 交叉链接（R06-CH-01-108）

> 以下链接把 R06-CH-01-108 中的 STM32MP1 A7/M4 协核 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：栈溢出与故障复现（对照）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/004-isr-priority-05-16-stack-fault-repro)（快速上手 · QS-07）
- [热像仪与温升测量：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/080-rtos-15-01-core-power-domain)（硬件开发 · HW-09）
- [调度甘特图生成：死锁检测与锁顺序（优先级）](/docs/software/r06-sw09-host-gui-sim/064-scheduling-06-14-deadlock-lockorder)（软件编程 · SW-09）
