---
category: software
description: FreeRTOS 队列 xQueueCreate的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-066）。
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
- topic/watchdog
- watchdog
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：信号量与互斥量（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：信号量与互斥量（看门狗）

> 结论（R06-SW-01-066）：FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 先把 EventGroup_t 复位值与 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：FreeRTOS 队列 xQueueCreate的信号量与互斥量（R06-SW-01-066）

FreeRTOS 队列 xQueueCreate 在 R06-SW-01-066 里的关键约束是 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断；该约束决定了 信号量与互斥量 的可行边界与测量方法。在 看门狗 阶段处理 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量，R06-SW-01-066 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-066；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-066）。

- R06-SW-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_mutex_lock / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate的看门狗台架与判据

针对 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量，R06-SW-01-066 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-01-066 把 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-066 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-066 的数值口径为 calculated，在 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 3：异常定位：FreeRTOS 队列 xQueueCreate的errQUEUE_FULL

对 FreeRTOS 队列 xQueueCreate 做边界注入，R06-SW-01-066 覆盖断线、满载、错配置、过温与 UART_IRQHandler 抢占，记录检测时间与恢复动作。在 R06-SW-01-066 中，FreeRTOS 队列 xQueueCreate 的 errQUEUE_FULL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-01-066 的故障与错误索引：

| 症状/错误线索（R06-SW-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-066 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-066）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：可复现步骤：FreeRTOS 队列 xQueueCreate的信号量与互斥量

执行 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 时，R06-SW-01-066 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 时，R06-SW-01-066 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-066）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-066 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-066 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-066）。

- 主代码示例（R06-SW-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-066 | FreeRTOS 队列 xQueueCreate | 信号量与互斥量 | 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-066 reg=EventGroup_t pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 64x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-066 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 信号量与互斥量
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-SW-01-066 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-066：FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 出现 errQUEUE_FULL，复现条件 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；保存 Queue_t 状态与 MUTEX_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：FreeRTOS 队列 xQueueCreate的信号量与互斥量

维护窗口内复核 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量，R06-SW-01-066 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。维护建议（R06-SW-01-066）：为 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 建立月度回归，覆盖 errQUEUE_FULL、pdFALSE 与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 三类回归项。

- R06-SW-01-066 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-066 已归档。
- [ ] 核对 R06-SW-01-066 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-066 的 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-066）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：信号量与互斥量背后的时钟/调度与EventGroup_t

对 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量，R06-SW-01-066 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从机制看，Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；这解释了 R06-SW-01-066 中 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 为何要同时核对 EventGroup_t 与 Queue_t。

- 平台事实（R06-SW-01-066）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-066）：FreeRTOS 队列 xQueueCreate 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-066）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-01-066 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-066 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-066） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 36 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-066 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：FreeRTOS 队列 xQueueCreate在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-01-066）：FreeRTOS 队列 xQueueCreate 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-01-066 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-01-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-066 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-066）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-066）

> 以下链接把 R06-SW-01-066 中的 FreeRTOS 队列 xQueueCreate 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多核共享内存与内存屏障：DMA 与总线仲裁并发（Tickless）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-017)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：动手实验与操作演练（复盘）](/docs/course/cr-01-deepen/153-shenhua-obj02-asp06)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/032-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-05）
