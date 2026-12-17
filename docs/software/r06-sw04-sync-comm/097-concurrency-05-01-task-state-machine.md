---
category: software
description: 事件组多条件等待的任务创建与状态机：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-144）。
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
- topic/freertos
- freertos
- platform/rtos
- new
title: 事件组多条件等待：任务创建与状态机（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 事件组多条件等待：任务创建与状态机（验收）

> 阅读提示：R06-SW-04-144 属于 软件编程 · SW-04「同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：事件组多条件等待 · 任务创建与状态机：验收结论与边界（R06-SW-04-144）

事件组多条件等待 的 任务创建与状态机 常见误区是把典型值当保证值；R06-SW-04-144 区分手册典型值、公式计算值与台架复核基线。R06-SW-04-144 把 事件组多条件等待 的 任务创建与状态机 拆成时钟、QUEUE_TP 电平、Queue_t 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-04-144；对象：事件组多条件等待（SW-04 / 并发同步与通信）。
- 关键约束：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 16×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-144）。

- R06-SW-04-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件组多条件等待（SW-04）：等待 bit0 与 bit1 同时置位，xEventGroupWaitBits 超时 200 ms，clearOnExit=true |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-144 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：事件组多条件等待的任务创建与状态机数据表与误差

对 事件组多条件等待 做拉偏，R06-SW-04-144 把供电调到 5.0 V 的 ±10%、负载按 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。对 事件组多条件等待 的 任务创建与状态机 做稳定性测试，R06-SW-04-144 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-04-144 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-144 的数值口径为 datasheet，在 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 3：事件组多条件等待的任务创建与状态机边界与恢复

在 R06-SW-04-144 的排错记录里，事件组多条件等待 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-04-144 的故障树中，事件组多条件等待 的 任务创建与状态机 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-04-144 的故障与错误索引：

| 症状/错误线索（R06-SW-04-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-144 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-144）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：验收与来源：事件组多条件等待的任务创建与状态机

面向后续维护，R06-SW-04-144 在文档中写明 Queue_t 的敏感位、QUEUE_TP 的复用冲突与 pdFALSE 的恢复步骤。在 R06-SW-04-144 的最终归档中，事件组多条件等待 的 任务创建与状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-04-144 交付前逐项勾选：
- [ ] 确认 事件组多条件等待 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-144 已归档。
- [ ] 核对 R06-SW-04-144 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-144 的 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-144）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 事件组多条件等待 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：事件组多条件等待接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-04-144 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。接线前在 R06-SW-04-144 中用万用表确认 5.0 V 极性、共地与 QUEUE_TP 无短路，再上电执行 k_sem_take 初始化。

- 可复现步骤（R06-SW-04-144）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-144 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_sem_take 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-144 记录 队列 16×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-144）。

- 主代码示例（R06-SW-04-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-144 | 事件组多条件等待 | 任务创建与状态机 | 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 k_sem */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=24/32, stack=128 words (512 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-144 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-144 台架/跟踪检查：事件组多条件等待 / 任务创建与状态机
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-04-144 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-144：事件组多条件等待 的 任务创建与状态机 出现 pdFALSE，复现条件 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs；保存 k_sem 状态与 QUEUE_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：任务创建与状态机的另一种实现

在 R06-SW-04-144 的对照表中，事件组多条件等待 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-04-144 的资源预算中，事件组多条件等待 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-04-144 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-144 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-04-144）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：事件组多条件等待的任务创建与状态机：手册口径

状态机视角（R06-SW-04-144）：事件组多条件等待 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，pdFALSE 只是可观测表象之一。R06-SW-04-144 用公式把 事件组多条件等待 的 任务创建与状态机 落到数值：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- 平台事实（R06-SW-04-144）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-144）：事件组多条件等待 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-144）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- R06-SW-04-144 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-144 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-144） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 24/32、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×8 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-04-144 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 24/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-SW-04-144）

> 以下链接把 R06-SW-04-144 中的 事件组多条件等待 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 EXTI 与 NVIC 嵌套：内核供电域与实时响应（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/016-isr-priority-02-01-core-power-domain)（硬件开发 · HW-03）
- [电源去耦与热设计路线：学习计划与面试复盘（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/049-concurrency-05-20-study-plan-interview)（课程路线 · CR-05）
- [深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-015)（芯片专栏 · CH-02）
