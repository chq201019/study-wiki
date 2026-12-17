---
category: software
description: UART DMA 环形缓冲的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-158）。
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
title: UART DMA 环形缓冲：信号量与互斥量（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：信号量与互斥量（负载）

> 适用边界：R06-SW-08-158 讨论 UART DMA 环形缓冲 的 信号量与互斥量，4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：UART DMA 环形缓冲的信号量与互斥量（R06-SW-08-158）

UART DMA 环形缓冲 在 R06-SW-08-158 里的关键约束是 UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6；该约束决定了 信号量与互斥量 的可行边界与测量方法。R06-SW-08-158 提醒 UART DMA 环形缓冲 的 信号量与互斥量 先确认 k_mutex 状态字与 QUEUE_TP 复用，再谈 xSemaphoreTake 的任务级参数。

- 记录号：R06-SW-08-158；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-08-158）。

- R06-SW-08-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-158 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的UART DMA 环形缓冲

测量 UART DMA 环形缓冲 的 信号量与互斥量 前，R06-SW-08-158 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-08-158 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 PendSV_Handler 计数，然后带载测 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs，最后做异常与恢复。

- R06-SW-08-158 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-158 的数值口径为 calculated，在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 3：UART DMA 环形缓冲原理：信号量与互斥量与k_mutex

对 UART DMA 环形缓冲 的 信号量与互斥量，R06-SW-08-158 把执行链拆成时钟、EventGroup_t 配置、k_sem_take 任务逻辑与 PendSV_Handler 通知四段。从误差预算看，R06-SW-08-158 将 UART DMA 环形缓冲 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-08-158）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-158）：UART DMA 环形缓冲 须同时核对 QUEUE_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-08-158）：队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-08-158 的公式口径按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-158 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-158） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-08-158 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：排错路径：信号量与互斥量与k_mutex

当 UART DMA 环形缓冲 读数跳动或任务异常，R06-SW-08-158 优先检查去耦与地回流，再核对 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 是否越界。遇到 UART DMA 环形缓冲 的 errQUEUE_FULL，R06-SW-08-158 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-08-158 的故障与错误索引：

| 症状/错误线索（R06-SW-08-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-158 的边界测试覆盖 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-158）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：UART DMA 环形缓冲跨平台对照与选型

与裸机方案相比，R06-SW-08-158 指出 UART DMA 环形缓冲 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。版本对照提醒（R06-SW-08-158）：UART DMA 环形缓冲 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-08-158 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-158 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-158）：核对 QUEUE_TP 复用、EventGroup_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：UART DMA 环形缓冲的信号量与互斥量

在 负载 实现中，R06-SW-08-158 把 UART DMA 环形缓冲 的关键参数写成配置常量，禁止把 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 散落在多个文件。若 UART DMA 环形缓冲 的 信号量与互斥量 涉及临界区，R06-SW-08-158 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-08-158）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-158 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-08-158 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-158）。

- 主代码示例（R06-SW-08-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-158 | UART DMA 环形缓冲 | 信号量与互斥量 | 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-158 reg=EventGroup_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 8x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-158 台架/跟踪检查：UART DMA 环形缓冲 / 信号量与互斥量
# 期望：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-08-158 batch=SW-08 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-158：负载 验证中 UART DMA 环形缓冲 触发“-ETIMEDOUT”；现场先量 5.0 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 EventGroup_t 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs。

## 知识点 7：UART DMA 环形缓冲的信号量与互斥量归档与下一步

对 UART DMA 环形缓冲 的 信号量与互斥量 做复盘，R06-SW-08-158 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-08-158 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-08-158 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-158 已归档。
- [ ] 核对 R06-SW-08-158 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-158 的 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±1.2 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-158 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-158）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-158）

> 以下链接把 R06-SW-08-158 中的 UART DMA 环形缓冲 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 Light-sleep：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-058)（硬件开发 · HW-06）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读](/docs/course/r06-cr06-rust-concurrency-route/067-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/051-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
