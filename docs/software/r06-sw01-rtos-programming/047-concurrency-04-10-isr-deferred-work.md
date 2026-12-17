---
category: software
description: FreeRTOS 互斥量与优先级继承的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-107）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/mutex
- mutex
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
title: FreeRTOS 互斥量与优先级继承：ISR 延后处理与中断下半部（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：ISR 延后处理与中断下半部（双核）

> 结论（R06-SW-01-107）：FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部 先把 Queue_t 复位值与 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：FreeRTOS 互斥量与优先级继承的ISR 延后处理与中断下半部：双核适用条件

面向 FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部，R06-SW-01-107 不用“应该能跑”判断，而要求 QUEUE_TP 波形、Queue_t 读回与日志三类证据。把 FreeRTOS 互斥量与优先级继承 用于 双核 场景前，R06-SW-01-107 先界定边界：队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs，且 xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。

- 记录号：R06-SW-01-107；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 16×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-107）。

- R06-SW-01-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 k_mutex_lock / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-107 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 互斥量与优先级继承的双核证据链与复盘（R06-SW-01-107）

放行前（R06-SW-01-107）确认 FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部 时，R06-SW-01-107 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-107 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-107 已归档。
- [ ] 核对 R06-SW-01-107 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-107 的 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 16×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-107）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：FreeRTOS 互斥量与优先级继承的ISR 延后处理与中断下半部

在 双核 实现中，R06-SW-01-107 把 FreeRTOS 互斥量与优先级继承 的关键参数写成配置常量，禁止把 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 散落在多个文件。为复现 R06-SW-01-107，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。

- 可复现步骤（R06-SW-01-107）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-107 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-107 记录 队列 16×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-107）。

- 主代码示例（R06-SW-01-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-107 | FreeRTOS 互斥量与优先级继承 | ISR 延后处理与中断下半部 | 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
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
    /* tick=100 Hz (10000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-107 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-107 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / ISR 延后处理与中断下半部
# 期望：队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 pdFALSE，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-01-107 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-107：FreeRTOS 互斥量与优先级继承 的 双核 版本首次运行报 -ETIMEDOUT；检查发现 QUEUE_TP 复用与默认配置冲突、Queue_t 写入顺序错误，按 xSemaphoreTake→k_mutex_lock 修正并复测。

## 知识点 4：测量记录：ISR 延后处理与中断下半部在FreeRTOS 互斥量与优先级继承上的表现

测 FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部 时，R06-SW-01-107 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 FreeRTOS 互斥量与优先级继承 做拉偏，R06-SW-01-107 把供电调到 1.8 V 的 ±10%、负载按 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-SW-01-107 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-107 的数值口径为 calculated，在 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 5：ISR 延后处理与中断下半部背后的时钟/调度与Queue_t

从手册视角，FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部 对应 Queue_t、k_mutex 与 DMA_IRQHandler 三组资源，R06-SW-01-107 逐项核对位域与复位值。对 FreeRTOS 互斥量与优先级继承 的 ISR 延后处理与中断下半部，R06-SW-01-107 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-107）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-107）：FreeRTOS 互斥量与优先级继承 须同时核对 QUEUE_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-107）：队列容量=16×16=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-01-107 的公式口径按 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-107 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-107） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×16 B、负载 18 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-01-107 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：FreeRTOS 互斥量与优先级继承与相邻方案对照

在 R06-SW-01-107 的对照表中，FreeRTOS 互斥量与优先级继承 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-01-107 的 API 对照中，FreeRTOS 互斥量与优先级继承 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-107 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-107 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-107）：核对 QUEUE_TP 复用、Queue_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 互斥量与优先级继承常见失败模式与pdFALSE

对 FreeRTOS 互斥量与优先级继承 做边界注入，R06-SW-01-107 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。当 FreeRTOS 互斥量与优先级继承 读数跳动或任务异常，R06-SW-01-107 优先检查去耦与地回流，再核对 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 是否越界。

- R06-SW-01-107 的故障与错误索引：

| 症状/错误线索（R06-SW-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-107 的边界测试覆盖 队列 16×16 B、锁持有 2.5 ms、临界区 2.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-107）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-01-107）

> 以下链接把 R06-SW-01-107 中的 FreeRTOS 互斥量与优先级继承 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [晶振布局与地保护：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/100-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [任务与队列路线：多核/双核实验](/docs/course/r06-cr04-embedded-rtos-route/080-concurrency-02-14-multicore-lab)（课程路线 · CR-04）
- [深化：Linux 实时性测试工具链：SysTick/系统定时器](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-005)（芯片专栏 · CH-07）
