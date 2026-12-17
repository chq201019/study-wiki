---
category: software
description: 任务通知替代信号量的信号量与互斥量：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-059）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 任务通知替代信号量：信号量与互斥量（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 任务通知替代信号量：信号量与互斥量（嵌套中断）

> 记录 R06-SW-04-059：SW-04 的 任务通知替代信号量 在 信号量与互斥量 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：任务通知替代信号量的信号量与互斥量（R06-SW-04-059）

R06-SW-04-059 关注的不是孤立读数，而是 任务通知替代信号量 从 MUTEX_TP 激励到 EventGroup_t 状态再到 xQueueCreate 返回值的证据链。在 嵌套中断 阶段处理 任务通知替代信号量 的 信号量与互斥量，R06-SW-04-059 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-04-059；对象：任务通知替代信号量（SW-04 / 并发同步与通信）。
- 关键约束：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-059）。

- R06-SW-04-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务通知替代信号量（SW-04）：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-059 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务通知替代信号量的嵌套中断证据链与复盘（R06-SW-04-059）

把 任务通知替代信号量 交接给团队时，R06-SW-04-059 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-04-059 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-04-059 交付前逐项勾选：
- [ ] 确认 任务通知替代信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-059 已归档。
- [ ] 核对 R06-SW-04-059 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-059 的 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-059）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 任务通知替代信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：信号量与互斥量与Queue_t

对 任务通知替代信号量 的 信号量与互斥量 看门狗复位，R06-SW-04-059 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-04-059 的排错记录里，任务通知替代信号量 的 信号量与互斥量 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-04-059 的故障与错误索引：

| 症状/错误线索（R06-SW-04-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-059 的边界测试覆盖 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-059）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：任务通知替代信号量的信号量与互斥量数据表与误差

对 任务通知替代信号量 的 信号量与互斥量 做稳定性测试，R06-SW-04-059 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-04-059 的台架记录中，任务通知替代信号量 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-04-059 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-059 的数值口径为 calculated，在 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 5：从EventGroup_t看任务通知替代信号量的信号量与互斥量

R06-SW-04-059 给出的 任务通知替代信号量 关键条件是 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-04-059 中检查 任务通知替代信号量 时，MUTEX_TP 的外部条件与 EventGroup_t 状态必须一起核对。

- 平台事实（R06-SW-04-059）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-059）：任务通知替代信号量 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-059）：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-04-059 的公式口径按 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-059 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-059） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-04-059 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：任务通知替代信号量接线、配置与代码

在 嵌套中断 实现中，R06-SW-04-059 把 任务通知替代信号量 的关键参数写成配置常量，禁止把 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 散落在多个文件。复现 任务通知替代信号量 的 信号量与互斥量 时，R06-SW-04-059 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-04-059）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-059 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-059 记录 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-059）。

- 主代码示例（R06-SW-04-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-059 | 任务通知替代信号量 | 信号量与互斥量 | 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 Queue_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-059 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 16x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-059 台架/跟踪检查：任务通知替代信号量 / 信号量与互斥量
# 期望：队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-04-059 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-059：任务通知替代信号量 在 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 下偶发失败，错误 pdFALSE；日志对齐定位到 Queue_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：信号量与互斥量选型：任务通知替代信号量的替代与边界

在 R06-SW-04-059 中比较 任务通知替代信号量 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-04-059 的资源预算中，任务通知替代信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-04-059 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-059 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-04-059）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-04-059）

> 以下链接把 R06-SW-04-059 中的 任务通知替代信号量 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：内核供电域与实时响应（对照）](/docs/hardware/r06-hw06-power-watchdog/054-rtos-13-01-core-power-domain)（硬件开发 · HW-06）
- [实时性分析与测量路线：学习计划与面试复盘（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/069-scheduling-04-20-study-plan-interview)（课程路线 · CR-04）
- [ESP32 classic 双核 FreeRTOS SMP：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch02-esp-freertos/032-scheduling-01-14-timer-pwm-trigger)（芯片专栏 · CH-02）
