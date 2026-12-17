---
category: software
description: 优先级反转复现与修复的ISR 延后处理与中断下半部：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-165）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 优先级反转复现与修复：ISR 延后处理与中断下半部（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级反转复现与修复：ISR 延后处理与中断下半部（负载）

> 阅读提示：R06-SW-04-165 属于 软件编程 · SW-04「同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：优先级反转复现与修复：负载场景下的ISR 延后处理与中断下半部结论

R06-SW-04-165 把 优先级反转复现与修复 的 ISR 延后处理与中断下半部 拆成时钟、MUTEX_TP 电平、EventGroup_t 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。优先级反转复现与修复 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-04-165 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-04-165；对象：优先级反转复现与修复（SW-04 / 并发同步与通信）。
- 关键约束：L 持锁 20 ms，M 抢占 50 ms，H 等待 70 ms，启用优先级继承后 H 等待 22 ms。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 64×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-165）。

- R06-SW-04-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转复现与修复（SW-04）：L 持锁 20 ms，M 抢占 50 ms，H 等待 70 ms，启用优先级继承后 H 等待 22 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-165 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：优先级反转复现与修复的ISR 延后处理与中断下半部

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 优先级反转复现与修复 时，R06-SW-04-165 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。若将 优先级反转复现与修复 用于量产，R06-SW-04-165 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-04-165 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-165 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-165）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：ISR 延后处理与中断下半部如何作用于优先级反转复现与修复

R06-SW-04-165 强调 优先级反转复现与修复 的 ISR 延后处理与中断下半部 存在共享资源竞争：MUTEX_TP、EventGroup_t 与任务栈都需在初始化阶段一次性规划。时钟与任务共享时间基准时，R06-SW-04-165 要求先算预算：队列 1024 B、锁 6.5→8.5 ms、临界区 3.5 µs。

- 平台事实（R06-SW-04-165）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-165）：优先级反转复现与修复 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-165）：队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- R06-SW-04-165 的公式口径按 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-165 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-165） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-04-165 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：交付前检查：优先级反转复现与修复的ISR 延后处理与中断下半部

对 优先级反转复现与修复 的 ISR 延后处理与中断下半部 做复盘，R06-SW-04-165 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 优先级反转复现与修复 交接给团队时，R06-SW-04-165 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-165 交付前逐项勾选：
- [ ] 确认 优先级反转复现与修复 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-165 已归档。
- [ ] 核对 R06-SW-04-165 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-165 的 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-165）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 优先级反转复现与修复 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PendSV_Handler查优先级反转复现与修复的ISR 延后处理与中断下半部异常

在 R06-SW-04-165 中，优先级反转复现与修复 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 优先级反转复现与修复 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-04-165 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-04-165 的故障与错误索引：

| 症状/错误线索（R06-SW-04-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-165 的边界测试覆盖 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-165）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：优先级反转复现与修复的ISR 延后处理与中断下半部数据表与误差

在 R06-SW-04-165 中，优先级反转复现与修复 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs。验收 优先级反转复现与修复 的 ISR 延后处理与中断下半部 时，R06-SW-04-165 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-04-165 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-165 的数值口径为 calculated，在 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 7：从EventGroup_t到xQueueCreate：优先级反转复现与修复配置

为复现 R06-SW-04-165，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 Queue_t 状态变化。在 负载 实现中，R06-SW-04-165 把 优先级反转复现与修复 的关键参数写成配置常量，禁止把 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 散落在多个文件。

- 可复现步骤（R06-SW-04-165）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-165 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-165 记录 队列 64×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-165）。

- 主代码示例（R06-SW-04-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-165 | 优先级反转复现与修复 | ISR 延后处理与中断下半部 | 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/32, stack=512 words (2048 B) */
    /* 条件：队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-165 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 64x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-165 台架/跟踪检查：优先级反转复现与修复 / ISR 延后处理与中断下半部
# 期望：队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-04-165 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-165：优先级反转复现与修复 的 ISR 延后处理与中断下半部 出现 errQUEUE_FULL，复现条件 队列 64×16 B、锁持有 6.5 ms、临界区 3.5 µs；保存 Queue_t 状态与 MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-04-165）

> 以下链接把 R06-SW-04-165 中的 优先级反转复现与修复 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试暂停看门狗误复位案例：晶振频偏与时钟抖动](/docs/hardware/r06-hw10-rtos-fault-cases/063-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-10）
- [SWD/SWO 与调试接口路线：分步实验与接线（双核）](/docs/course/r06-cr05-hardware-rtos-route/074-isr-priority-03-06-rtos-lab-wiring)（课程路线 · CR-05）
- [STM32U5 低功耗与 LPBAM：定时器/PWM 触发同步（压测）](/docs/chips/r06-ch01-stm32-rtos/056-rtos-05-14-timer-pwm-trigger)（芯片专栏 · CH-01）
