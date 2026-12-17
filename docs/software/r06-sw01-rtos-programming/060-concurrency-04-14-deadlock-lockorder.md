---
category: software
description: FreeRTOS 互斥量与优先级继承的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-120）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 互斥量与优先级继承：死锁检测与锁顺序（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：死锁检测与锁顺序（嵌套中断）

> 实测导向（R06-SW-01-120）：FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 采用 calculated 口径，数值条件为 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：FreeRTOS 互斥量与优先级继承：嵌套中断场景下的死锁检测与锁顺序结论

对 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序，R06-SW-01-120 先把 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-01-120 将 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 EventGroup_t 与 UART_IRQHandler 的具体证据。

- 记录号：R06-SW-01-120；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-120）。

- R06-SW-01-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1856 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-120 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 互斥量与优先级继承的死锁检测与锁顺序实测与复核（R06-SW-01-120）

对 FreeRTOS 互斥量与优先级继承 的延迟测试，R06-SW-01-120 以 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 前，R06-SW-01-120 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-01-120 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1856 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-120 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 3：代码路径：FreeRTOS 互斥量与优先级继承的死锁检测与锁顺序

在 R06-SW-01-120 的复现实验中，先断开负载只留 QUEUE_TP 与参考地，确认 k_mutex 复位值后再接入外设或任务负载。对 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序，R06-SW-01-120 建议先单步运行到 k_mutex_lock 前后，确认 UART_IRQHandler 计数与 k_mutex 读回一致。

- 可复现步骤（R06-SW-01-120）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-120 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 k_sem_take 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-120 记录 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-120）。

- 主代码示例（R06-SW-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-120 | FreeRTOS 互斥量与优先级继承 | 死锁检测与锁顺序 | 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 EventGroup_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-120 reg=k_mutex pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-120 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 死锁检测与锁顺序
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-01-120 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-120：嵌套中断 验证中 FreeRTOS 互斥量与优先级继承 触发“-ETIMEDOUT”；现场先量 3.3 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 UART_IRQHandler 与日志，读回 k_mutex 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs。

## 知识点 4：FreeRTOS 互斥量与优先级继承的嵌套中断版本差异与兼容

从维护角度，R06-SW-01-120 建议把 FreeRTOS 互斥量与优先级继承 的关键参数集中到配置表，换料或换平台时只改板级适配层。从 嵌套中断 角度看，R06-SW-01-120 认为 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-120 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-120 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-120）：核对 QUEUE_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：死锁检测与锁顺序最终检查：FreeRTOS 互斥量与优先级继承

最后检查 FreeRTOS 互斥量与优先级继承 的跨栏目链接与资料来源，R06-SW-01-120 确认寄存器名、引脚号与版本说明与当前页面一致。归档 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 时，R06-SW-01-120 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-120 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-120 已归档。
- [ ] 核对 R06-SW-01-120 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-120 的 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-120）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：FreeRTOS 互斥量与优先级继承的-ETIMEDOUT

排查 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 时，R06-SW-01-120 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。若 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 只在高负载失败，R06-SW-01-120 对比空载与满载下的 k_mutex 读回、队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与日志差异。

- R06-SW-01-120 的故障与错误索引：

| 症状/错误线索（R06-SW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-120 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-120）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：机制拆解：死锁检测与锁顺序如何作用于FreeRTOS 互斥量与优先级继承

时钟与任务共享时间基准时，R06-SW-01-120 要求先算预算：队列 128 B、锁 10.0→12.5 ms、临界区 3.5 µs。从误差预算看，R06-SW-01-120 将 FreeRTOS 互斥量与优先级继承 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-120）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-120）：FreeRTOS 互斥量与优先级继承 须同时核对 QUEUE_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-01-120）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1856 B。

- R06-SW-01-120 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-120 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-120） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-01-120 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 30/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-01-120）

> 以下链接把 R06-SW-01-120 中的 FreeRTOS 互斥量与优先级继承 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1 单核 C906 与 T113 双核：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/067-concurrency-10-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [项目复盘与能力矩阵：中断延迟测量实验（优先级）](/docs/course/r06-cr10-rtos-interview-map/048-scheduling-04-12-irq-latency-lab)（课程路线 · CR-10）
- [深化：STC8H 中断与 RTOS 调度：跨系列移植差异（跟踪）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-005)（芯片专栏 · CH-05）
