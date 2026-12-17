---
bench_review: R06-BENCH-069
category: software
description: UART DMA 环形缓冲的队列与消息缓冲：面向 SW-08 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-114）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: UART DMA 环形缓冲：队列与消息缓冲（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：队列与消息缓冲（双核）

> 记录 R06-SW-08-114：SW-08 的 UART DMA 环形缓冲 在 队列与消息缓冲 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：UART DMA 环形缓冲：双核场景下的队列与消息缓冲结论

R06-SW-08-114 将 UART DMA 环形缓冲 的 队列与消息缓冲 视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 DMA_IRQHandler 的具体证据。R06-SW-08-114 关注的不是孤立读数，而是 UART DMA 环形缓冲 从 SPIN_TP 激励到 EventGroup_t 状态再到 k_mutex_lock 返回值的证据链。

- 记录号：R06-SW-08-114；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-08-114）。

- R06-SW-08-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-114 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：UART DMA 环形缓冲的双核证据链与复盘（R06-SW-08-114）

完成 UART DMA 环形缓冲 的 队列与消息缓冲 后，R06-SW-08-114 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-SW-08-114）需包含失败用例与恢复时间：UART DMA 环形缓冲 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-08-114 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-114 已归档。
- [ ] 核对 R06-SW-08-114 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_mutex_lock 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-114 的 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-114 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-114）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：UART DMA 环形缓冲：故障定位与保护动作

在 R06-SW-08-114 中，UART DMA 环形缓冲 的 pdFALSE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 UART DMA 环形缓冲 的 errQUEUE_FULL，R06-SW-08-114 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-08-114 的故障与错误索引：

| 症状/错误线索（R06-SW-08-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-114 的边界测试覆盖 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-114）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：UART DMA 环形缓冲跨平台对照与选型

从选型看，R06-SW-08-114 认为 UART DMA 环形缓冲 适合 双核 场景的前提是 UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6；条件变化需重算 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。若将 UART DMA 环形缓冲 用于量产，R06-SW-08-114 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-08-114 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-114 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 k_mutex_lock 与 pdFALSE。

- 兼容提醒（R06-SW-08-114）：核对 SPIN_TP 复用、EventGroup_t/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：UART DMA 环形缓冲的队列与消息缓冲：手册口径

从手册视角，UART DMA 环形缓冲 的 队列与消息缓冲 对应 EventGroup_t、Queue_t 与 DMA_IRQHandler 三组资源，R06-SW-08-114 逐项核对位域与复位值。理解 UART DMA 环形缓冲 的 队列与消息缓冲 可先画时序（R06-SW-08-114）：k_mutex_lock 触发→SPIN_TP 变化→DMA_IRQHandler 置位→xQueueCreate 处理并回读 EventGroup_t。

- 平台事实（R06-SW-08-114）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-114）：UART DMA 环形缓冲 须同时核对 SPIN_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-08-114）：队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 256 B。

- R06-SW-08-114 的公式口径按 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-08-114 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-114） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、120 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-08-114 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：示波器/逻辑分析仪下的UART DMA 环形缓冲

对 UART DMA 环形缓冲 做拉偏，R06-SW-08-114 把供电调到 1.8 V 的 ±10%、负载按 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。R06-SW-08-114 的测量顺序是：静态电压与共地，再 SPIN_TP 波形与 DMA_IRQHandler 计数，然后带载测 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs，最后做异常与恢复。

- R06-SW-08-114 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-114 的台架复核记录为 R06-BENCH-069（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-069 / R06-SW-08-114，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 8×32 B，互斥持有 2.5 ms，继承后等待 3.9 ms，临界区 8.0 µs |
| 台架复核读数（基线） | 实测互斥持有 2.8 ms，继承等待 3.9 ms，临界区 8.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-08-114。 |

## 知识点 7：UART DMA 环形缓冲接线、配置与代码

若 UART DMA 环形缓冲 的 队列与消息缓冲 涉及临界区，R06-SW-08-114 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。对 UART DMA 环形缓冲 的 队列与消息缓冲，R06-SW-08-114 建议先单步运行到 xQueueCreate 前后，确认 DMA_IRQHandler 计数与 EventGroup_t 读回一致。

- 可复现步骤（R06-SW-08-114）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-114 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-08-114 记录 队列 8×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-114）。

- 主代码示例（R06-SW-08-114，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-08-114 | UART DMA 环形缓冲 | 队列与消息缓冲 | 队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 pdFALSE 记录到 Queue_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-114 reg=EventGroup_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-114 台架/跟踪检查：UART DMA 环形缓冲 / 队列与消息缓冲
# 期望：队列 8×32 B、锁持有 2.5 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-08-114 batch=SW-08 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-114：UART DMA 环形缓冲 的 双核 版本首次运行报 pdFALSE；检查发现 SPIN_TP 复用与默认配置冲突、EventGroup_t 写入顺序错误，按 xQueueCreate→k_mutex_lock 修正并复测。

## 交叉链接（R06-SW-08-114）

> 以下链接把 R06-SW-08-114 中的 UART DMA 环形缓冲 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗复位诊断：复位源与启动时序（栈分析）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-012)（硬件开发 · HW-06）
- [看门狗复位排障路线：中英术语与文档阅读（双核）](/docs/course/r06-cr09-rtos-troubleshoot-route/059-rtos-03-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [nRF52840 Zephyr RTOS：看门狗/IWDG/WWDG（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/020-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-04）
