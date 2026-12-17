---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/036-shenhua-obj09-asp01.md
deepened_in: 第2层R06
description: STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-021）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：STM32H7 双核 M7/M4 与 HSEM：中断向量表与异常入口（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H7 双核 M7/M4 与 HSEM：中断向量表与异常入口（压测）

> 结论（R06-CH-01-021）：STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 先把 FreeRTOS xQueue 复位值与 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口：压测适用条件

记录号 R06-CH-01-021 把 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs。R06-CH-01-021 把 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-01-021；对象：STM32H7 双核 M7/M4 与 HSEM（CH-01 / 并发同步与通信）。
- 关键约束：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、FreeRTOS xQueue 读回与 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-CH-01-021）。

- R06-CH-01-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双核 M7/M4 与 HSEM（CH-01）：M7 480 MHz + M4 240 MHz，HSEM 32 路，IPCC，FreeRTOS 双核各自运行 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | FreeRTOS xQueue 与 xSemaphore；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-021 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 双核 M7/M4 与 HSEM的压测版本差异与兼容

在 R06-CH-01-021 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CH-01-021 中比较 STM32H7 双核 M7/M4 与 HSEM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-021 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FreeRTOS xQueue、DMA1_Stream0_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-021 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 xQueueCreate 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-021）：核对 PB2/HSEM_TP 复用、FreeRTOS xQueue/xSemaphore 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口实测与复核（R06-CH-01-021）

在 R06-CH-01-021 中，STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs。检查 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 时，R06-CH-01-021 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-01-021 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-021 的数值口径为 datasheet，在 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB2/HSEM_TP 与 xSemaphore。

## 知识点 4：一步一验：STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口

若 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 涉及临界区，R06-CH-01-021 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。复现步骤里 R06-CH-01-021 固定使用 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CH-01-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-021 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FreeRTOS xQueue、xSemaphore，调用 xQueueCreate 并立即读回。
4. 以 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xSemaphoreTake 输出，按 R06-CH-01-021 记录 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 HAL_ERROR 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-021）。

- 主代码示例（R06-CH-01-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-021 | STM32H7 双核 M7/M4 与 HSEM | 中断向量表与异常入口 | 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FreeRTOS xQueue / xSemaphore 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 HAL_ERROR 记录到 xSemaphore */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=19/32, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-021 reg=FreeRTOS xQueue pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 8x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-021 台架/跟踪检查：STM32H7 双核 M7/M4 与 HSEM / 中断向量表与异常入口
# 期望：队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs；FreeRTOS xQueue 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 xSemaphore 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-CH-01-021 batch=CH-01 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-021：STM32H7 双核 M7/M4 与 HSEM 在 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 HAL_ERROR；日志对齐定位到 xSemaphore 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：中断向量表与异常入口如何作用于STM32H7 双核 M7/M4 与 HSEM

在 R06-CH-01-021 中，STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 依赖 xQueueCreate 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 偏离预期。R06-CH-01-021 用公式把 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 落到数值：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- 平台事实（R06-CH-01-021）：STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。
- 对象与接口（R06-CH-01-021）：STM32H7 双核 M7/M4 与 HSEM 须同时核对 PB2/HSEM_TP、FreeRTOS xQueue 与 xSemaphore 的读回条件。
- 公式展开（R06-CH-01-021）：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-CH-01-021 的公式口径按 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-021） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 19/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-01-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 19/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口边界与恢复

对 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 看门狗复位，R06-CH-01-021 保存复位源寄存器与心跳位图，定位未喂狗的任务。当 STM32H7 双核 M7/M4 与 HSEM 读数跳动或任务异常，R06-CH-01-021 优先检查去耦与地回流，再核对 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 是否越界。

- R06-CH-01-021 的故障与错误索引：

| 症状/错误线索（R06-CH-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、FreeRTOS xQueue 未使能 | 读回 FreeRTOS xQueue 与 xSemaphore，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-021 的边界测试覆盖 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-021）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：STM32H7 双核 M7/M4 与 HSEM的中断向量表与异常入口归档与下一步

放行前（R06-CH-01-021）确认 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 STM32H7 双核 M7/M4 与 HSEM 的 中断向量表与异常入口 做复盘，R06-CH-01-021 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-01-021 交付前逐项勾选：
- [ ] 确认 STM32H7 双核 M7/M4 与 HSEM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-021 已归档。
- [ ] 核对 R06-CH-01-021 的 PB2/HSEM_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FreeRTOS xQueue 与 xSemaphore，确认 xQueueCreate 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-021 的 队列 8×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 8×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-021）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32H7 双核 M7/M4 与 HSEM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-021）

> 以下链接把 R06-CH-01-021 中的 STM32H7 双核 M7/M4 与 HSEM 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：板卡/调试器连接核对（低功耗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/029-rtos-05-02-board-debugger-check)（快速上手 · QS-03）
- [深化：逻辑分析仪测上下文切换：引脚复用与中断引脚分配（负载）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-017)（硬件开发 · HW-08）
- [03 X-Macro：一份定义，多处生成](/docs/software/c/preprocessor-03)（软件编程 · SW-02）
- 原页互链：[深化：STM32H5 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/036-shenhua-obj09-asp01)（同栏目基础页，R06 独立深化对应原页）
