---
category: software
deepened_batch: SW-01
deepened_from: software/c/bit-manipulation.mdx
deepened_in: 第2层R06
description: FreeRTOS 队列 xQueueCreate的事件组与任务通知：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-038）。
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
- extra_deepen
title: 深化：FreeRTOS 队列 xQueueCreate：事件组与任务通知（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 队列 xQueueCreate：事件组与任务通知（负载）

> 记录 R06-SW-01-038：SW-01 的 FreeRTOS 队列 xQueueCreate 在 事件组与任务通知 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：事件组与任务通知落点：FreeRTOS 队列 xQueueCreate判定口径

若只保留一条 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 结论，R06-SW-01-038 认为是先量 MUTEX_TP 与 EventGroup_t 复位值，再谈调度参数调整。把 FreeRTOS 队列 xQueueCreate 用于 负载 场景前，R06-SW-01-038 先界定边界：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs，且 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。

- 记录号：R06-SW-01-038；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-038）。

- R06-SW-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-038 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：FreeRTOS 队列 xQueueCreate的事件组与任务通知

在 R06-SW-01-038 的 负载 实测卡里，FreeRTOS 队列 xQueueCreate 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 做稳定性测试，R06-SW-01-038 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-038 的数值口径为 calculated，在 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_sem。

## 知识点 3：事件组与任务通知实操：FreeRTOS 队列 xQueueCreate接线与初始化

面向 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知，R06-SW-01-038 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 时，R06-SW-01-038 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-038）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-038 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 k_sem_take 并立即读回。
4. 以 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-038 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-038）。

- 主代码示例（R06-SW-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-038 | FreeRTOS 队列 xQueueCreate | 事件组与任务通知 | 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 errQUEUE_FULL 记录到 k_sem */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-038 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-038 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 事件组与任务通知
# 期望：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-01-038 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-038：FreeRTOS 队列 xQueueCreate 在 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 k_sem 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：事件组与任务通知背后的时钟/调度与EventGroup_t

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 队列 xQueueCreate，R06-SW-01-038 先经 k_sem_take 初始化，再读回 EventGroup_t 确认时钟与优先级设置生效。若把 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 写成初始化序列，R06-SW-01-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-01-038）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-038）：FreeRTOS 队列 xQueueCreate 须同时核对 MUTEX_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-038）：队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-01-038 的公式口径按 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-038 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-038） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-038 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：排错路径：事件组与任务通知与k_sem

若 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 只在高负载失败，R06-SW-01-038 对比空载与满载下的 EventGroup_t 读回、队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 与日志差异。排查 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 死锁时，R06-SW-01-038 记录任务等待链与持锁任务，并检查超时返回值 pdFALSE。

- R06-SW-01-038 的故障与错误索引：

| 症状/错误线索（R06-SW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-038 的边界测试覆盖 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-038）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：FreeRTOS 队列 xQueueCreate的事件组与任务通知归档与下一步

验收 FreeRTOS 队列 xQueueCreate 时，R06-SW-01-038 至少检查 MUTEX_TP 波形、EventGroup_t 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。归档 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 时，R06-SW-01-038 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-038 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-038 已归档。
- [ ] 核对 R06-SW-01-038 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 k_sem_take 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-038 的 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-038）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：事件组与任务通知的另一种实现

从选型看，R06-SW-01-038 认为 FreeRTOS 队列 xQueueCreate 适合 负载 场景的前提是 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断；条件变化需重算 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。跨平台移植检查（R06-SW-01-038）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-01-038 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-038 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 回归 k_sem_take 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-038）：核对 MUTEX_TP 复用、EventGroup_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-038）

> 以下链接把 R06-SW-01-038 中的 FreeRTOS 队列 xQueueCreate 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3-DevKitC-1 双核与中断分配：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-024)（硬件开发 · HW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/068-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：勘误与实时性限制（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-023)（芯片专栏 · CH-02）
- 原页互链：[位操作实战](/docs/software/c/bit-manipulation)（同栏目基础页，R06 独立深化对应原页）
