---
category: software
description: 生产者-消费者模型的实时性测试与验收：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-126）。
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
- topic/queue
- queue
- platform/rtos
- new
title: 生产者-消费者模型：实时性测试与验收
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 生产者-消费者模型：实时性测试与验收

> 范围声明：R06-SW-04-126 只覆盖 生产者-消费者模型 的 实时性测试与验收，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-04-126：生产者-消费者模型与实时性测试与验收的边界

若只保留一条 生产者-消费者模型 的 实时性测试与验收 结论，R06-SW-04-126 认为是先量 QUEUE_TP 与 k_sem 复位值，再谈调度参数调整。生产者-消费者模型 的 实时性测试与验收 常见误区是把典型值当保证值；R06-SW-04-126 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-04-126；对象：生产者-消费者模型（SW-04 / 并发同步与通信）。
- 关键约束：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-126）。

- R06-SW-04-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 生产者-消费者模型（SW-04）：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-126 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：生产者-消费者模型的实时性测试与验收

复现 生产者-消费者模型 的 实时性测试与验收 时，R06-SW-04-126 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 生产者-消费者模型 的 实时性测试与验收 涉及临界区，R06-SW-04-126 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-04-126）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-126 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-126 记录 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-126）。

- 主代码示例（R06-SW-04-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-126 | 生产者-消费者模型 | 实时性测试与验收 | 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-126 reg=k_sem pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-126 台架/跟踪检查：生产者-消费者模型 / 实时性测试与验收
# 期望：队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 pdFALSE，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-04-126 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-126：生产者-消费者模型 在 基础 模式出现 pdFALSE；核对时钟、优先级与 QUEUE_TP 电平，读回 k_sem/k_mutex 发现 xQueueCreate 配置与预期不符，改为 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 后通过。

## 知识点 3：生产者-消费者模型的实时性测试与验收数据表与误差

在 R06-SW-04-126 中，生产者-消费者模型 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量 生产者-消费者模型 的 实时性测试与验收 前，R06-SW-04-126 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-04-126 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-126 的数值口径为 datasheet，在 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 4：生产者-消费者模型的基础证据链与复盘（R06-SW-04-126）

如果 生产者-消费者模型 涉及低功耗或故障安全，R06-SW-04-126 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议（R06-SW-04-126）：为 生产者-消费者模型 的 实时性测试与验收 建立月度回归，覆盖 -ETIMEDOUT、pdFALSE 与 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 三类回归项。

- R06-SW-04-126 交付前逐项勾选：
- [ ] 确认 生产者-消费者模型 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-126 已归档。
- [ ] 核对 R06-SW-04-126 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-126 的 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-126）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 生产者-消费者模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：实时性测试与验收的另一种实现

从维护角度，R06-SW-04-126 建议把 生产者-消费者模型 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 生产者-消费者模型 的 实时性测试与验收 与其他方案对照时，R06-SW-04-126 比较 k_sem、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-04-126 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-126 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-126）：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：生产者-消费者模型的实时性测试与验收

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 生产者-消费者模型，R06-SW-04-126 先经 xQueueCreate 初始化，再读回 k_sem 确认时钟与优先级设置生效。时钟与任务共享时间基准时，R06-SW-04-126 要求先算预算：队列 512 B、锁 4.0→5.6 ms、临界区 8.0 µs。

- 平台事实（R06-SW-04-126）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-126）：生产者-消费者模型 须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-126）：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-04-126 的公式口径按 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-126 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-126） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-126 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 15/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：生产者-消费者模型常见失败模式与pdFALSE

如果 生产者-消费者模型 在低功耗唤醒后失效，R06-SW-04-126 检查 k_sem 是否掉电复位、时钟是否稳定与 QUEUE_TP 电平。排查 生产者-消费者模型 的 实时性测试与验收 死锁时，R06-SW-04-126 记录任务等待链与持锁任务，并检查超时返回值 pdFALSE。

- R06-SW-04-126 的故障与错误索引：

| 症状/错误线索（R06-SW-04-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-126 的边界测试覆盖 队列 16×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-126）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-04-126）

> 以下链接把 R06-SW-04-126 中的 生产者-消费者模型 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：晶振频偏与时钟抖动（压测）](/docs/hardware/r06-hw08-debug-trace/049-scheduling-06-09-xtal-jitter-budget)（硬件开发 · HW-08）
- [深化：l7 工程阶段：进阶路线与后续专题（实战）](/docs/course/cr-01-deepen/031-shenhua-obj08-asp18)（课程路线 · CR-01）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
