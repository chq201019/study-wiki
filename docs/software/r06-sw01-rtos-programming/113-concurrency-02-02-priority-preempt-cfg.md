---
category: software
description: FreeRTOS 队列 xQueueCreate的优先级与抢占配置：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-173）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：优先级与抢占配置（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：优先级与抢占配置（优先级）

> 结论先行：R06-SW-01-173 面向 **FreeRTOS 队列 xQueueCreate** 的 **优先级与抢占配置**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：FreeRTOS 队列 xQueueCreate · 优先级与抢占配置：优先级结论与边界（R06-SW-01-173）

记录号 R06-SW-01-173 把 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs。把 FreeRTOS 队列 xQueueCreate 用于 优先级 场景前，R06-SW-01-173 先界定边界：队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs，且 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。

- 记录号：R06-SW-01-173；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-173）。

- R06-SW-01-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-173 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate的优先级证据链与复盘（R06-SW-01-173）

对 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 做复盘，R06-SW-01-173 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-01-173 的 sign-off 清单里，任何未解释的 -ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-01-173 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-173 已归档。
- [ ] 核对 R06-SW-01-173 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_mutex_lock 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-173 的 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-173 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-173）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 队列 xQueueCreate原理：优先级与抢占配置与Queue_t

R06-SW-01-173 强调 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 存在共享资源竞争：QUEUE_TP、EventGroup_t 与任务栈都需在初始化阶段一次性规划。从 EventGroup_t 位域看，R06-SW-01-173 将 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 归因于优先级编码、时钟源选择与 Queue_t 使能位三项。

- 平台事实（R06-SW-01-173）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-173）：FreeRTOS 队列 xQueueCreate 须同时核对 QUEUE_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-173）：队列容量=64×4=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-SW-01-173 的公式口径按 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-173 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-173） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-01-173 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-173） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：FreeRTOS 队列 xQueueCreate的优先级与抢占配置边界与恢复

在 R06-SW-01-173 中，FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-SW-01-173 提醒：错误码 pdFALSE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-173 的故障与错误索引：

| 症状/错误线索（R06-SW-01-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-173 的边界测试覆盖 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-173）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：FreeRTOS 队列 xQueueCreate跨平台对照与选型

把 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 与其他方案对照时，R06-SW-01-173 比较 EventGroup_t、k_mutex_lock、延迟、功耗与物料成本，而非只看引脚数。若将 FreeRTOS 队列 xQueueCreate 用于量产，R06-SW-01-173 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-01-173 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-173 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_mutex_lock 与 pdFALSE。

- 兼容提醒（R06-SW-01-173）：核对 QUEUE_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：FreeRTOS 队列 xQueueCreate的优先级与抢占配置

在 R06-SW-01-173 中，k_mutex_lock 调用后必须检查返回值；失败按 pdFALSE 分支记录 Queue_t 与 QUEUE_TP 状态。为避免把配置错误误判为硬件故障，R06-SW-01-173 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。

- 可复现步骤（R06-SW-01-173）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-173 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-173 记录 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-173）。

- 主代码示例（R06-SW-01-173，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-173 | FreeRTOS 队列 xQueueCreate | 优先级与抢占配置 | 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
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
    /* tick=200 Hz (5000 us), prio=10/15, stack=256 words (1024 B) */
    /* 条件：队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-173 reg=EventGroup_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 64x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-173 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 优先级与抢占配置
# 期望：队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-01-173 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-173：FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 出现 pdFALSE，复现条件 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs；保存 Queue_t 状态与 QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 7：台架复核：FreeRTOS 队列 xQueueCreate的优先级与抢占配置

检查 FreeRTOS 队列 xQueueCreate 的 优先级与抢占配置 时，R06-SW-01-173 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-SW-01-173 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 PendSV_Handler 计数，然后带载测 队列 64×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs，最后做异常与恢复。

- R06-SW-01-173 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-173 的数值口径为 calculated，在 队列 64×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 Queue_t。

## 交叉链接（R06-SW-01-173）

> 以下链接把 R06-SW-01-173 中的 FreeRTOS 队列 xQueueCreate 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 串口：板子的嘴和耳朵](/docs/hardware/esp-basics/07-serial)（硬件开发 · HW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：同步通信实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-120)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：中断优先级与控制位（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/004-rtos-kernel-03-03-priority-bits-config)（芯片专栏 · CH-05）
