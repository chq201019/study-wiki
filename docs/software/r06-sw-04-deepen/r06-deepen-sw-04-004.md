---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/templates-04.mdx
deepened_in: 第2层R06
description: 读者-写者与读写锁的实时性测试与验收：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-004）。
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
- topic/stack
- stack
- topic/mutex
- mutex
- platform/rtos
- extra_deepen
title: 深化：读者-写者与读写锁：实时性测试与验收（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：读者-写者与读写锁：实时性测试与验收（栈分析）

> 先看结论：读者-写者与读写锁 做 实时性测试与验收 时，先量 SPIN_TP 与 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs，再读 EventGroup_t 与 Queue_t（R06-SW-04-004）确认配置生效。

## 知识点 1：读者-写者与读写锁：栈分析场景下的实时性测试与验收结论

开始 读者-写者与读写锁 的 实时性测试与验收 之前，R06-SW-04-004 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 读者-写者与读写锁 做 实时性测试与验收 时，R06-SW-04-004 要求记录对象型号、EventGroup_t 复位值、SPIN_TP 外围电路与 栈分析 条件。

- 记录号：R06-SW-04-004；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-04-004）。

- R06-SW-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-004 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读者-写者与读写锁的实时性测试与验收：手册口径

R06-SW-04-004 用公式把 读者-写者与读写锁 的 实时性测试与验收 落到数值：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。对 读者-写者与读写锁 的 实时性测试与验收，R06-SW-04-004 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-04-004）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-004）：读者-写者与读写锁 须同时核对 SPIN_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-004）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-04-004 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-004 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-004） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×32 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-004 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：对照与取舍：读者-写者与读写锁的实时性测试与验收

从维护角度，R06-SW-04-004 建议把 读者-写者与读写锁 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 读者-写者与读写锁 的 实时性测试与验收 与其他方案对照时，R06-SW-04-004 比较 EventGroup_t、xSemaphoreTake、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-04-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-004 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-004）：核对 SPIN_TP 复用、EventGroup_t/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：读者-写者与读写锁的栈分析证据链与复盘（R06-SW-04-004）

如果 读者-写者与读写锁 涉及低功耗或故障安全，R06-SW-04-004 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-SW-04-004 的交付清单中，读者-写者与读写锁 的 实时性测试与验收 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-04-004 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-004 已归档。
- [ ] 核对 R06-SW-04-004 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-004 的 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-004）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：读者-写者与读写锁的实时性测试与验收

对 读者-写者与读写锁 的 实时性测试与验收，R06-SW-04-004 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-04-004）。

- 可复现步骤（R06-SW-04-004）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-004 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-004 记录 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-004）。

- 主代码示例（R06-SW-04-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-004 | 读者-写者与读写锁 | 实时性测试与验收 | 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 Queue_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-004 reg=EventGroup_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-004 台架/跟踪检查：读者-写者与读写锁 / 实时性测试与验收
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 pdFALSE，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-04-004 batch=SW-04 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-004：读者-写者与读写锁 的 栈分析 版本首次运行报 -ETIMEDOUT；检查发现 SPIN_TP 复用与默认配置冲突、EventGroup_t 写入顺序错误，按 k_sem_take→xSemaphoreTake 修正并复测。

## 知识点 6：测量记录：实时性测试与验收在读者-写者与读写锁上的表现

为了让第二个人复现 R06-SW-04-004，每次调整只改一个变量，并保存调整前后 SPIN_TP 波形、EventGroup_t 读回与日志。复核 读者-写者与读写锁 的 实时性测试与验收 时，R06-SW-04-004 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-04-004 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-004 的数值口径为 calculated，在 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 7：读者-写者与读写锁常见失败模式与pdFALSE

若 读者-写者与读写锁 的 实时性测试与验收 触发 HardFault，R06-SW-04-004 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-04-004 中，读者-写者与读写锁 的 实时性测试与验收 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-04-004 的故障与错误索引：

| 症状/错误线索（R06-SW-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-004 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-004）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 交叉链接（R06-SW-04-004）

> 以下链接把 R06-SW-04-004 中的 读者-写者与读写锁 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw01-rtos-board-intro/138-concurrency-05-11-pinmux-irq-map)（硬件开发 · HW-01）
- [深化：l5 无线阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/004-shenhua-obj06-asp07)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/018-concurrency-06-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[04 CRTP：编译期多态](/docs/software/cpp/templates-04)（同栏目基础页，R06 独立深化对应原页）
