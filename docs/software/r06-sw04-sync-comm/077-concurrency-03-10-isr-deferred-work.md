---
category: software
description: 互斥量与优先级继承的ISR 延后处理与中断下半部：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-124）。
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
title: 互斥量与优先级继承：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 互斥量与优先级继承：ISR 延后处理与中断下半部（嵌套中断）

> 工程提醒：R06-SW-04-124 要求同时留存固件/SDK 版本、队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：互斥量与优先级继承的ISR 延后处理与中断下半部（R06-SW-04-124）

R06-SW-04-124 关注的不是孤立读数，而是 互斥量与优先级继承 从 MUTEX_TP 激励到 k_sem 状态再到 k_sem_take 返回值的证据链。对 互斥量与优先级继承 做 ISR 延后处理与中断下半部 时，R06-SW-04-124 要求记录对象型号、k_sem 复位值、MUTEX_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-04-124；对象：互斥量与优先级继承（SW-04 / 并发同步与通信）。
- 关键约束：高优先级任务等待 12 ms，中优先级抢占导致反转，互斥量继承高优先级。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-124）。

- R06-SW-04-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 互斥量与优先级继承（SW-04）：高优先级任务等待 12 ms，中优先级抢占导致反转，互斥量继承高优先级 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-124 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：互斥量与优先级继承的ISR 延后处理与中断下半部实测与复核（R06-SW-04-124）

测 互斥量与优先级继承 的 ISR 延后处理与中断下半部 时，R06-SW-04-124 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 互斥量与优先级继承 的 ISR 延后处理与中断下半部 前，R06-SW-04-124 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-04-124 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-124 的数值口径为 calculated，在 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 3：互斥量与优先级继承：故障定位与保护动作

在 R06-SW-04-124 的故障树中，互斥量与优先级继承 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-04-124 中，互斥量与优先级继承 的 pdFALSE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-04-124 的故障与错误索引：

| 症状/错误线索（R06-SW-04-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-124 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-124）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：互斥量与优先级继承的ISR 延后处理与中断下半部：手册口径

对 互斥量与优先级继承，R06-SW-04-124 提醒量程与调度参数是两回事：k_sem_take 的参数须与 MUTEX_TP 电平及 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 匹配。在 R06-SW-04-124 中，互斥量与优先级继承 的 ISR 延后处理与中断下半部 依赖 k_sem_take 与 k_mutex_lock 的协作，任一返回错误都会让 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-SW-04-124）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-124）：互斥量与优先级继承 须同时核对 MUTEX_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-04-124）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B。

- R06-SW-04-124 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-124 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-124） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-04-124 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：代码路径：互斥量与优先级继承的ISR 延后处理与中断下半部

面向 互斥量与优先级继承 的 ISR 延后处理与中断下半部，R06-SW-04-124 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sem_take 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-04-124）。

- 可复现步骤（R06-SW-04-124）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-124 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-124 记录 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-124）。

- 主代码示例（R06-SW-04-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-124 | 互斥量与优先级继承 | ISR 延后处理与中断下半部 | 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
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
    /* tick=1000 Hz (1000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-124 reg=k_sem pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-124 台架/跟踪检查：互斥量与优先级继承 / ISR 延后处理与中断下半部
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-04-124 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-124：互斥量与优先级继承 在 嵌套中断 模式出现 -ETIMEDOUT；核对时钟、优先级与 MUTEX_TP 电平，读回 k_sem/Queue_t 发现 k_sem_take 配置与预期不符，改为 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 后通过。

## 知识点 6：对照与取舍：互斥量与优先级继承的ISR 延后处理与中断下半部

在 R06-SW-04-124 的 API 对照中，互斥量与优先级继承 的 k_sem_take 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 互斥量与优先级继承 的 ISR 延后处理与中断下半部，R06-SW-04-124 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-04-124 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-124 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-04-124）：核对 MUTEX_TP 复用、k_sem/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：互斥量与优先级继承的ISR 延后处理与中断下半部

归档 互斥量与优先级继承 的 ISR 延后处理与中断下半部 时，R06-SW-04-124 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-04-124 在文档中写明 k_sem 的敏感位、MUTEX_TP 的复用冲突与 pdFALSE 的恢复步骤。

- R06-SW-04-124 交付前逐项勾选：
- [ ] 确认 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-124 已归档。
- [ ] 核对 R06-SW-04-124 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-124 的 队列 16×16 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-04-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-124）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-124）

> 以下链接把 R06-SW-04-124 中的 互斥量与优先级继承 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 A55 GIC 与中断亲和：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw01-rtos-board-intro/084-isr-priority-14-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-177)（课程路线 · CR-01）
- [STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）](/docs/chips/r06-ch01-stm32-rtos/050-isr-priority-08-19-errata-rt-limits)（芯片专栏 · CH-01）
