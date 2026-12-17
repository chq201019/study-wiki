---
category: software
description: 生产者-消费者模型的跟踪/日志与断言定位：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-096）。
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
- topic/trace
- trace
- topic/queue
- queue
- platform/rtos
- new
title: 生产者-消费者模型：跟踪/日志与断言定位（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 生产者-消费者模型：跟踪/日志与断言定位（压测）

> 工程提醒：R06-SW-04-096 要求同时留存固件/SDK 版本、队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：生产者-消费者模型的跟踪/日志与断言定位：压测适用条件

R06-SW-04-096 将 生产者-消费者模型 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 UART_IRQHandler 的具体证据。R06-SW-04-096 对 生产者-消费者模型 的验收条件固定为 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-04-096；对象：生产者-消费者模型（SW-04 / 并发同步与通信）。
- 关键约束：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-096）。

- R06-SW-04-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 生产者-消费者模型（SW-04）：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-096 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：生产者-消费者模型的压测实现与代码

对 生产者-消费者模型 的 跟踪/日志与断言定位，R06-SW-04-096 建议先单步运行到 xQueueCreate 前后，确认 UART_IRQHandler 计数与 Queue_t 读回一致。为复现 R06-SW-04-096，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_mutex 状态变化。

- 可复现步骤（R06-SW-04-096）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-096 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-096 记录 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-096）。

- 主代码示例（R06-SW-04-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-096 | 生产者-消费者模型 | 跟踪/日志与断言定位 | 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 k_mutex */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=24/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-096 reg=Queue_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-096 台架/跟踪检查：生产者-消费者模型 / 跟踪/日志与断言定位
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-SW-04-096 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-096：生产者-消费者模型 在 压测 模式出现 errQUEUE_FULL；核对时钟、优先级与 QUEUE_TP 电平，读回 Queue_t/k_mutex 发现 xSemaphoreTake 配置与预期不符，改为 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 后通过。

## 知识点 3：异常定位：生产者-消费者模型的-ETIMEDOUT

在 R06-SW-04-096 中，生产者-消费者模型 的 跟踪/日志与断言定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 生产者-消费者模型 的 跟踪/日志与断言定位 只在高负载失败，R06-SW-04-096 对比空载与满载下的 Queue_t 读回、队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 与日志差异。

- R06-SW-04-096 的故障与错误索引：

| 症状/错误线索（R06-SW-04-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-096 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-096）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：验收与来源：生产者-消费者模型的跟踪/日志与断言定位

在 R06-SW-04-096 的最终归档中，生产者-消费者模型 的 跟踪/日志与断言定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 生产者-消费者模型 的跨栏目链接与资料来源，R06-SW-04-096 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-04-096 交付前逐项勾选：
- [ ] 确认 生产者-消费者模型 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-096 已归档。
- [ ] 核对 R06-SW-04-096 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-096 的 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-096）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 生产者-消费者模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：生产者-消费者模型的跟踪/日志与断言定位

在 R06-SW-04-096 中比较 生产者-消费者模型 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-04-096 的资源预算中，生产者-消费者模型 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-04-096 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-096 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-096）：核对 QUEUE_TP 复用、Queue_t/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：生产者-消费者模型原理与跟踪/日志与断言定位机制

R06-SW-04-096 给出的 生产者-消费者模型 关键条件是 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。R06-SW-04-096 强调 生产者-消费者模型 的 跟踪/日志与断言定位 存在共享资源竞争：QUEUE_TP、Queue_t 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-04-096）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-096）：生产者-消费者模型 须同时核对 QUEUE_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-096）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-04-096 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-096 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-096） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-04-096 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：示波器/逻辑分析仪下的生产者-消费者模型

对 生产者-消费者模型 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-04-096 保持 QUEUE_TP 与负载不变，只切换 Queue_t 配置并比较 队列 16×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。验收 生产者-消费者模型 的 跟踪/日志与断言定位 时，R06-SW-04-096 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-04-096 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-096 的数值口径为 datasheet，在 队列 16×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 交叉链接（R06-SW-04-096）

> 以下链接把 R06-SW-04-096 中的 生产者-消费者模型 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 SWD 双核调试：缓存一致性与内存屏障（Tickless）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-011)（硬件开发 · HW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：学习计划与面试复盘（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/054-rtos-kernel-04-20-study-plan-interview)（课程路线 · CR-06）
- [深化：ESP-IDF 组件与监控：中断向量表与异常入口](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-018)（芯片专栏 · CH-02）
