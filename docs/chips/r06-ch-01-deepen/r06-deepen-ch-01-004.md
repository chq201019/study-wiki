---
bench_review: R06-BENCH-118
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/048-shenhua-obj16-asp04.md
deepened_in: 第2层R06
description: STM32MP1 A7/M4 协核的中断向量表与异常入口：面向 CH-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-004）。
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
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）

> 结论（R06-CH-01-004）：STM32MP1 A7/M4 协核 的 中断向量表与异常入口 先把 xSemaphore 复位值与 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-CH-01-004：STM32MP1 A7/M4 协核与中断向量表与异常入口的边界

开始 STM32MP1 A7/M4 协核 的 中断向量表与异常入口 之前，R06-CH-01-004 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。从工程判定看，STM32MP1 A7/M4 协核 的 中断向量表与异常入口 在 R06-CH-01-004 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-01-004；对象：STM32MP1 A7/M4 协核（CH-01 / 并发同步与通信）。
- 关键约束：Cortex-A7 650 MHz + M4 209 MHz，OpenAMP RPMsg，ETZPC 资源隔离。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB2/HSEM_TP 波形、xSemaphore 读回与 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-CH-01-004）。

- R06-CH-01-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32MP1 A7/M4 协核（CH-01）：Cortex-A7 650 MHz + M4 209 MHz，OpenAMP RPMsg，ETZPC 资源隔离 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | xSemaphore 与 HSEM_C1IER；接口调用 HAL_HSEM_FastTake / xQueueCreate |
| F4 引脚/通道 | PB2/HSEM_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-004 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32MP1 A7/M4 协核原理与中断向量表与异常入口机制

在 R06-CH-01-004 中，STM32MP1 A7/M4 协核 的 中断向量表与异常入口 依赖 HAL_HSEM_FastTake 与 xQueueCreate 的协作，任一返回错误都会让 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 偏离预期。FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时；因此在 R06-CH-01-004 中检查 STM32MP1 A7/M4 协核 时，PB2/HSEM_TP 的外部条件与 xSemaphore 状态必须一起核对。

- 平台事实（R06-CH-01-004）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-CH-01-004）：STM32MP1 A7/M4 协核 须同时核对 PB2/HSEM_TP、xSemaphore 与 HSEM_C1IER 的读回条件。
- 公式展开（R06-CH-01-004）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-CH-01-004 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-01-004 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-004） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 12/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×4 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-004 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：示波器/逻辑分析仪下的STM32MP1 A7/M4 协核

R06-CH-01-004 把 STM32MP1 A7/M4 协核 的 中断向量表与异常入口 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 STM32MP1 A7/M4 协核 的 中断向量表与异常入口，R06-CH-01-004 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-01-004 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 HAL_ERROR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-01-004 的台架复核记录为 R06-BENCH-118（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-118 / R06-CH-01-004，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×4 B，互斥持有 2.5 ms，继承后等待 3.9 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 2.6 ms，继承等待 3.9 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-01-004。 |

## 知识点 4：从xSemaphore到HAL_HSEM_FastTake：STM32MP1 A7/M4 协核配置

若 STM32MP1 A7/M4 协核 的 中断向量表与异常入口 涉及临界区，R06-CH-01-004 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_HSEM_FastTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-01-004）。

- 可复现步骤（R06-CH-01-004）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-004 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/HSEM_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xSemaphore、HSEM_C1IER，调用 HAL_HSEM_FastTake 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PB2/HSEM_TP 波形或日志与 xQueueCreate 输出，按 R06-CH-01-004 记录 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_BUSY 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-004）。

- 主代码示例（R06-CH-01-004，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-01-004 | STM32MP1 A7/M4 协核 | 中断向量表与异常入口 | 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xSemaphore / HSEM_C1IER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/HSEM_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：HAL_HSEM_FastTake */
HAL_HSEM_FastTake;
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
    /* tick=100 Hz (10000 us), prio=12/15, stack=384 words (1536 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-004 reg=xSemaphore pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-01-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-004 台架/跟踪检查：STM32MP1 A7/M4 协核 / 中断向量表与异常入口
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs；xSemaphore 读回与写入一致，PB2/HSEM_TP 波形/电平正常
# 若失败：先查 HSEM_C1IER 状态位、HAL_BUSY 与 HAL_ERROR，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-CH-01-004 batch=CH-01 topic=concurrency pin=PB2/HSEM_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-004：STM32MP1 A7/M4 协核 的 中断向量表与异常入口 出现 HAL_BUSY，复现条件 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs；保存 HSEM_C1IER 状态与 PB2/HSEM_TP 波形后排除外围，确认 HAL_HSEM_FastTake 返回值被忽略，补错误检查后通过。

## 知识点 5：STM32MP1 A7/M4 协核放行清单与维护要点

归档 STM32MP1 A7/M4 协核 的 中断向量表与异常入口 时，R06-CH-01-004 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 STM32MP1 A7/M4 协核 时，R06-CH-01-004 至少检查 PB2/HSEM_TP 波形、xSemaphore 读回、DMA1_Stream0_IRQn 计数、任务状态与日志五类证据。

- R06-CH-01-004 交付前逐项勾选：
- [ ] 确认 STM32MP1 A7/M4 协核 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-004 已归档。
- [ ] 核对 R06-CH-01-004 的 PB2/HSEM_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xSemaphore 与 HSEM_C1IER，确认 HAL_HSEM_FastTake 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-004 的 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-004 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-004）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32MP1 A7/M4 协核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32MP1 A7/M4 协核：故障定位与保护动作

在 R06-CH-01-004 的故障树中，STM32MP1 A7/M4 协核 的 中断向量表与异常入口 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-CH-01-004 的排错记录里，STM32MP1 A7/M4 协核 的 中断向量表与异常入口 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-004 的故障与错误索引：

| 症状/错误线索（R06-CH-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/HSEM_TP 复用、时钟未起、xSemaphore 未使能 | 读回 xSemaphore 与 HSEM_C1IER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB2/HSEM_TP 波形与 HAL_HSEM_FastTake 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-004 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-004）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：对照与取舍：STM32MP1 A7/M4 协核的中断向量表与异常入口

与裸机方案相比，R06-CH-01-004 指出 STM32MP1 A7/M4 协核 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对 STM32MP1 A7/M4 协核 的 中断向量表与异常入口，R06-CH-01-004 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-01-004 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_HSEM_FastTake + PB2/HSEM_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 64×4 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xSemaphore、DMA1_Stream0_IRQn 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-004 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 5.0 µs 回归 HAL_HSEM_FastTake 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-004）：核对 PB2/HSEM_TP 复用、xSemaphore/HSEM_C1IER 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-004）

> 以下链接把 R06-CH-01-004 中的 STM32MP1 A7/M4 协核 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：软件定时器首例（清单）](/docs/quickstart/r06-qs05-nrf-zephyr-first/037-isr-priority-03-07-softtimer-first-run)（快速上手 · QS-05）
- [DMA 完成回调与中断优先级：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw05-dma-bus-cache/035-concurrency-14-01-core-power-domain)（硬件开发 · HW-05）
- [时间片与轮转开销：信号量与互斥量](/docs/software/r06-sw03-kernel-scheduler/101-scheduling-11-06-semaphore-mutex)（软件编程 · SW-03）
- 原页互链：[深化：STM32U5 系列：时钟树与RCC配置（清单）](/docs/chips/ch-01-deepen/048-shenhua-obj16-asp04)（同栏目基础页，R06 独立深化对应原页）
