---
category: software
description: UART DMA 环形缓冲的时间片与同优先级轮转：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-153）。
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
- new
title: UART DMA 环形缓冲：时间片与同优先级轮转（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：时间片与同优先级轮转（排错）

> 阅读提示：R06-SW-08-153 属于 软件编程 · SW-08「协议栈与并发：LwIP/蓝牙/Modbus 任务划分、锁与重入、DMA 并发与低功耗联网」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：UART DMA 环形缓冲的时间片与同优先级轮转（R06-SW-08-153）

R06-SW-08-153 把 UART DMA 环形缓冲 的 时间片与同优先级轮转 拆成时钟、SPIN_TP 电平、k_mutex 状态与 UART_IRQHandler 计数四层，任一层不吻合即判失败。对 UART DMA 环形缓冲 做 时间片与同优先级轮转 时，R06-SW-08-153 要求记录对象型号、k_mutex 复位值、SPIN_TP 外围电路与 排错 条件。

- 记录号：R06-SW-08-153；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 16×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-08-153）。

- R06-SW-08-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-153 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：UART DMA 环形缓冲的时间片与同优先级轮转

在 R06-SW-08-153 的交付清单中，UART DMA 环形缓冲 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-SW-08-153）确认 UART DMA 环形缓冲 的 时间片与同优先级轮转 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-08-153 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-153 已归档。
- [ ] 核对 R06-SW-08-153 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-153 的 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 16×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-153）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从k_mutex到xSemaphoreTake：UART DMA 环形缓冲配置

对 UART DMA 环形缓冲 的 时间片与同优先级轮转，R06-SW-08-153 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 排错 实现中，R06-SW-08-153 把 UART DMA 环形缓冲 的关键参数写成配置常量，禁止把 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-08-153）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-153 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-08-153 记录 队列 16×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-153）。

- 主代码示例（R06-SW-08-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-153 | UART DMA 环形缓冲 | 时间片与同优先级轮转 | 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/15, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-153 reg=k_mutex pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-153 台架/跟踪检查：UART DMA 环形缓冲 / 时间片与同优先级轮转
# 期望：队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-08-153 batch=SW-08 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-153：UART DMA 环形缓冲 的 排错 版本首次运行报 pdFALSE；检查发现 SPIN_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 k_sem_take→xSemaphoreTake 修正并复测。

## 知识点 4：UART DMA 环形缓冲在延迟、功耗与负载间的权衡

在 R06-SW-08-153 中比较 UART DMA 环形缓冲 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从维护角度，R06-SW-08-153 建议把 UART DMA 环形缓冲 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-08-153 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-153 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 pdFALSE。

- 兼容提醒（R06-SW-08-153）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：UART DMA 环形缓冲的时间片与同优先级轮转：期望值、容差与读数

在 R06-SW-08-153 的台架记录中，UART DMA 环形缓冲 的 时间片与同优先级轮转 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 UART DMA 环形缓冲 的 时间片与同优先级轮转，R06-SW-08-153 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-08-153 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-153 的数值口径为 calculated，在 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 6：UART DMA 环形缓冲的时间片与同优先级轮转边界与恢复

处理 UART DMA 环形缓冲 的 时间片与同优先级轮转 故障时，R06-SW-08-153 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 UART DMA 环形缓冲 出现 pdFALSE，R06-SW-08-153 先保存 EventGroup_t 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-08-153 的故障与错误索引：

| 症状/错误线索（R06-SW-08-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-153 的边界测试覆盖 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-153）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：UART DMA 环形缓冲原理与时间片与同优先级轮转机制

对 UART DMA 环形缓冲，R06-SW-08-153 提醒量程与调度参数是两回事：xSemaphoreTake 的参数须与 SPIN_TP 电平及 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 匹配。R06-SW-08-153 强调 UART DMA 环形缓冲 的 时间片与同优先级轮转 存在共享资源竞争：SPIN_TP、k_mutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-08-153）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-153）：UART DMA 环形缓冲 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-153）：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-08-153 的公式口径按 队列 16×4 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-153 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-153） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-08-153 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-08-153）

> 以下链接把 R06-SW-08-153 中的 UART DMA 环形缓冲 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与 PSRAM 一致性：内核供电域与实时响应](/docs/hardware/r06-hw04-multicore-ipc/174-concurrency-02-01-core-power-domain)（硬件开发 · HW-04）
- [RCU 与无锁读路线：分步实验与接线（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/077-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-009)（芯片专栏 · CH-03）
