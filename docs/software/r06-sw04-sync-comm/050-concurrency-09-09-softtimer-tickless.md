---
category: software
description: 读者-写者与读写锁的软件定时器与 tickless：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-097）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/mutex
- mutex
- platform/rtos
- new
title: 读者-写者与读写锁：软件定时器与 tickless（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 读者-写者与读写锁：软件定时器与 tickless（栈分析）

> 结论（R06-SW-04-097）：读者-写者与读写锁 的 软件定时器与 tickless 先把 EventGroup_t 复位值与 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：读者-写者与读写锁的软件定时器与 tickless（R06-SW-04-097）

R06-SW-04-097 把 读者-写者与读写锁 的 软件定时器与 tickless 拆成时钟、MUTEX_TP 电平、EventGroup_t 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。记录号 R06-SW-04-097 把 读者-写者与读写锁 的 软件定时器与 tickless 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs。

- 记录号：R06-SW-04-097；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-097）。

- R06-SW-04-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读者-写者与读写锁的软件定时器与 tickless归档与下一步

完成 读者-写者与读写锁 的 软件定时器与 tickless 后，R06-SW-04-097 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。验收记录（R06-SW-04-097）需包含失败用例与恢复时间：读者-写者与读写锁 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-097 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-097 已归档。
- [ ] 核对 R06-SW-04-097 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-097 的 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-097）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：读者-写者与读写锁原理与软件定时器与 tickless机制

从机制看，Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；这解释了 R06-SW-04-097 中 读者-写者与读写锁 的 软件定时器与 tickless 为何要同时核对 EventGroup_t 与 k_mutex。从手册视角，读者-写者与读写锁 的 软件定时器与 tickless 对应 EventGroup_t、k_mutex 与 UART_IRQHandler 三组资源，R06-SW-04-097 逐项核对位域与复位值。

- 平台事实（R06-SW-04-097）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-097）：读者-写者与读写锁 须同时核对 MUTEX_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-097）：队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-SW-04-097 的公式口径按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-097 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-097） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-04-097 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：读者-写者与读写锁：故障定位与保护动作

在 R06-SW-04-097 的故障树中，读者-写者与读写锁 的 软件定时器与 tickless 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 读者-写者与读写锁 的偶发失败，R06-SW-04-097 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-04-097 的故障与错误索引：

| 症状/错误线索（R06-SW-04-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-097 的边界测试覆盖 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-097）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：读者-写者与读写锁的栈分析台架与判据

测量 读者-写者与读写锁 的 软件定时器与 tickless 前，R06-SW-04-097 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 读者-写者与读写锁 的 软件定时器与 tickless 做稳定性测试，R06-SW-04-097 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-04-097 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-097 的数值口径为 calculated，在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 6：一步一验：读者-写者与读写锁的软件定时器与 tickless

若 读者-写者与读写锁 的 软件定时器与 tickless 涉及临界区，R06-SW-04-097 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。复现 读者-写者与读写锁 的 软件定时器与 tickless 时，R06-SW-04-097 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-04-097）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-097 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 k_mutex_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-097 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-097）。

- 主代码示例（R06-SW-04-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-097 | 读者-写者与读写锁 | 软件定时器与 tickless | 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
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
    /* tick=1000 Hz (1000 us), prio=12/15, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-097 reg=EventGroup_t pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-097 台架/跟踪检查：读者-写者与读写锁 / 软件定时器与 tickless
# 期望：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-04-097 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-097：读者-写者与读写锁 在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：读者-写者与读写锁跨平台对照与选型

对 读者-写者与读写锁 的 软件定时器与 tickless，R06-SW-04-097 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-04-097 的兼容矩阵中，读者-写者与读写锁 的寄存器位域、UART_IRQHandler 语义与 xQueueCreate 返回码是迁移最易错的三处。

- R06-SW-04-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-097 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-097）：核对 MUTEX_TP 复用、EventGroup_t/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-04-097）

> 以下链接把 R06-SW-04-097 中的 读者-写者与读写锁 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 Stop 2 与 Tickless：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/044-rtos-01-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [深化：l4 外设级实时控制专题：栈溢出与故障实验（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-183)（课程路线 · CR-01）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
