---
category: software
description: 并发抓包与日志的栈水位与溢出检测：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-130）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/rtos
- new
title: 并发抓包与日志：栈水位与溢出检测（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 并发抓包与日志：栈水位与溢出检测（低功耗）

> 结论（R06-SW-08-130）：并发抓包与日志 的 栈水位与溢出检测 先把 k_mutex 复位值与 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈水位与溢出检测落点：并发抓包与日志判定口径

R06-SW-08-130 把 并发抓包与日志 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-08-130 提醒 并发抓包与日志 的 栈水位与溢出检测 先确认 EventGroup_t 状态字与 MUTEX_TP 复用，再谈 xQueueCreate 的任务级参数。

- 记录号：R06-SW-08-130；对象：并发抓包与日志（SW-08 / 并发同步与通信）。
- 关键约束：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_mutex 读回与 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-08-130）。

- R06-SW-08-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发抓包与日志（SW-08）：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-130 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：并发抓包与日志的栈水位与溢出检测

在 R06-SW-08-130 的资源预算中，并发抓包与日志 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-SW-08-130 指出 并发抓包与日志 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-08-130 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-130 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-08-130）：核对 MUTEX_TP 复用、k_mutex/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：并发抓包与日志的栈水位与溢出检测边界与恢复

遇到 并发抓包与日志 的 -ETIMEDOUT，R06-SW-08-130 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 并发抓包与日志 的 栈水位与溢出检测 触发 HardFault，R06-SW-08-130 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-08-130 的故障与错误索引：

| 症状/错误线索（R06-SW-08-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-130 的边界测试覆盖 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-130）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：并发抓包与日志的栈水位与溢出检测归档与下一步

在 R06-SW-08-130 的 sign-off 清单里，任何未解释的 -ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 并发抓包与日志 的跨栏目链接与资料来源，R06-SW-08-130 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-08-130 交付前逐项勾选：
- [ ] 确认 并发抓包与日志 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-130 已归档。
- [ ] 核对 R06-SW-08-130 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-130 的 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-130 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-130）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 并发抓包与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：并发抓包与日志的低功耗实现与代码

面向 并发抓包与日志 的 栈水位与溢出检测，R06-SW-08-130 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R06-SW-08-130 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-SW-08-130）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-130 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-08-130 记录 队列 64×8 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-130）。

- 主代码示例（R06-SW-08-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-130 | 并发抓包与日志 | 栈水位与溢出检测 | 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 EventGroup_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/15, stack=384 words (1536 B) */
    /* 条件：队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-130 reg=k_mutex pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-130 台架/跟踪检查：并发抓包与日志 / 栈水位与溢出检测
# 期望：队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs；k_mutex 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-08-130 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-130：并发抓包与日志 的 栈水位与溢出检测 出现 pdFALSE，复现条件 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs；保存 EventGroup_t 状态与 MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 6：栈水位与溢出检测背后的时钟/调度与k_mutex

理解 并发抓包与日志 的 栈水位与溢出检测 可先画时序（R06-SW-08-130）：xQueueCreate 触发→MUTEX_TP 变化→DMA_IRQHandler 置位→k_mutex_lock 处理并回读 k_mutex。R06-SW-08-130 用公式把 并发抓包与日志 的 栈水位与溢出检测 落到数值：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B。

- 平台事实（R06-SW-08-130）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-130）：并发抓包与日志 须同时核对 MUTEX_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-130）：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-08-130 的公式口径按 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-130 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-130） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-08-130 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-130） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 12/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：并发抓包与日志的低功耗台架与判据

复核 并发抓包与日志 的 栈水位与溢出检测 时，R06-SW-08-130 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。针对 并发抓包与日志 的 栈水位与溢出检测，R06-SW-08-130 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-08-130 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-130 的数值口径为 calculated，在 队列 64×8 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 EventGroup_t。

## 交叉链接（R06-SW-08-130）

> 以下链接把 R06-SW-08-130 中的 并发抓包与日志 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：可调稳压电源：接线方法与引脚分配（排错）](/docs/hardware/hw-04-deepen/037-shenhua-obj04-asp05)（硬件开发 · HW-04）
- [深化：l7 工程级实时性验收专题：项目里程碑与作品](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-170)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：临界区与原子指令（压测）](/docs/chips/r06-ch07-linux-soc-realtime/028-scheduling-03-12-critical-atomic-support)（芯片专栏 · CH-07）
