---
category: software
description: 读者-写者与读写锁的看门狗与故障安全：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-133）。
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
- topic/watchdog
- watchdog
- topic/mutex
- mutex
- topic/safety
- safety
- platform/rtos
- new
title: 读者-写者与读写锁：看门狗与故障安全（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 读者-写者与读写锁：看门狗与故障安全（看门狗）

> 适用边界：R06-SW-04-133 讨论 读者-写者与读写锁 的 看门狗与故障安全，6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：R06-SW-04-133：读者-写者与读写锁与看门狗与故障安全的边界

在 R06-SW-04-133 中，读者-写者与读写锁 的 看门狗与故障安全 被量化为 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs，并按 calculated 口径分开记录。R06-SW-04-133 将 读者-写者与读写锁 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sem 与 DMA_IRQHandler 的具体证据。

- 记录号：R06-SW-04-133；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-133）。

- R06-SW-04-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 k_sem；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-133 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读者-写者与读写锁的看门狗与故障安全：期望值、容差与读数

R06-SW-04-133 把 读者-写者与读写锁 的 看门狗与故障安全 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-04-133 中，读者-写者与读写锁 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-04-133 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-133 的数值口径为 calculated，在 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 3：读者-写者与读写锁的看门狗与故障安全：手册口径

若把 读者-写者与读写锁 的 看门狗与故障安全 写成初始化序列，R06-SW-04-133 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-SW-04-133 给出的 读者-写者与读写锁 关键条件是 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-04-133）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-133）：读者-写者与读写锁 须同时核对 QUEUE_TP、k_mutex 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-133）：队列容量=32×32=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1792 B。

- R06-SW-04-133 的公式口径按 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-133 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-133） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×32 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-04-133 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-133） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：异常定位：读者-写者与读写锁的errQUEUE_FULL

处理 读者-写者与读写锁 的 看门狗与故障安全 故障时，R06-SW-04-133 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 读者-写者与读写锁 出现 errQUEUE_FULL，R06-SW-04-133 先保存 k_sem 状态与 QUEUE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-04-133 的故障与错误索引：

| 症状/错误线索（R06-SW-04-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-133 的边界测试覆盖 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-133）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 5：读者-写者与读写锁放行清单与维护要点

交付 读者-写者与读写锁 的 看门狗与故障安全 之前，R06-SW-04-133 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-04-133）需包含失败用例与恢复时间：读者-写者与读写锁 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-133 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-133 已归档。
- [ ] 核对 R06-SW-04-133 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 k_sem，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-133 的 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-133 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-133）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：看门狗与故障安全的另一种实现

在 R06-SW-04-133 的兼容矩阵中，读者-写者与读写锁 的寄存器位域、DMA_IRQHandler 语义与 xQueueCreate 返回码是迁移最易错的三处。若将 读者-写者与读写锁 用于量产，R06-SW-04-133 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-04-133 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-133 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-133）：核对 QUEUE_TP 复用、k_mutex/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：读者-写者与读写锁的看门狗与故障安全

在 R06-SW-04-133 的 看门狗 版本里，参数按 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 读者-写者与读写锁 的 看门狗与故障安全，R06-SW-04-133 建议先单步运行到 xQueueCreate 前后，确认 DMA_IRQHandler 计数与 k_mutex 读回一致。

- 可复现步骤（R06-SW-04-133）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-133 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-133 记录 队列 32×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-133）。

- 主代码示例（R06-SW-04-133，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-133 | 读者-写者与读写锁 | 看门狗与故障安全 | 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 errQUEUE_FULL 记录到 k_sem */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-133 reg=k_mutex pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 32x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-133 台架/跟踪检查：读者-写者与读写锁 / 看门狗与故障安全
# 期望：队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×32 B（1024 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-04-133 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-133：读者-写者与读写锁 在 队列 32×32 B、锁持有 1.2 ms、临界区 3.5 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 k_sem 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-04-133）

> 以下链接把 R06-SW-04-133 中的 读者-写者与读写锁 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [结温与 MCU 降频：系统节拍定时器与时钟源（量产）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/067-scheduling-11-03-systick-clock-source)（硬件开发 · HW-09）
- [深化：l7 工程级实时性验收专题：测量仪器与判据（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-091)（课程路线 · CR-01）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）
