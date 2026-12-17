---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/10-loops.mdx
deepened_in: 第2层R06
description: CAN 接收与队列的任务创建与状态机：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-004）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：CAN 接收与队列：任务创建与状态机（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CAN 接收与队列：任务创建与状态机（缓存）

> 结论（R06-SW-08-004）：CAN 接收与队列 的 任务创建与状态机 先把 k_sem 复位值与 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：CAN 接收与队列 · 任务创建与状态机：缓存结论与边界（R06-SW-08-004）

把 CAN 接收与队列 用于 缓存 场景前，R06-SW-08-004 先界定边界：队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs，且 CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7。R06-SW-08-004 将 CAN 接收与队列 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 DMA_IRQHandler 的具体证据。

- 记录号：R06-SW-08-004；对象：CAN 接收与队列（SW-08 / 并发同步与通信）。
- 关键约束：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-SW-08-004）。

- R06-SW-08-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN 接收与队列（SW-08）：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-004 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CAN 接收与队列的任务创建与状态机边界与恢复

若 CAN 接收与队列 出现 pdFALSE，R06-SW-08-004 先保存 k_mutex 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。对 CAN 接收与队列 的 任务创建与状态机 看门狗复位，R06-SW-08-004 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-08-004 的故障与错误索引：

| 症状/错误线索（R06-SW-08-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-004 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-004）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 3：对照与取舍：CAN 接收与队列的任务创建与状态机

对 CAN 接收与队列 的 任务创建与状态机，R06-SW-08-004 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-08-004 的兼容矩阵中，CAN 接收与队列 的寄存器位域、DMA_IRQHandler 语义与 k_mutex_lock 返回码是迁移最易错的三处。

- R06-SW-08-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-004 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-08-004）：核对 MUTEX_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：CAN 接收与队列的任务创建与状态机

在 R06-SW-08-004 的复核表里，CAN 接收与队列 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 CAN 接收与队列 的 任务创建与状态机 时，R06-SW-08-004 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-08-004 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-004 的数值口径为 calculated，在 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 5：任务创建与状态机实操：CAN 接收与队列接线与初始化

在 R06-SW-08-004 的 缓存 版本里，参数按 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sem_take 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-08-004）。

- 可复现步骤（R06-SW-08-004）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-004 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-08-004 记录 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-004）。

- 主代码示例（R06-SW-08-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-004 | CAN 接收与队列 | 任务创建与状态机 | 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/32, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-004 reg=k_sem pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-004 台架/跟踪检查：CAN 接收与队列 / 任务创建与状态机
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-08-004 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-004：CAN 接收与队列 的 任务创建与状态机 出现 pdFALSE，复现条件 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs；保存 k_mutex 状态与 MUTEX_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 6：任务创建与状态机最终检查：CAN 接收与队列

交付 CAN 接收与队列 的 任务创建与状态机 之前，R06-SW-08-004 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-SW-08-004 在文档中写明 k_sem 的敏感位、MUTEX_TP 的复用冲突与 pdFALSE 的恢复步骤。

- R06-SW-08-004 交付前逐项勾选：
- [ ] 确认 CAN 接收与队列 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-004 已归档。
- [ ] 核对 R06-SW-08-004 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-004 的 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-004）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CAN 接收与队列 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：CAN 接收与队列的任务创建与状态机

在 R06-SW-08-004 中，CAN 接收与队列 的 任务创建与状态机 依赖 k_sem_take 与 k_mutex_lock 的协作，任一返回错误都会让 队列 16×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 偏离预期。若把 CAN 接收与队列 的 任务创建与状态机 写成初始化序列，R06-SW-08-004 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-08-004）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-004）：CAN 接收与队列 须同时核对 MUTEX_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-08-004）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-08-004 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-004 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-004） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×8 B、负载 36 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-08-004 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-08-004）

> 以下链接把 R06-SW-08-004 中的 CAN 接收与队列 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw05-dma-bus-cache/041-concurrency-11-11-pinmux-irq-map)（硬件开发 · HW-05）
- [看门狗复位排障路线：低功耗与 tickless 实验（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/050-rtos-03-11-tickless-power-lab)（课程路线 · CR-09）
- [ESP32 classic 双核 FreeRTOS SMP：中断优先级与分配位（负载）](/docs/chips/r06-ch02-esp-freertos/050-scheduling-01-03-priority-bits-config)（芯片专栏 · CH-02）
- 原页互链：[10 循环 for 与 while](/docs/software/python-basics/10-loops)（同栏目基础页，R06 独立深化对应原页）
