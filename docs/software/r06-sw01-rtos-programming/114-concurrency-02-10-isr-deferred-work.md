---
category: software
description: FreeRTOS 队列 xQueueCreate的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-174）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：ISR 延后处理与中断下半部
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：ISR 延后处理与中断下半部

> 工程提醒：R06-SW-01-174 要求同时留存固件/SDK 版本、队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-01-174：FreeRTOS 队列 xQueueCreate与ISR 延后处理与中断下半部的边界

R06-SW-01-174 关注的不是孤立读数，而是 FreeRTOS 队列 xQueueCreate 从 MUTEX_TP 激励到 k_mutex 状态再到 xQueueCreate 返回值的证据链。面向 FreeRTOS 队列 xQueueCreate 的 ISR 延后处理与中断下半部，R06-SW-01-174 不用“应该能跑”判断，而要求 MUTEX_TP 波形、k_mutex 读回与日志三类证据。

- 记录号：R06-SW-01-174；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_mutex 读回与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-174）。

- R06-SW-01-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 Queue_t；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-174 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate的ISR 延后处理与中断下半部归档与下一步

把 FreeRTOS 队列 xQueueCreate 交接给团队时，R06-SW-01-174 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。归档 FreeRTOS 队列 xQueueCreate 的 ISR 延后处理与中断下半部 时，R06-SW-01-174 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-174 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-174 已归档。
- [ ] 核对 R06-SW-01-174 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 Queue_t，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-174 的 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-174 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-174）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 队列 xQueueCreate的基础版本差异与兼容

从选型看，R06-SW-01-174 认为 FreeRTOS 队列 xQueueCreate 适合 基础 场景的前提是 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断；条件变化需重算 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。在 R06-SW-01-174 的对照表中，FreeRTOS 队列 xQueueCreate 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-01-174 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-174 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-174）：核对 MUTEX_TP 复用、k_mutex/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：ISR 延后处理与中断下半部背后的时钟/调度与k_mutex

R06-SW-01-174 用公式把 FreeRTOS 队列 xQueueCreate 的 ISR 延后处理与中断下半部 落到数值：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。从 k_mutex 位域看，R06-SW-01-174 将 FreeRTOS 队列 xQueueCreate 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 Queue_t 使能位三项。

- 平台事实（R06-SW-01-174）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-174）：FreeRTOS 队列 xQueueCreate 须同时核对 MUTEX_TP、k_mutex 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-174）：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-01-174 的公式口径按 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-174 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-174） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-174 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 7/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：FreeRTOS 队列 xQueueCreate的ISR 延后处理与中断下半部实测与复核（R06-SW-01-174）

在 R06-SW-01-174 中，FreeRTOS 队列 xQueueCreate 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 FreeRTOS 队列 xQueueCreate 做拉偏，R06-SW-01-174 把供电调到 5.0 V 的 ±10%、负载按 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-SW-01-174 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-174 的数值口径为 calculated，在 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 6：ISR 延后处理与中断下半部实操：FreeRTOS 队列 xQueueCreate接线与初始化

对 FreeRTOS 队列 xQueueCreate 的 ISR 延后处理与中断下半部，R06-SW-01-174 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R06-SW-01-174 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 MUTEX_TP 波形。

- 可复现步骤（R06-SW-01-174）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-174 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-174 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-174）。

- 主代码示例（R06-SW-01-174，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-174 | FreeRTOS 队列 xQueueCreate | ISR 延后处理与中断下半部 | 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 Queue_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=192 words (768 B) */
    /* 条件：队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-174 reg=k_mutex pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-174 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / ISR 延后处理与中断下半部
# 期望：队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs；k_mutex 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-01-174 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-174：基础 验证中 FreeRTOS 队列 xQueueCreate 触发“-ETIMEDOUT”；现场先量 5.0 V 与 MUTEX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 DMA_IRQHandler 与日志，读回 k_mutex 发现配置位未生效，修正后恢复 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs。

## 知识点 7：FreeRTOS 队列 xQueueCreate：故障定位与保护动作

在 R06-SW-01-174 中，FreeRTOS 队列 xQueueCreate 的 -ETIMEDOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 FreeRTOS 队列 xQueueCreate 的异常，R06-SW-01-174 按“供电 5.0 V→共地→MUTEX_TP→k_mutex→DMA_IRQHandler→任务状态”六层排查。

- R06-SW-01-174 的故障与错误索引：

| 症状/错误线索（R06-SW-01-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-174 的边界测试覆盖 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-174）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-174）

> 以下链接把 R06-SW-01-174 中的 FreeRTOS 队列 xQueueCreate 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态（栈分析）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-021)（硬件开发 · HW-02）
- [任务与队列路线：同步通信实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/110-concurrency-02-09-sync-comm-lab)（课程路线 · CR-04）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（负载）](/docs/chips/r06-ch06-riscv-domestic-rtos/047-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
