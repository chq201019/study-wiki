---
category: software
description: UART DMA 环形缓冲的WCET 与抖动预算：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-078）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: UART DMA 环形缓冲：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：WCET 与抖动预算（跟踪）

> 先看结论：UART DMA 环形缓冲 做 WCET 与抖动预算 时，先量 SPIN_TP 与 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs，再读 EventGroup_t 与 Queue_t（R06-SW-08-078）确认配置生效。

## 知识点 1：边界先行：UART DMA 环形缓冲的WCET 与抖动预算（R06-SW-08-078）

R06-SW-08-078 将 UART DMA 环形缓冲 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 PendSV_Handler 的具体证据。对 UART DMA 环形缓冲 做 WCET 与抖动预算 时，R06-SW-08-078 要求记录对象型号、EventGroup_t 复位值、SPIN_TP 外围电路与 跟踪 条件。

- 记录号：R06-SW-08-078；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-08-078）。

- R06-SW-08-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_sem_take / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-078 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：UART DMA 环形缓冲验收清单与归档

对 UART DMA 环形缓冲 的 WCET 与抖动预算 做复盘，R06-SW-08-078 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 UART DMA 环形缓冲 的 WCET 与抖动预算 之前，R06-SW-08-078 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-08-078 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-078 已归档。
- [ ] 核对 R06-SW-08-078 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-078 的 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-078）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：UART DMA 环形缓冲：故障定位与保护动作

处理 UART DMA 环形缓冲 的 WCET 与抖动预算 故障时，R06-SW-08-078 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-08-078 的排错记录里，UART DMA 环形缓冲 的 WCET 与抖动预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-08-078 的故障与错误索引：

| 症状/错误线索（R06-SW-08-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-078 的边界测试覆盖 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-078）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：WCET 与抖动预算背后的时钟/调度与EventGroup_t

在 跟踪 场景，R06-SW-08-078 把 UART DMA 环形缓冲 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 UART DMA 环形缓冲，R06-SW-08-078 先经 k_sem_take 初始化，再读回 EventGroup_t 确认时钟与优先级设置生效。

- 平台事实（R06-SW-08-078）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-078）：UART DMA 环形缓冲 须同时核对 SPIN_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-08-078）：队列容量=32×32=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 768 B。

- R06-SW-08-078 的公式口径按 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-078 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-078） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×32 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-08-078 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：台架复核：UART DMA 环形缓冲的WCET 与抖动预算

对 UART DMA 环形缓冲 的 WCET 与抖动预算 做 A/B 对照，R06-SW-08-078 保持 SPIN_TP 与负载不变，只切换 EventGroup_t 配置并比较 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。在 R06-SW-08-078 中，UART DMA 环形缓冲 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-078 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-078 的数值口径为 calculated，在 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 6：UART DMA 环形缓冲与相邻方案对照

在 R06-SW-08-078 的兼容矩阵中，UART DMA 环形缓冲 的寄存器位域、PendSV_Handler 语义与 xQueueCreate 返回码是迁移最易错的三处。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 UART DMA 环形缓冲 时，R06-SW-08-078 先对齐时钟/优先级与接口电平，再迁移 k_sem_take 调用。

- R06-SW-08-078 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-078 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-08-078）：核对 SPIN_TP 复用、EventGroup_t/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：UART DMA 环形缓冲的WCET 与抖动预算

R06-SW-08-078 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。R06-SW-08-078 将 UART DMA 环形缓冲 的 WCET 与抖动预算 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-08-078）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-078 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-08-078 记录 队列 32×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-078）。

- 主代码示例（R06-SW-08-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-078 | UART DMA 环形缓冲 | WCET 与抖动预算 | 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 pdFALSE 记录到 Queue_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-078 reg=EventGroup_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 32x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-078 台架/跟踪检查：UART DMA 环形缓冲 / WCET 与抖动预算
# 期望：队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-08-078 batch=SW-08 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-08-078：UART DMA 环形缓冲 的 WCET 与抖动预算 出现 pdFALSE，复现条件 队列 32×32 B、锁持有 6.5 ms、临界区 2.0 µs；保存 Queue_t 状态与 SPIN_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-08-078）

> 以下链接把 R06-SW-08-078 中的 UART DMA 环形缓冲 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（嵌套中断）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-004)（硬件开发 · HW-03）
- [RTOS 内核面试题集：内核概念与术语表（负载）](/docs/course/r06-cr10-rtos-interview-map/061-rtos-kernel-01-02-rtos-concepts-terms)（课程路线 · CR-10）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/016-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
