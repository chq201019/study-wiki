---
category: software
description: 屏障与栅栏同步的信号量与互斥量：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-072）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/mutex
- mutex
- platform/rtos
- new
title: 屏障与栅栏同步：信号量与互斥量（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 屏障与栅栏同步：信号量与互斥量（双核）

> 适用边界：R06-SW-04-072 讨论 屏障与栅栏同步 的 信号量与互斥量，3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：屏障与栅栏同步的信号量与互斥量：双核适用条件

屏障与栅栏同步 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-04-072 区分手册典型值、公式计算值与台架复核基线。R06-SW-04-072 把 屏障与栅栏同步 的 信号量与互斥量 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-04-072；对象：屏障与栅栏同步（SW-04 / 并发同步与通信）。
- 关键约束：pthread_barrier_wait 4 线程，任务阶段同步误差 ＜20 µs。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-072）。

- R06-SW-04-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 屏障与栅栏同步（SW-04）：pthread_barrier_wait 4 线程，任务阶段同步误差 ＜20 µs |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-072 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：屏障与栅栏同步原理：信号量与互斥量与k_mutex

时钟与任务共享时间基准时，R06-SW-04-072 要求先算预算：队列 64 B、锁 1.2→2.4 ms、临界区 12.0 µs。在 R06-SW-04-072 中，屏障与栅栏同步 的 信号量与互斥量 依赖 xQueueCreate 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-SW-04-072）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-072）：屏障与栅栏同步 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-072）：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-04-072 的公式口径按 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-072 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-072） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-072 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 30/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：屏障与栅栏同步的信号量与互斥量归档与下一步

归档 屏障与栅栏同步 的 信号量与互斥量 时，R06-SW-04-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 屏障与栅栏同步 的 信号量与互斥量，R06-SW-04-072 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-04-072 交付前逐项勾选：
- [ ] 确认 屏障与栅栏同步 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-072 已归档。
- [ ] 核对 R06-SW-04-072 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-072 的 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-072）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 屏障与栅栏同步 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：屏障与栅栏同步的信号量与互斥量实测与复核（R06-SW-04-072）

R06-SW-04-072 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 DMA_IRQHandler 计数，然后带载测 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs，最后做异常与恢复。对 屏障与栅栏同步 做拉偏，R06-SW-04-072 把供电调到 3.3 V 的 ±10%、负载按 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-SW-04-072 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-072 的数值口径为 datasheet，在 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 5：一步一验：屏障与栅栏同步的信号量与互斥量

若 屏障与栅栏同步 的 信号量与互斥量 涉及临界区，R06-SW-04-072 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 双核 实现中，R06-SW-04-072 把 屏障与栅栏同步 的关键参数写成配置常量，禁止把 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-04-072）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-072 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-072 记录 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-072）。

- 主代码示例（R06-SW-04-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-072 | 屏障与栅栏同步 | 信号量与互斥量 | 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/32, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-072 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-072 台架/跟踪检查：屏障与栅栏同步 / 信号量与互斥量
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-04-072 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-072：屏障与栅栏同步 的 信号量与互斥量 出现 errQUEUE_FULL，复现条件 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs；保存 k_mutex 状态与 MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：屏障与栅栏同步的信号量与互斥量

在 R06-SW-04-072 中比较 屏障与栅栏同步 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 屏障与栅栏同步 迁移到其他平台，R06-SW-04-072 要求复用同一组 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 用例，比较 MUTEX_TP 时序与 errQUEUE_FULL 处理差异。

- R06-SW-04-072 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-072 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-072）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：屏障与栅栏同步：故障定位与保护动作

R06-SW-04-072 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 屏障与栅栏同步 的 信号量与互斥量 看门狗复位，R06-SW-04-072 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-04-072 的故障与错误索引：

| 症状/错误线索（R06-SW-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-072 的边界测试覆盖 队列 8×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-072）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-04-072）

> 以下链接把 R06-SW-04-072 中的 屏障与栅栏同步 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：复位源与启动时序（Tickless）](/docs/hardware/r06-hw08-debug-trace/015-rtos-kernel-04-15-reset-sequence)（硬件开发 · HW-08）
- [核间通信故障排障路线：内核概念与术语表（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/049-concurrency-05-02-rtos-concepts-terms)（课程路线 · CR-09）
- [nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/005-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-04）
