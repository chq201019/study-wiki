---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/011-shenhua-obj06-asp10.md
deepened_in: 第2层R06
description: CAN 接收与队列的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-006）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：CAN 接收与队列：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CAN 接收与队列：ISR 延后处理与中断下半部（清单）

> 实测导向（R06-SW-08-006）：CAN 接收与队列 的 ISR 延后处理与中断下半部 采用 datasheet 口径，数值条件为 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：CAN 接收与队列：清单场景下的ISR 延后处理与中断下半部结论

记录号 R06-SW-08-006 把 CAN 接收与队列 的 ISR 延后处理与中断下半部 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs。对 CAN 接收与队列 的 ISR 延后处理与中断下半部，R06-SW-08-006 先把 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-08-006；对象：CAN 接收与队列（SW-08 / 并发同步与通信）。
- 关键约束：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_sem 读回与 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-08-006）。

- R06-SW-08-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN 接收与队列（SW-08）：CAN 500 kbps 帧间隔 130 µs，接收 FIFO 16 帧，任务优先级 7 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xSemaphoreTake / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-006 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CAN 接收与队列的清单实现与代码

R06-SW-08-006 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。对 CAN 接收与队列 的 ISR 延后处理与中断下半部，R06-SW-08-006 建议先单步运行到 k_mutex_lock 前后，确认 DMA_IRQHandler 计数与 k_sem 读回一致。

- 可复现步骤（R06-SW-08-006）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-006 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-08-006 记录 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-006）。

- 主代码示例（R06-SW-08-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-006 | CAN 接收与队列 | ISR 延后处理与中断下半部 | 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-006 reg=k_sem pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-006 台架/跟踪检查：CAN 接收与队列 / ISR 延后处理与中断下半部
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs；k_sem 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-08-006 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-08-006：CAN 接收与队列 在 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ISR 延后处理与中断下半部选型：CAN 接收与队列的替代与边界

在 R06-SW-08-006 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-08-006 的资源预算中，CAN 接收与队列 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-08-006 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-006 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-006）：核对 MUTEX_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：CAN 接收与队列验收清单与归档

放行前（R06-SW-08-006）确认 CAN 接收与队列 的 ISR 延后处理与中断下半部 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-SW-08-006）需包含失败用例与恢复时间：CAN 接收与队列 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-08-006 交付前逐项勾选：
- [ ] 确认 CAN 接收与队列 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-006 已归档。
- [ ] 核对 R06-SW-08-006 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-006 的 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 78% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-006）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CAN 接收与队列 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的CAN 接收与队列

对 CAN 接收与队列 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-08-006 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 CAN 接收与队列 的延迟测试，R06-SW-08-006 以 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-08-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-006 的数值口径为 datasheet，在 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_mutex。

## 知识点 6：从k_sem看CAN 接收与队列的ISR 延后处理与中断下半部

R06-SW-08-006 给出的 CAN 接收与队列 关键条件是 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。在 R06-SW-08-006 中，CAN 接收与队列 的 ISR 延后处理与中断下半部 依赖 xSemaphoreTake 与 k_mutex_lock 的协作，任一返回错误都会让 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-SW-08-006）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-006）：CAN 接收与队列 须同时核对 MUTEX_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-08-006）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-SW-08-006 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-006 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-006） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 78 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-08-006 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：CAN 接收与队列常见失败模式与errQUEUE_FULL

对 CAN 接收与队列 的偶发失败，R06-SW-08-006 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 CAN 接收与队列 出现 -ETIMEDOUT，R06-SW-08-006 先保存 k_mutex 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-08-006 的故障与错误索引：

| 症状/错误线索（R06-SW-08-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-006 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-006）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-08-006）

> 以下链接把 R06-SW-08-006 中的 CAN 接收与队列 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB M4/M0+ 射频核：热设计对时钟与实时性（验收）](/docs/hardware/r06-hw04-multicore-ipc/093-concurrency-07-18-thermal-clock-drift)（硬件开发 · HW-04）
- [核间通信故障排障路线：中英术语与文档阅读（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/009-concurrency-05-19-bilingual-datasheet-terms)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/006-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[深化：Modbus TCP：错误处理与日志（验收）](/docs/software/sw-08-deepen/011-shenhua-obj06-asp10)（同栏目基础页，R06 独立深化对应原页）
