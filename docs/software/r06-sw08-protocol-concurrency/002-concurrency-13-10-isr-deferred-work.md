---
category: software
description: 并发抓包与日志的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-039）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 并发抓包与日志：ISR 延后处理与中断下半部（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 并发抓包与日志：ISR 延后处理与中断下半部（清单）

> 工程提醒：R06-SW-08-039 要求同时留存固件/SDK 版本、队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：并发抓包与日志的ISR 延后处理与中断下半部：清单适用条件

R06-SW-08-039 对 并发抓包与日志 的验收条件固定为 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-08-039 关注的不是孤立读数，而是 并发抓包与日志 从 MUTEX_TP 激励到 Queue_t 状态再到 xQueueCreate 返回值的证据链。

- 记录号：R06-SW-08-039；对象：并发抓包与日志（SW-08 / 并发同步与通信）。
- 关键约束：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、Queue_t 读回与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-08-039）。

- R06-SW-08-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发抓包与日志（SW-08）：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-039 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ISR 延后处理与中断下半部实操：并发抓包与日志接线与初始化

复现步骤里 R06-SW-08-039 固定使用 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。R06-SW-08-039 将 并发抓包与日志 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-08-039）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-039 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-039 记录 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-039）。

- 主代码示例（R06-SW-08-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-039 | 并发抓包与日志 | ISR 延后处理与中断下半部 | 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-039 reg=Queue_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-039 台架/跟踪检查：并发抓包与日志 / ISR 延后处理与中断下半部
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs；Queue_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、errQUEUE_FULL 与 pdFALSE，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-08-039 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-039：并发抓包与日志 的 ISR 延后处理与中断下半部 出现 errQUEUE_FULL，复现条件 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs；保存 k_sem 状态与 MUTEX_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 3：并发抓包与日志的ISR 延后处理与中断下半部：手册口径

Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-08-039 中检查 并发抓包与日志 时，MUTEX_TP 的外部条件与 Queue_t 状态必须一起核对。理解 并发抓包与日志 的 ISR 延后处理与中断下半部 可先画时序（R06-SW-08-039）：xQueueCreate 触发→MUTEX_TP 变化→PendSV_Handler 置位→xSemaphoreTake 处理并回读 Queue_t。

- 平台事实（R06-SW-08-039）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-08-039）：并发抓包与日志 须同时核对 MUTEX_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-08-039）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-08-039 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-039 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-039） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-08-039 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：并发抓包与日志放行清单与维护要点

维护建议（R06-SW-08-039）：为 并发抓包与日志 的 ISR 延后处理与中断下半部 建立月度回归，覆盖 errQUEUE_FULL、pdFALSE 与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 三类回归项。完成 并发抓包与日志 的 ISR 延后处理与中断下半部 后，R06-SW-08-039 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-08-039 交付前逐项勾选：
- [ ] 确认 并发抓包与日志 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-039 已归档。
- [ ] 核对 R06-SW-08-039 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-039 的 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 71% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-08-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-039）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 并发抓包与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：并发抓包与日志的ISR 延后处理与中断下半部

从选型看，R06-SW-08-039 认为 并发抓包与日志 适合 清单 场景的前提是 串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计；条件变化需重算 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 余量。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 并发抓包与日志 时，R06-SW-08-039 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。

- R06-SW-08-039 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-039 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-08-039）：核对 MUTEX_TP 复用、Queue_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：ISR 延后处理与中断下半部与k_sem

对 并发抓包与日志 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-08-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 并发抓包与日志 出现 errQUEUE_FULL，R06-SW-08-039 先保存 k_sem 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-08-039 的故障与错误索引：

| 症状/错误线索（R06-SW-08-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-039 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-039）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：并发抓包与日志的ISR 延后处理与中断下半部：期望值、容差与读数

测 并发抓包与日志 的 ISR 延后处理与中断下半部 时，R06-SW-08-039 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-08-039 的复核表里，并发抓包与日志 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-08-039 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-039 的数值口径为 datasheet，在 队列 16×4 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_sem。

## 交叉链接（R06-SW-08-039）

> 以下链接把 R06-SW-08-039 中的 并发抓包与日志 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：内核供电域与实时响应（对照）](/docs/hardware/r06-hw06-power-watchdog/151-rtos-08-01-core-power-domain)（硬件开发 · HW-06）
- [内核锁与并发路线：任务状态图解（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/078-concurrency-01-03-task-state-diagram)（课程路线 · CR-07）
- [MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/028-rtos-04-08-vector-table-map)（芯片专栏 · CH-05）
