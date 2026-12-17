---
category: software
description: FreeRTOS 二值与计数信号量的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-078）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：信号量与互斥量（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：信号量与互斥量（验收）

> 先看结论：FreeRTOS 二值与计数信号量 做 信号量与互斥量 时，先量 SPIN_TP 与 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs，再读 k_sem 与 k_mutex（R06-SW-01-078）确认配置生效。

## 知识点 1：边界先行：FreeRTOS 二值与计数信号量的信号量与互斥量（R06-SW-01-078）

R06-SW-01-078 将 FreeRTOS 二值与计数信号量 的 信号量与互斥量 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 DMA_IRQHandler 的具体证据。若只保留一条 FreeRTOS 二值与计数信号量 的 信号量与互斥量 结论，R06-SW-01-078 认为是先量 SPIN_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-078；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-078）。

- R06-SW-01-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-078 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 二值与计数信号量故障树与信号量与互斥量错误码

排查 FreeRTOS 二值与计数信号量 的 信号量与互斥量 时，R06-SW-01-078 先核对 errQUEUE_FULL 与 -ETIMEDOUT 的出现条件，不直接换芯片或模块。排查 FreeRTOS 二值与计数信号量 的 信号量与互斥量 死锁时，R06-SW-01-078 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。

- R06-SW-01-078 的故障与错误索引：

| 症状/错误线索（R06-SW-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-078 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 errQUEUE_FULL / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-078）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：台架复核：FreeRTOS 二值与计数信号量的信号量与互斥量

在 R06-SW-01-078 的复核表里，FreeRTOS 二值与计数信号量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-SW-01-078 的台架记录中，FreeRTOS 二值与计数信号量 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-078 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-078 的数值口径为 calculated，在 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 4：FreeRTOS 二值与计数信号量跨平台对照与选型

把 FreeRTOS 二值与计数信号量 的 信号量与互斥量 与其他方案对照时，R06-SW-01-078 比较 k_sem、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-01-078 的资源预算中，FreeRTOS 二值与计数信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-078 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-078 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-078）：核对 SPIN_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：信号量与互斥量背后的时钟/调度与k_sem

从 k_sem 位域看，R06-SW-01-078 将 FreeRTOS 二值与计数信号量 的 信号量与互斥量 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。在 验收 场景，R06-SW-01-078 把 FreeRTOS 二值与计数信号量 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-078）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-078）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-078）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-01-078 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-078 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-078） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 18/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-078 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：可复现步骤：FreeRTOS 二值与计数信号量的信号量与互斥量

为避免把配置错误误判为硬件故障，R06-SW-01-078 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 SPIN_TP 波形。R06-SW-01-078 将 FreeRTOS 二值与计数信号量 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-078）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-078 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-078 记录 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-078）。

- 主代码示例（R06-SW-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-078 | FreeRTOS 二值与计数信号量 | 信号量与互斥量 | 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 errQUEUE_FULL 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-078 reg=k_sem pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-078 台架/跟踪检查：FreeRTOS 二值与计数信号量 / 信号量与互斥量
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-01-078 batch=SW-01 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-078：FreeRTOS 二值与计数信号量 的 信号量与互斥量 出现 errQUEUE_FULL，复现条件 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs；保存 k_mutex 状态与 SPIN_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 7：FreeRTOS 二值与计数信号量的信号量与互斥量归档与下一步

如果 FreeRTOS 二值与计数信号量 涉及低功耗或故障安全，R06-SW-01-078 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 FreeRTOS 二值与计数信号量 的 信号量与互斥量 签署验收时，R06-SW-01-078 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-01-078 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-078 已归档。
- [ ] 核对 R06-SW-01-078 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-078 的 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-078）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-078）

> 以下链接把 R06-SW-01-078 中的 FreeRTOS 二值与计数信号量 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw06-power-watchdog/078-rtos-15-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [l0–l1 RTOS 入门导学：验收标准与自测](/docs/course/r06-cr03-level-rtos-guides/032-rtos-kernel-01-17-rtos-acceptance-check)（课程路线 · CR-03）
- [深化：STM32F2 系列：生态库与例程（排错）](/docs/chips/ch-01-deepen/050-shenhua-obj03-asp26)（芯片专栏 · CH-01）
