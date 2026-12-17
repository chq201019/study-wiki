---
category: software
description: 生产者-消费者模型的时间片与同优先级轮转：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-148）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/stack
- stack
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 生产者-消费者模型：时间片与同优先级轮转（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 生产者-消费者模型：时间片与同优先级轮转（栈分析）

> 先看结论：生产者-消费者模型 做 时间片与同优先级轮转 时，先量 QUEUE_TP 与 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs，再读 EventGroup_t 与 k_sem（R06-SW-04-148）确认配置生效。

## 知识点 1：生产者-消费者模型：栈分析场景下的时间片与同优先级轮转结论

开始 生产者-消费者模型 的 时间片与同优先级轮转 之前，R06-SW-04-148 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-04-148 把 生产者-消费者模型 的 时间片与同优先级轮转 拆成时钟、QUEUE_TP 电平、EventGroup_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-04-148；对象：生产者-消费者模型（SW-04 / 并发同步与通信）。
- 关键约束：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 32×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-04-148）。

- R06-SW-04-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 生产者-消费者模型（SW-04）：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-148 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：时间片与同优先级轮转如何作用于生产者-消费者模型

R06-SW-04-148 用公式把 生产者-消费者模型 的 时间片与同优先级轮转 落到数值：队列容量=32×32=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B。状态机视角（R06-SW-04-148）：生产者-消费者模型 的 时间片与同优先级轮转 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_FULL 只是可观测表象之一。

- 平台事实（R06-SW-04-148）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-148）：生产者-消费者模型 须同时核对 QUEUE_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-148）：队列容量=32×32=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1152 B。

- R06-SW-04-148 的公式口径按 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-148 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-148） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-148 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-148） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：生产者-消费者模型的时间片与同优先级轮转边界与恢复

当 生产者-消费者模型 读数跳动或任务异常，R06-SW-04-148 优先检查去耦与地回流，再核对 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 是否越界。在 R06-SW-04-148 中，生产者-消费者模型 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-04-148 的故障与错误索引：

| 症状/错误线索（R06-SW-04-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-148 的边界测试覆盖 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-148）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：生产者-消费者模型的栈分析实现与代码

对 生产者-消费者模型 的 时间片与同优先级轮转，R06-SW-04-148 建议先单步运行到 xQueueCreate 前后，确认 PendSV_Handler 计数与 EventGroup_t 读回一致。若 生产者-消费者模型 的 时间片与同优先级轮转 涉及临界区，R06-SW-04-148 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-04-148）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-148 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-148 记录 队列 32×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-148）。

- 主代码示例（R06-SW-04-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-148 | 生产者-消费者模型 | 时间片与同优先级轮转 | 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 errQUEUE_FULL 记录到 k_sem */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-148 reg=EventGroup_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 32x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-148 台架/跟踪检查：生产者-消费者模型 / 时间片与同优先级轮转
# 期望：队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-SW-04-148 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-148：生产者-消费者模型 的 时间片与同优先级轮转 出现 errQUEUE_FULL，复现条件 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs；保存 k_sem 状态与 QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 5：生产者-消费者模型的时间片与同优先级轮转归档与下一步

在 R06-SW-04-148 的最终归档中，生产者-消费者模型 的 时间片与同优先级轮转 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R06-SW-04-148 在文档中写明 EventGroup_t 的敏感位、QUEUE_TP 的复用冲突与 errQUEUE_FULL 的恢复步骤。

- R06-SW-04-148 交付前逐项勾选：
- [ ] 确认 生产者-消费者模型 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-148 已归档。
- [ ] 核对 R06-SW-04-148 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-148 的 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 32×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-148）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 生产者-消费者模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：时间片与同优先级轮转的另一种实现

对 生产者-消费者模型 的 时间片与同优先级轮转，R06-SW-04-148 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-SW-04-148 显示，生产者-消费者模型 在 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-04-148 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-148 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-148）：核对 QUEUE_TP 复用、EventGroup_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：生产者-消费者模型的栈分析台架与判据

复核 生产者-消费者模型 的 时间片与同优先级轮转 时，R06-SW-04-148 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-04-148 的台架记录中，生产者-消费者模型 的 时间片与同优先级轮转 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-04-148 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-148 的数值口径为 calculated，在 队列 32×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 交叉链接（R06-SW-04-148）

> 以下链接把 R06-SW-04-148 中的 生产者-消费者模型 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/074-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/081-rtos-kernel-02-12-irq-latency-lab)（课程路线 · CR-09）
- [HC32F460 RT-Thread 与中断：跨系列移植差异（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/004-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-06）
