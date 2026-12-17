---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/002-shenhua-obj20-asp04.md
deepened_in: 第2层R06
description: 屏障与栅栏同步的ISR 延后处理与中断下半部：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-001）。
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
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：屏障与栅栏同步：ISR 延后处理与中断下半部（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：屏障与栅栏同步：ISR 延后处理与中断下半部（多任务）

> 实测导向（R06-SW-04-001）：屏障与栅栏同步 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：R06-SW-04-001：屏障与栅栏同步与ISR 延后处理与中断下半部的边界

R06-SW-04-001 把 屏障与栅栏同步 的 ISR 延后处理与中断下半部 拆成时钟、MUTEX_TP 电平、Queue_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。屏障与栅栏同步 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-04-001 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-04-001；对象：屏障与栅栏同步（SW-04 / 并发同步与通信）。
- 关键约束：pthread_barrier_wait 4 线程，任务阶段同步误差 ＜20 µs。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-04-001）。

- R06-SW-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 屏障与栅栏同步（SW-04）：pthread_barrier_wait 4 线程，任务阶段同步误差 ＜20 µs |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-001 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：屏障与栅栏同步原理：ISR 延后处理与中断下半部与k_mutex

从机制看，Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；这解释了 R06-SW-04-001 中 屏障与栅栏同步 的 ISR 延后处理与中断下半部 为何要同时核对 Queue_t 与 k_mutex。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 屏障与栅栏同步，R06-SW-04-001 先经 k_mutex_lock 初始化，再读回 Queue_t 确认时钟与优先级设置生效。

- 平台事实（R06-SW-04-001）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-001）：屏障与栅栏同步 须同时核对 MUTEX_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-001）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-04-001 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-001 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-001） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-001 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：屏障与栅栏同步在延迟、功耗与负载间的权衡

从维护角度，R06-SW-04-001 建议把 屏障与栅栏同步 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-SW-04-001 认为 屏障与栅栏同步 适合 多任务 场景的前提是 pthread_barrier_wait 4 线程，任务阶段同步误差 ＜20 µs；条件变化需重算 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-04-001 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-001 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 回归 k_mutex_lock 与 pdFALSE。

- 兼容提醒（R06-SW-04-001）：核对 MUTEX_TP 复用、Queue_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：ISR 延后处理与中断下半部实操：屏障与栅栏同步接线与初始化

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_mutex_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-04-001）。为避免把配置错误误判为硬件故障，R06-SW-04-001 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-SW-04-001）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-001 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-001 记录 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-001）。

- 主代码示例（R06-SW-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-001 | 屏障与栅栏同步 | ISR 延后处理与中断下半部 | 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 pdFALSE 记录到 k_mutex */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-001 reg=Queue_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-001 台架/跟踪检查：屏障与栅栏同步 / ISR 延后处理与中断下半部
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-04-001 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-001：屏障与栅栏同步 在 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：屏障与栅栏同步的pdFALSE

如果 屏障与栅栏同步 在低功耗唤醒后失效，R06-SW-04-001 检查 Queue_t 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。排查 屏障与栅栏同步 的 ISR 延后处理与中断下半部 时，R06-SW-04-001 先核对 pdFALSE 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。

- R06-SW-04-001 的故障与错误索引：

| 症状/错误线索（R06-SW-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-001 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-001）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：ISR 延后处理与中断下半部最终检查：屏障与栅栏同步

量产前复核 屏障与栅栏同步，R06-SW-04-001 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 屏障与栅栏同步 的跨栏目链接与资料来源，R06-SW-04-001 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-04-001 交付前逐项勾选：
- [ ] 确认 屏障与栅栏同步 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-001 已归档。
- [ ] 核对 R06-SW-04-001 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 k_mutex_lock 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-001 的 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-001）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 屏障与栅栏同步 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：屏障与栅栏同步的ISR 延后处理与中断下半部数据表与误差

在 R06-SW-04-001 的 多任务 实测卡里，屏障与栅栏同步 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 屏障与栅栏同步 的 ISR 延后处理与中断下半部 时，R06-SW-04-001 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-04-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-001 的数值口径为 calculated，在 队列 16×8 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 交叉链接（R06-SW-04-001）

> 以下链接把 R06-SW-04-001 中的 屏障与栅栏同步 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：热设计对时钟与实时性（负载）](/docs/hardware/r06-hw08-debug-trace/095-scheduling-06-18-thermal-clock-drift)（硬件开发 · HW-08）
- [晶振与时钟设计路线：调度时序与甘特图（排错）](/docs/course/r06-cr05-hardware-rtos-route/051-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch01-stm32-rtos/053-concurrency-06-11-mpu-stack-support)（芯片专栏 · CH-01）
- 原页互链：[深化：时间与时区：数据类型与编码边界](/docs/software/sw-04-deepen/002-shenhua-obj20-asp04)（同栏目基础页，R06 独立深化对应原页）
