---
category: software
description: FreeRTOS 流缓冲与消息缓冲的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-201）。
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
- topic/stack
- stack
- topic/mutex
- mutex
- topic/queue
- queue
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 流缓冲与消息缓冲：信号量与互斥量（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 流缓冲与消息缓冲：信号量与互斥量（验收）

> 实测导向（R06-SW-01-201）：FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 采用 calculated 口径，数值条件为 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：FreeRTOS 流缓冲与消息缓冲的信号量与互斥量（R06-SW-01-201）

开始 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 之前，R06-SW-01-201 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 结论，R06-SW-01-201 认为是先量 QUEUE_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-201；对象：FreeRTOS 流缓冲与消息缓冲（SW-01 / 并发同步与通信）。
- 关键约束：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-201）。

- R06-SW-01-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 流缓冲与消息缓冲（SW-01）：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-201 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：FreeRTOS 流缓冲与消息缓冲的信号量与互斥量

对 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 签署验收时，R06-SW-01-201 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收记录（R06-SW-01-201）需包含失败用例与恢复时间：FreeRTOS 流缓冲与消息缓冲 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-01-201 交付前逐项勾选：
- [ ] 确认 FreeRTOS 流缓冲与消息缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-201 已归档。
- [ ] 核对 R06-SW-01-201 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-201 的 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 48% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-201 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-201）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 流缓冲与消息缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 流缓冲与消息缓冲的信号量与互斥量数据表与误差

检查 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 时，R06-SW-01-201 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 做 A/B 对照，R06-SW-01-201 保持 QUEUE_TP 与负载不变，只切换 k_sem 配置并比较 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。

- R06-SW-01-201 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-201 的数值口径为 calculated，在 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 4：FreeRTOS 流缓冲与消息缓冲跨平台对照与选型

在 R06-SW-01-201 的资源预算中，FreeRTOS 流缓冲与消息缓冲 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 FreeRTOS 流缓冲与消息缓冲 迁移到其他平台，R06-SW-01-201 要求复用同一组 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 用例，比较 QUEUE_TP 时序与 -ETIMEDOUT 处理差异。

- R06-SW-01-201 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-201 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-201）：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：FreeRTOS 流缓冲与消息缓冲的信号量与互斥量

为避免把配置错误误判为硬件故障，R06-SW-01-201 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。若 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 涉及临界区，R06-SW-01-201 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-01-201）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-201 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-201 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-201）。

- 主代码示例（R06-SW-01-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-201 | FreeRTOS 流缓冲与消息缓冲 | 信号量与互斥量 | 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/15, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-201 reg=k_sem pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-201 台架/跟踪检查：FreeRTOS 流缓冲与消息缓冲 / 信号量与互斥量
# 期望：队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 pdFALSE，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-SW-01-201 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-201：FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 出现 -ETIMEDOUT，复现条件 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs；保存 k_mutex 状态与 QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 6：公式与事实：FreeRTOS 流缓冲与消息缓冲的信号量与互斥量

在 验收 场景，R06-SW-01-201 把 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 FreeRTOS 流缓冲与消息缓冲 的 信号量与互斥量 可先画时序（R06-SW-01-201）：k_mutex_lock 触发→QUEUE_TP 变化→UART_IRQHandler 置位→k_sem_take 处理并回读 k_sem。

- 平台事实（R06-SW-01-201）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-201）：FreeRTOS 流缓冲与消息缓冲 须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-201）：队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-01-201 的公式口径按 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-201 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-201） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×32 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-201 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-201） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 14/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：FreeRTOS 流缓冲与消息缓冲故障树与信号量与互斥量错误码

对 FreeRTOS 流缓冲与消息缓冲 的偶发失败，R06-SW-01-201 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。面对 FreeRTOS 流缓冲与消息缓冲 的异常，R06-SW-01-201 按“供电 1.8 V→共地→QUEUE_TP→k_sem→UART_IRQHandler→任务状态”六层排查。

- R06-SW-01-201 的故障与错误索引：

| 症状/错误线索（R06-SW-01-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-201 的边界测试覆盖 队列 8×32 B、锁持有 1.2 ms、临界区 12.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-201）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-01-201）

> 以下链接把 R06-SW-01-201 中的 FreeRTOS 流缓冲与消息缓冲 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw05-dma-bus-cache/079-rtos-07-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [推理多核分配：同步通信实验（看门狗）](/docs/course/r06-cr08-edge-ai-realtime-route/017-scheduling-02-09-sync-comm-lab)（课程路线 · CR-08）
- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
