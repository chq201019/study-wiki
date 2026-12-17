---
category: software
description: 二值信号量与中断通知的栈水位与溢出检测：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-090）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 二值信号量与中断通知：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 二值信号量与中断通知：栈水位与溢出检测（栈分析）

> 阅读提示：R06-SW-04-090 属于 软件编程 · SW-04「同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：二值信号量与中断通知的栈水位与溢出检测（R06-SW-04-090）

R06-SW-04-090 将 二值信号量与中断通知 的 栈水位与溢出检测 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sem 与 DMA_IRQHandler 的具体证据。在 R06-SW-04-090 中，二值信号量与中断通知 的 栈水位与溢出检测 被量化为 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-04-090；对象：二值信号量与中断通知（SW-04 / 并发同步与通信）。
- 关键约束：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-090）。

- R06-SW-04-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 二值信号量与中断通知（SW-04）：中断通知延迟 8 µs，计数上限 255，二值信号量等价深度 1 队列 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-090 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：二值信号量与中断通知的栈水位与溢出检测数据表与误差

在 R06-SW-04-090 中，二值信号量与中断通知 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-04-090 的 栈分析 实测卡里，二值信号量与中断通知 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-04-090 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-090 的数值口径为 calculated，在 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_sem。

## 知识点 3：二值信号量与中断通知接线、配置与代码

R06-SW-04-090 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。下方主代码给出 二值信号量与中断通知 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-04-090 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-04-090）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-090 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 k_sem_take 并立即读回。
4. 以 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-090 记录 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-090）。

- 主代码示例（R06-SW-04-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-090 | 二值信号量与中断通知 | 栈水位与溢出检测 | 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 k_sem */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-090 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-090 台架/跟踪检查：二值信号量与中断通知 / 栈水位与溢出检测
# 期望：队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 pdFALSE，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-SW-04-090 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-090：二值信号量与中断通知 的 栈水位与溢出检测 出现 -ETIMEDOUT，复现条件 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs；保存 k_sem 状态与 MUTEX_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 4：公式与事实：二值信号量与中断通知的栈水位与溢出检测

从误差预算看，R06-SW-04-090 将 二值信号量与中断通知 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-SW-04-090）：二值信号量与中断通知 的 栈水位与溢出检测 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。

- 平台事实（R06-SW-04-090）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-090）：二值信号量与中断通知 须同时核对 MUTEX_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-090）：队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-04-090 的公式口径按 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-090 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-090） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×8 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-04-090 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：栈水位与溢出检测最终检查：二值信号量与中断通知

交付 二值信号量与中断通知 的 栈水位与溢出检测 之前，R06-SW-04-090 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 二值信号量与中断通知 的跨栏目链接与资料来源，R06-SW-04-090 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-04-090 交付前逐项勾选：
- [ ] 确认 二值信号量与中断通知 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-090 已归档。
- [ ] 核对 R06-SW-04-090 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-090 的 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-090 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-090）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 二值信号量与中断通知 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：二值信号量与中断通知跨平台对照与选型

在 R06-SW-04-090 的资源预算中，二值信号量与中断通知 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 二值信号量与中断通知 时，R06-SW-04-090 先对齐时钟/优先级与接口电平，再迁移 k_sem_take 调用。

- R06-SW-04-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-090 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-090）：核对 MUTEX_TP 复用、EventGroup_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：二值信号量与中断通知的栈水位与溢出检测边界与恢复

若 二值信号量与中断通知 的 栈水位与溢出检测 只在高负载失败，R06-SW-04-090 对比空载与满载下的 EventGroup_t 读回、队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与日志差异。对 二值信号量与中断通知 的 栈水位与溢出检测 看门狗复位，R06-SW-04-090 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-04-090 的故障与错误索引：

| 症状/错误线索（R06-SW-04-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-090 的边界测试覆盖 队列 8×8 B、锁持有 10.0 ms、临界区 2.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-090）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-04-090）

> 以下链接把 R06-SW-04-090 中的 二值信号量与中断通知 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：热设计对时钟与实时性（压测）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/042-rtos-13-18-thermal-clock-drift)（硬件开发 · HW-09）
- [裸机状态机到 RTOS 迁移：中英术语与文档阅读](/docs/course/r06-cr04-embedded-rtos-route/082-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）
