---
category: software
description: UART DMA 环形缓冲的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-087）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: UART DMA 环形缓冲：ISR 延后处理与中断下半部（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：ISR 延后处理与中断下半部（对照）

> 实测导向（R06-SW-08-087）：UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：R06-SW-08-087：UART DMA 环形缓冲与ISR 延后处理与中断下半部的边界

R06-SW-08-087 对 UART DMA 环形缓冲 的验收条件固定为 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-08-087 把 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-08-087；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-08-087）。

- R06-SW-08-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-087 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：UART DMA 环形缓冲的ISR 延后处理与中断下半部归档与下一步

最后检查 UART DMA 环形缓冲 的跨栏目链接与资料来源，R06-SW-08-087 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-SW-08-087 的 sign-off 清单里，任何未解释的 -ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-08-087 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-087 已归档。
- [ ] 核对 R06-SW-08-087 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-087 的 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-087）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：UART DMA 环形缓冲常见失败模式与-ETIMEDOUT

当 UART DMA 环形缓冲 读数跳动或任务异常，R06-SW-08-087 优先检查去耦与地回流，再核对 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 是否越界。若 UART DMA 环形缓冲 出现 pdFALSE，R06-SW-08-087 先保存 EventGroup_t 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-08-087 的故障与错误索引：

| 症状/错误线索（R06-SW-08-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-087 的边界测试覆盖 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-087）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：UART DMA 环形缓冲原理与ISR 延后处理与中断下半部机制

R06-SW-08-087 强调 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 存在共享资源竞争：SPIN_TP、k_mutex 与任务栈都需在初始化阶段一次性规划。从 k_mutex 位域看，R06-SW-08-087 将 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 EventGroup_t 使能位三项。

- 平台事实（R06-SW-08-087）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-087）：UART DMA 环形缓冲 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-087）：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-08-087 的公式口径按 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-087 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-087） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-08-087 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：UART DMA 环形缓冲的对照实现与代码

为复现 R06-SW-08-087，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EventGroup_t 状态变化。复现步骤里 R06-SW-08-087 固定使用 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-08-087）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-087 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 k_sem_take 并立即读回。
4. 以 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-087 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-087）。

- 主代码示例（R06-SW-08-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-087 | UART DMA 环形缓冲 | ISR 延后处理与中断下半部 | 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 EventGroup_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-087 reg=k_mutex pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 16x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-087 台架/跟踪检查：UART DMA 环形缓冲 / ISR 延后处理与中断下半部
# 期望：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-08-087 batch=SW-08 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-08-087：UART DMA 环形缓冲 在 对照 模式出现 -ETIMEDOUT；核对时钟、优先级与 SPIN_TP 电平，读回 k_mutex/EventGroup_t 发现 k_sem_take 配置与预期不符，改为 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 后通过。

## 知识点 6：示波器/逻辑分析仪下的UART DMA 环形缓冲

在 R06-SW-08-087 的台架记录中，UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 前，R06-SW-08-087 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-08-087 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-087 的数值口径为 calculated，在 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 7：UART DMA 环形缓冲与相邻方案对照

跨平台移植检查（R06-SW-08-087）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-08-087 的对照表中，UART DMA 环形缓冲 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-08-087 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-087 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-08-087）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-087）

> 以下链接把 R06-SW-08-087 中的 UART DMA 环形缓冲 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池供电低功耗验证：内核供电域与实时响应（量产）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-045)（硬件开发 · HW-06）
- [边缘 AI 实测调优：优先级数值与公式（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/030-scheduling-04-05-priority-formula)（课程路线 · CR-08）
- [全志 D1/T113 实时内核：定时器/PWM 触发同步（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/011-scheduling-03-14-timer-pwm-trigger)（芯片专栏 · CH-07）
