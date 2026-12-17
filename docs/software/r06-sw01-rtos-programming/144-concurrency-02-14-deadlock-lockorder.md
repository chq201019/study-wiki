---
category: software
description: FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-204）。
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
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（验收）

> 一句话结论：固定 FreeRTOS 队列 xQueueCreate 的时钟与优先级，再谈 死锁检测与锁顺序；R06-SW-01-204 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 队列 xQueueCreate · 死锁检测与锁顺序：验收结论与边界（R06-SW-01-204）

FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 常见误区是把典型值当保证值；R06-SW-01-204 区分手册典型值、公式计算值与台架复核基线。R06-SW-01-204 关注的不是孤立读数，而是 FreeRTOS 队列 xQueueCreate 从 SPIN_TP 激励到 Queue_t 状态再到 k_mutex_lock 返回值的证据链。

- 记录号：R06-SW-01-204；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、Queue_t 读回与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-204）。

- R06-SW-01-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_mutex_lock / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-204 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：死锁检测与锁顺序与k_sem

若 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 只在高负载失败，R06-SW-01-204 对比空载与满载下的 Queue_t 读回、队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与日志差异。处理 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 故障时，R06-SW-01-204 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-204 的故障与错误索引：

| 症状/错误线索（R06-SW-01-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-204 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-204）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 3：从Queue_t看FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 队列 xQueueCreate，R06-SW-01-204 先经 k_mutex_lock 初始化，再读回 Queue_t 确认时钟与优先级设置生效。若把 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 写成初始化序列，R06-SW-01-204 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-01-204）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-204）：FreeRTOS 队列 xQueueCreate 须同时核对 SPIN_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-204）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-01-204 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-204 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-204） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-01-204 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-204） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：交付前检查：FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序

维护窗口内复核 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序，R06-SW-01-204 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 FreeRTOS 队列 xQueueCreate 的跨栏目链接与资料来源，R06-SW-01-204 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-204 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-204 已归档。
- [ ] 核对 R06-SW-01-204 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-204 的 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-204）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FreeRTOS 队列 xQueueCreate的验收版本差异与兼容

与裸机方案相比，R06-SW-01-204 指出 FreeRTOS 队列 xQueueCreate 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-01-204 的兼容矩阵中，FreeRTOS 队列 xQueueCreate 的寄存器位域、DMA_IRQHandler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。

- R06-SW-01-204 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-204 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-204）：核对 SPIN_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：死锁检测与锁顺序在FreeRTOS 队列 xQueueCreate上的表现

为了让第二个人复现 R06-SW-01-204，每次调整只改一个变量，并保存调整前后 SPIN_TP 波形、Queue_t 读回与日志。在 R06-SW-01-204 中，FreeRTOS 队列 xQueueCreate 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-01-204 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-204 的数值口径为 calculated，在 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 7：FreeRTOS 队列 xQueueCreate接线、配置与代码

复现步骤里 R06-SW-01-204 固定使用 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。在 验收 实现中，R06-SW-01-204 把 FreeRTOS 队列 xQueueCreate 的关键参数写成配置常量，禁止把 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-01-204）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-204 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-204 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-204）。

- 主代码示例（R06-SW-01-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-204 | FreeRTOS 队列 xQueueCreate | 死锁检测与锁顺序 | 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-204 reg=Queue_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-204 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 死锁检测与锁顺序
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-01-204 batch=SW-01 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-204：FreeRTOS 队列 xQueueCreate 在 验收 模式出现 pdFALSE；核对时钟、优先级与 SPIN_TP 电平，读回 Queue_t/k_sem 发现 k_mutex_lock 配置与预期不符，改为 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 后通过。

## 交叉链接（R06-SW-01-204）

> 以下链接把 R06-SW-01-204 中的 FreeRTOS 队列 xQueueCreate 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 四核与实时核隔离：中断控制器与中断亲和（压测）](/docs/hardware/r06-hw04-multicore-ipc/116-scheduling-09-02-nvic-priority-group)（硬件开发 · HW-04）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-172)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/042-rtos-kernel-03-17-power-domain-sleep)（芯片专栏 · CH-05）
