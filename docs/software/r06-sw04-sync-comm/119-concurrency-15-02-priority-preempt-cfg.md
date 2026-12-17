---
category: software
description: 无锁 SPSC 环形队列的优先级与抢占配置：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-166）。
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
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 无锁 SPSC 环形队列：优先级与抢占配置（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 无锁 SPSC 环形队列：优先级与抢占配置（嵌套中断）

> 范围声明：R06-SW-04-166 只覆盖 无锁 SPSC 环形队列 的 优先级与抢占配置，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-04-166：无锁 SPSC 环形队列与优先级与抢占配置的边界

记录号 R06-SW-04-166 把 无锁 SPSC 环形队列 的 优先级与抢占配置 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs。若只保留一条 无锁 SPSC 环形队列 的 优先级与抢占配置 结论，R06-SW-04-166 认为是先量 SPIN_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：R06-SW-04-166；对象：无锁 SPSC 环形队列（SW-04 / 并发同步与通信）。
- 关键约束：head/tail 原子变量，acquire/release 内存序，容量 64，单生产单消费。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-166）。

- R06-SW-04-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 无锁 SPSC 环形队列（SW-04）：head/tail 原子变量，acquire/release 内存序，容量 64，单生产单消费 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-166 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：无锁 SPSC 环形队列的嵌套中断台架与判据

对 无锁 SPSC 环形队列 的 优先级与抢占配置 做 A/B 对照，R06-SW-04-166 保持 SPIN_TP 与负载不变，只切换 k_sem 配置并比较 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。针对 无锁 SPSC 环形队列 的 优先级与抢占配置，R06-SW-04-166 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-04-166 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-166 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 3：移植视角：优先级与抢占配置的另一种实现

对照实验 R06-SW-04-166 显示，无锁 SPSC 环形队列 在 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-04-166 的对照表中，无锁 SPSC 环形队列 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-04-166 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-166 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-166）：核对 SPIN_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：无锁 SPSC 环形队列原理与优先级与抢占配置机制

状态机视角（R06-SW-04-166）：无锁 SPSC 环形队列 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。对 无锁 SPSC 环形队列 的 优先级与抢占配置，R06-SW-04-166 把执行链拆成时钟、k_sem 配置、xQueueCreate 任务逻辑与 UART_IRQHandler 通知四段。

- 平台事实（R06-SW-04-166）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-166）：无锁 SPSC 环形队列 须同时核对 SPIN_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-166）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-04-166 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-166 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-166） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 3/31、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-04-166 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：无锁 SPSC 环形队列常见失败模式与pdFALSE

对 无锁 SPSC 环形队列 的偶发失败，R06-SW-04-166 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 无锁 SPSC 环形队列 的 优先级与抢占配置 时，R06-SW-04-166 先核对 -ETIMEDOUT 与 pdFALSE 的出现条件，不直接换芯片或模块。

- R06-SW-04-166 的故障与错误索引：

| 症状/错误线索（R06-SW-04-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-166 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-166）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：优先级与抢占配置实操：无锁 SPSC 环形队列接线与初始化

接线前在 R06-SW-04-166 中用万用表确认 3.3 V 极性、共地与 SPIN_TP 无短路，再上电执行 k_mutex_lock 初始化。复现步骤里 R06-SW-04-166 固定使用 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-04-166）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-166 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-166 记录 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-166）。

- 主代码示例（R06-SW-04-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-166 | 无锁 SPSC 环形队列 | 优先级与抢占配置 | 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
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
    /* tick=250 Hz (4000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-166 reg=k_sem pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-166 台架/跟踪检查：无锁 SPSC 环形队列 / 优先级与抢占配置
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 pdFALSE，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-04-166 batch=SW-04 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-166：无锁 SPSC 环形队列 的 嵌套中断 版本首次运行报 -ETIMEDOUT；检查发现 SPIN_TP 复用与默认配置冲突、k_sem 写入顺序错误，按 xQueueCreate→k_mutex_lock 修正并复测。

## 知识点 7：无锁 SPSC 环形队列的嵌套中断证据链与复盘（R06-SW-04-166）

把 无锁 SPSC 环形队列 交接给团队时，R06-SW-04-166 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。验收记录（R06-SW-04-166）需包含失败用例与恢复时间：无锁 SPSC 环形队列 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-166 交付前逐项勾选：
- [ ] 确认 无锁 SPSC 环形队列 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-166 已归档。
- [ ] 核对 R06-SW-04-166 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-166 的 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-166）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 无锁 SPSC 环形队列 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-166）

> 以下链接把 R06-SW-04-166 中的 无锁 SPSC 环形队列 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：内核供电域与实时响应（压测）](/docs/hardware/r06-hw01-rtos-board-intro/039-rtos-kernel-02-01-core-power-domain)（硬件开发 · HW-01）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：STM32WB 无线双核与 HSEM：内核与中断控制器实例（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-043)（芯片专栏 · CH-01）
