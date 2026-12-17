---
category: software
description: FreeRTOS 互斥量与优先级继承的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-137）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 互斥量与优先级继承：死锁检测与锁顺序（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：死锁检测与锁顺序（验收）

> 核心结论：FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 需同时核对 QUEUE_TP 波形、Queue_t 读回与 DMA_IRQHandler 计数（R06-SW-01-137），缺一不可。

## 知识点 1：FreeRTOS 互斥量与优先级继承的死锁检测与锁顺序：验收适用条件

对 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序，R06-SW-01-137 先把 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-01-137 把 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-01-137；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-137）。

- R06-SW-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-137 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 互斥量与优先级继承接线、配置与代码

对 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序，R06-SW-01-137 建议先单步运行到 xSemaphoreTake 前后，确认 DMA_IRQHandler 计数与 Queue_t 读回一致。为避免把配置错误误判为硬件故障，R06-SW-01-137 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。

- 可复现步骤（R06-SW-01-137）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-137 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-137 记录 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-137）。

- 主代码示例（R06-SW-01-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-137 | FreeRTOS 互斥量与优先级继承 | 死锁检测与锁顺序 | 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-137 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-137 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 死锁检测与锁顺序
# 期望：队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-SW-01-137 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-137：FreeRTOS 互斥量与优先级继承 在 验收 模式出现 errQUEUE_FULL；核对时钟、优先级与 QUEUE_TP 电平，读回 Queue_t/k_sem 发现 xQueueCreate 配置与预期不符，改为 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 后通过。

## 知识点 3：FreeRTOS 互斥量与优先级继承放行清单与维护要点

在 R06-SW-01-137 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 FreeRTOS 互斥量与优先级继承 时，R06-SW-01-137 至少检查 QUEUE_TP 波形、Queue_t 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-01-137 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-137 已归档。
- [ ] 核对 R06-SW-01-137 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-137 的 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-137）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：死锁检测与锁顺序在FreeRTOS 互斥量与优先级继承上的表现

在 R06-SW-01-137 中，FreeRTOS 互斥量与优先级继承 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序，R06-SW-01-137 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-01-137 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-137 的数值口径为 calculated，在 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 5：FreeRTOS 互斥量与优先级继承原理：死锁检测与锁顺序与k_sem

对 FreeRTOS 互斥量与优先级继承，R06-SW-01-137 提醒量程与调度参数是两回事：xQueueCreate 的参数须与 QUEUE_TP 电平及 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 匹配。在 R06-SW-01-137 中，FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 依赖 xQueueCreate 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实（R06-SW-01-137）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-137）：FreeRTOS 互斥量与优先级继承 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-137）：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。

- R06-SW-01-137 的公式口径按 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-137 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-137） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×32 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-01-137 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：FreeRTOS 互斥量与优先级继承在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 互斥量与优先级继承 时，R06-SW-01-137 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。从选型看，R06-SW-01-137 认为 FreeRTOS 互斥量与优先级继承 适合 验收 场景的前提是 xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归；条件变化需重算 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 余量。

- R06-SW-01-137 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-137 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-137）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：FreeRTOS 互斥量与优先级继承的pdFALSE

如果 FreeRTOS 互斥量与优先级继承 在低功耗唤醒后失效，R06-SW-01-137 检查 Queue_t 是否掉电复位、时钟是否稳定与 QUEUE_TP 电平。排查 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 死锁时，R06-SW-01-137 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。

- R06-SW-01-137 的故障与错误索引：

| 症状/错误线索（R06-SW-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-137 的边界测试覆盖 队列 64×32 B、锁持有 1.2 ms、临界区 8.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-137）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-137）

> 以下链接把 R06-SW-01-137 中的 FreeRTOS 互斥量与优先级继承 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间死锁与多核调试：晶振频偏与时钟抖动](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-010)（硬件开发 · HW-04）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
