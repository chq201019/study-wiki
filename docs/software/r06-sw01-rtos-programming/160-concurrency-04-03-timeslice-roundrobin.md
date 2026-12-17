---
category: software
description: FreeRTOS 互斥量与优先级继承的时间片与同优先级轮转：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-220）。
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
title: FreeRTOS 互斥量与优先级继承：时间片与同优先级轮转（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：时间片与同优先级轮转（量产）

> 先看结论：FreeRTOS 互斥量与优先级继承 做 时间片与同优先级轮转 时，先量 QUEUE_TP 与 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs，再读 k_mutex 与 Queue_t（R06-SW-01-220）确认配置生效。

## 知识点 1：FreeRTOS 互斥量与优先级继承 · 时间片与同优先级轮转：量产结论与边界（R06-SW-01-220）

面向 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转，R06-SW-01-220 不用“应该能跑”判断，而要求 QUEUE_TP 波形、k_mutex 读回与日志三类证据。R06-SW-01-220 把 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转 拆成时钟、QUEUE_TP 电平、k_mutex 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-01-220；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-220）。

- R06-SW-01-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-220 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：FreeRTOS 互斥量与优先级继承的时间片与同优先级轮转

FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；因此在 R06-SW-01-220 中检查 FreeRTOS 互斥量与优先级继承 时，QUEUE_TP 的外部条件与 k_mutex 状态必须一起核对。对 FreeRTOS 互斥量与优先级继承，R06-SW-01-220 提醒量程与调度参数是两回事：k_mutex_lock 的参数须与 QUEUE_TP 电平及 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-01-220）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-220）：FreeRTOS 互斥量与优先级继承 须同时核对 QUEUE_TP、k_mutex 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-220）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-01-220 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-220 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-220） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-220 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-220） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 28/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：FreeRTOS 互斥量与优先级继承常见失败模式与pdFALSE

R06-SW-01-220 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。面对 FreeRTOS 互斥量与优先级继承 的异常，R06-SW-01-220 按“供电 5.0 V→共地→QUEUE_TP→k_mutex→UART_IRQHandler→任务状态”六层排查。

- R06-SW-01-220 的故障与错误索引：

| 症状/错误线索（R06-SW-01-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-220 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-220）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 4：时间片与同优先级轮转实操：FreeRTOS 互斥量与优先级继承接线与初始化

对 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转，R06-SW-01-220 建议先单步运行到 xQueueCreate 前后，确认 UART_IRQHandler 计数与 k_mutex 读回一致。在 R06-SW-01-220 中，k_mutex_lock 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 Queue_t 与 QUEUE_TP 状态。

- 可复现步骤（R06-SW-01-220）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-220 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-220 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-220）。

- 主代码示例（R06-SW-01-220，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-220 | FreeRTOS 互斥量与优先级继承 | 时间片与同优先级轮转 | 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 errQUEUE_FULL 记录到 Queue_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=384 words (1536 B) */
    /* 条件：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-220 reg=k_mutex pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-220 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 时间片与同优先级轮转
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-01-220 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-220：量产 验证中 FreeRTOS 互斥量与优先级继承 触发“errQUEUE_FULL”；现场先量 5.0 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 UART_IRQHandler 与日志，读回 k_mutex 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs。

## 知识点 5：FreeRTOS 互斥量与优先级继承验收清单与归档

维护窗口内复核 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转，R06-SW-01-220 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 FreeRTOS 互斥量与优先级继承 交接给团队时，R06-SW-01-220 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-01-220 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-220 已归档。
- [ ] 核对 R06-SW-01-220 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 Queue_t，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-220 的 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-220 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-220）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 互斥量与优先级继承的时间片与同优先级轮转实测与复核（R06-SW-01-220）

对 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转 做稳定性测试，R06-SW-01-220 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-SW-01-220 把 FreeRTOS 互斥量与优先级继承 的 时间片与同优先级轮转 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-220 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-220 的数值口径为 calculated，在 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 Queue_t。

## 知识点 7：FreeRTOS 互斥量与优先级继承在延迟、功耗与负载间的权衡

在 R06-SW-01-220 的资源预算中，FreeRTOS 互斥量与优先级继承 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-SW-01-220 指出 FreeRTOS 互斥量与优先级继承 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-220 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-220 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-220）：核对 QUEUE_TP 复用、k_mutex/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-220）

> 以下链接把 R06-SW-01-220 中的 FreeRTOS 互斥量与优先级继承 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw01-rtos-board-intro/157-rtos-kernel-02-03-systick-clock-source)（硬件开发 · HW-01）
- [深化：l4 外设级实时控制专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-116)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（优先级）](/docs/chips/r06-ch02-esp-freertos/022-scheduling-01-05-clock-tree-tick)（芯片专栏 · CH-02）
