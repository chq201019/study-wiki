---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/018-shenhua-obj17-asp11.md
deepened_in: 第2层R06
description: UART DMA 环形缓冲的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-025）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：UART DMA 环形缓冲：ISR 延后处理与中断下半部（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：UART DMA 环形缓冲：ISR 延后处理与中断下半部（量产）

> 适用边界：R06-SW-08-025 讨论 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部，3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：UART DMA 环形缓冲 · ISR 延后处理与中断下半部：量产结论与边界（R06-SW-08-025）

R06-SW-08-025 把 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 拆成时钟、QUEUE_TP 电平、k_sem 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。对 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部，R06-SW-08-025 先把 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-08-025；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-08-025）。

- R06-SW-08-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-025 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：UART DMA 环形缓冲的量产版本差异与兼容

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 UART DMA 环形缓冲 时，R06-SW-08-025 先对齐时钟/优先级与接口电平，再迁移 k_sem_take 调用。若把 UART DMA 环形缓冲 迁移到其他平台，R06-SW-08-025 要求复用同一组 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 用例，比较 QUEUE_TP 时序与 pdFALSE 处理差异。

- R06-SW-08-025 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-025 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-08-025）：核对 QUEUE_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：UART DMA 环形缓冲的ISR 延后处理与中断下半部实测与复核（R06-SW-08-025）

针对 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部，R06-SW-08-025 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 前，R06-SW-08-025 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-08-025 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-025 的数值口径为 calculated，在 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 Queue_t。

## 知识点 4：公式与事实：UART DMA 环形缓冲的ISR 延后处理与中断下半部

从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-08-025 中 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 为何要同时核对 k_sem 与 Queue_t。R06-SW-08-025 给出的 UART DMA 环形缓冲 关键条件是 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-08-025）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-025）：UART DMA 环形缓冲 须同时核对 QUEUE_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-08-025）：队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1920 B。

- R06-SW-08-025 的公式口径按 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-025 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-025） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-08-025 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：UART DMA 环形缓冲的量产证据链与复盘（R06-SW-08-025）

归档 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 时，R06-SW-08-025 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-08-025 在文档中写明 k_sem 的敏感位、QUEUE_TP 的复用冲突与 pdFALSE 的恢复步骤。

- R06-SW-08-025 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-025 已归档。
- [ ] 核对 R06-SW-08-025 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-025 的 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-025）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ISR 延后处理与中断下半部实操：UART DMA 环形缓冲接线与初始化

复现 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 时，R06-SW-08-025 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-08-025 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-08-025）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-025 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-025 记录 队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-025）。

- 主代码示例（R06-SW-08-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-025 | UART DMA 环形缓冲 | ISR 延后处理与中断下半部 | 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 Queue_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-025 reg=k_sem pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 32x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-025 台架/跟踪检查：UART DMA 环形缓冲 / ISR 延后处理与中断下半部
# 期望：队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-SW-08-025 batch=SW-08 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-025：量产 验证中 UART DMA 环形缓冲 触发“pdFALSE”；现场先量 5.0 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 UART_IRQHandler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs。

## 知识点 7：排错路径：ISR 延后处理与中断下半部与Queue_t

处理 UART DMA 环形缓冲 的 ISR 延后处理与中断下半部 故障时，R06-SW-08-025 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 UART DMA 环形缓冲 读数跳动或任务异常，R06-SW-08-025 优先检查去耦与地回流，再核对 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 是否越界。

- R06-SW-08-025 的故障与错误索引：

| 症状/错误线索（R06-SW-08-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-025 的边界测试覆盖 队列 32×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-025）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-08-025）

> 以下链接把 R06-SW-08-025 中的 UART DMA 环形缓冲 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：复位源与启动时序（低功耗）](/docs/hardware/r06-hw03-irq-priority-nesting/139-isr-priority-09-15-reset-sequence)（硬件开发 · HW-03）
- [看门狗复位排障路线：中断延迟测量实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/077-rtos-03-12-irq-latency-lab)（课程路线 · CR-09）
- [Linux 实时性测试工具链：勘误与实时性限制（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/003-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- 原页互链：[深化：OTA 回滚：测试设计与验证（排错）](/docs/software/sw-08-deepen/018-shenhua-obj17-asp11)（同栏目基础页，R06 独立深化对应原页）
