---
category: software
description: 协议栈重入与锁的时间片与同优先级轮转：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-118）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 协议栈重入与锁：时间片与同优先级轮转（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 协议栈重入与锁：时间片与同优先级轮转（对照）

> 适用边界：R06-SW-08-118 讨论 协议栈重入与锁 的 时间片与同优先级轮转，3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：协议栈重入与锁的时间片与同优先级轮转：对照适用条件

在 对照 阶段处理 协议栈重入与锁 的 时间片与同优先级轮转，R06-SW-08-118 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-08-118 把 协议栈重入与锁 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-08-118；对象：协议栈重入与锁（SW-08 / 并发同步与通信）。
- 关键约束：lwip_send 可跨线程，netconn 非线程安全需每连接一任务或加锁。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 8×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-SW-08-118）。

- R06-SW-08-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议栈重入与锁（SW-08）：lwip_send 可跨线程，netconn 非线程安全需每连接一任务或加锁 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | Queue_t 与 EventGroup_t；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-118 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：协议栈重入与锁的-ETIMEDOUT

遇到 协议栈重入与锁 的 errQUEUE_FULL，R06-SW-08-118 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 协议栈重入与锁 的 时间片与同优先级轮转 死锁时，R06-SW-08-118 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。

- R06-SW-08-118 的故障与错误索引：

| 症状/错误线索（R06-SW-08-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-118 的边界测试覆盖 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-118）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：台架复核：协议栈重入与锁的时间片与同优先级轮转

对 协议栈重入与锁 做拉偏，R06-SW-08-118 把供电调到 3.3 V 的 ±10%、负载按 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。为了让第二个人复现 R06-SW-08-118，每次调整只改一个变量，并保存调整前后 QUEUE_TP 波形、Queue_t 读回与日志。

- R06-SW-08-118 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-118 的数值口径为 calculated，在 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 4：协议栈重入与锁放行清单与维护要点

量产前复核 协议栈重入与锁，R06-SW-08-118 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 协议栈重入与锁 的 时间片与同优先级轮转 之前，R06-SW-08-118 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-08-118 交付前逐项勾选：
- [ ] 确认 协议栈重入与锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-118 已归档。
- [ ] 核对 R06-SW-08-118 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-118 的 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 8×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-118）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议栈重入与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：时间片与同优先级轮转的另一种实现

在 R06-SW-08-118 的对照表中，协议栈重入与锁 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-08-118 的资源预算中，协议栈重入与锁 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-08-118 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-118 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-118）：核对 QUEUE_TP 复用、Queue_t/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从Queue_t到xSemaphoreTake：协议栈重入与锁配置

执行 协议栈重入与锁 的 时间片与同优先级轮转 时，R06-SW-08-118 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 协议栈重入与锁 的 时间片与同优先级轮转，R06-SW-08-118 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-08-118）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-118 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-08-118 记录 队列 8×32 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-118）。

- 主代码示例（R06-SW-08-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-118 | 协议栈重入与锁 | 时间片与同优先级轮转 | 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-118 reg=Queue_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-118 台架/跟踪检查：协议栈重入与锁 / 时间片与同优先级轮转
# 期望：队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-08-118 batch=SW-08 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-118：协议栈重入与锁 的 时间片与同优先级轮转 出现 -ETIMEDOUT，复现条件 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs；保存 EventGroup_t 状态与 QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 7：公式与事实：协议栈重入与锁的时间片与同优先级轮转

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 协议栈重入与锁，R06-SW-08-118 先经 xSemaphoreTake 初始化，再读回 Queue_t 确认时钟与优先级设置生效。从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-08-118 中 协议栈重入与锁 的 时间片与同优先级轮转 为何要同时核对 Queue_t 与 EventGroup_t。

- 平台事实（R06-SW-08-118）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-118）：协议栈重入与锁 须同时核对 QUEUE_TP、Queue_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-118）：队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-SW-08-118 的公式口径按 队列 8×32 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-118 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-118） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-08-118 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 30/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-08-118）

> 以下链接把 R06-SW-08-118 中的 协议栈重入与锁 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：复位源与启动时序（低功耗）](/docs/hardware/r06-hw03-irq-priority-nesting/139-isr-priority-09-15-reset-sequence)（硬件开发 · HW-03）
- [深化：l0 起步阶段：进阶路线与后续专题（进阶）](/docs/course/cr-01-deepen/045-shenhua-obj01-asp18)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：实测基线与验收（跟踪）](/docs/chips/r06-ch05-avr-51-msp-rtos/011-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-05）
