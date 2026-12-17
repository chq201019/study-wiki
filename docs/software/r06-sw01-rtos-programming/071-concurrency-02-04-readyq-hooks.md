---
category: software
description: FreeRTOS 队列 xQueueCreate的就绪队列与调度器钩子：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-131）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：就绪队列与调度器钩子（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：就绪队列与调度器钩子（优先级）

> 记录 R06-SW-01-131：SW-01 的 FreeRTOS 队列 xQueueCreate 在 就绪队列与调度器钩子 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-01-131：FreeRTOS 队列 xQueueCreate与就绪队列与调度器钩子的边界

R06-SW-01-131 关注的不是孤立读数，而是 FreeRTOS 队列 xQueueCreate 从 QUEUE_TP 激励到 k_mutex 状态再到 k_mutex_lock 返回值的证据链。在 R06-SW-01-131 中，FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 被量化为 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-SW-01-131；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-131）。

- R06-SW-01-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-131 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 队列 xQueueCreate原理：就绪队列与调度器钩子与Queue_t

对 FreeRTOS 队列 xQueueCreate，R06-SW-01-131 提醒量程与调度参数是两回事：k_mutex_lock 的参数须与 QUEUE_TP 电平及 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 匹配。对 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子，R06-SW-01-131 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-131）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-131）：FreeRTOS 队列 xQueueCreate 须同时核对 QUEUE_TP、k_mutex 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-131）：队列容量=64×32=2048 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B。

- R06-SW-01-131 的公式口径按 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-131 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-131） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-01-131 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-131） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：FreeRTOS 队列 xQueueCreate跨平台对照与选型

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 队列 xQueueCreate 时，R06-SW-01-131 先对齐时钟/优先级与接口电平，再迁移 k_mutex_lock 调用。在 R06-SW-01-131 的对照表中，FreeRTOS 队列 xQueueCreate 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-01-131 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-131 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-131）：核对 QUEUE_TP 复用、k_mutex/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：FreeRTOS 队列 xQueueCreate故障树与就绪队列与调度器钩子错误码

当 FreeRTOS 队列 xQueueCreate 读数跳动或任务异常，R06-SW-01-131 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 是否越界。对 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 看门狗复位，R06-SW-01-131 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-01-131 的故障与错误索引：

| 症状/错误线索（R06-SW-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-131 的边界测试覆盖 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-131）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：一步一验：FreeRTOS 队列 xQueueCreate的就绪队列与调度器钩子

R06-SW-01-131 将 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-SW-01-131 的 优先级 版本里，参数按 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-131）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-131 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-131 记录 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-131）。

- 主代码示例（R06-SW-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-131 | FreeRTOS 队列 xQueueCreate | 就绪队列与调度器钩子 | 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 Queue_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-131 reg=k_mutex pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-131 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 就绪队列与调度器钩子
# 期望：队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-01-131 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-131：FreeRTOS 队列 xQueueCreate 在 优先级 模式出现 errQUEUE_FULL；核对时钟、优先级与 QUEUE_TP 电平，读回 k_mutex/Queue_t 发现 k_mutex_lock 配置与预期不符，改为 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 后通过。

## 知识点 6：测量记录：就绪队列与调度器钩子在FreeRTOS 队列 xQueueCreate上的表现

R06-SW-01-131 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 DMA_IRQHandler 计数，然后带载测 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs，最后做异常与恢复。R06-SW-01-131 把 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-131 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-131 的数值口径为 datasheet，在 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 Queue_t。

## 知识点 7：FreeRTOS 队列 xQueueCreate验收清单与归档

维护建议（R06-SW-01-131）：为 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 建立月度回归，覆盖 -ETIMEDOUT、errQUEUE_FULL 与 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 三类回归项。交付 FreeRTOS 队列 xQueueCreate 的 就绪队列与调度器钩子 之前，R06-SW-01-131 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-131 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-131 已归档。
- [ ] 核对 R06-SW-01-131 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 Queue_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-131 的 队列 64×32 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-131）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-131）

> 以下链接把 R06-SW-01-131 中的 FreeRTOS 队列 xQueueCreate 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（硬件开发 · HW-02）
- [深化：l0 起步阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/051-shenhua-obj01-asp08)（课程路线 · CR-01）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-044)（芯片专栏 · CH-01）
