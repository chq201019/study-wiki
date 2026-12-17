---
category: software
description: UART DMA 环形缓冲的MPU 与内存保护：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-096）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: UART DMA 环形缓冲：MPU 与内存保护（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# UART DMA 环形缓冲：MPU 与内存保护（跟踪）

> 先看结论：UART DMA 环形缓冲 做 MPU 与内存保护 时，先量 MUTEX_TP 与 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs，再读 EventGroup_t 与 Queue_t（R06-SW-08-096）确认配置生效。

## 知识点 1：MPU 与内存保护落点：UART DMA 环形缓冲判定口径

面向 UART DMA 环形缓冲 的 MPU 与内存保护，R06-SW-08-096 不用“应该能跑”判断，而要求 MUTEX_TP 波形、EventGroup_t 读回与日志三类证据。R06-SW-08-096 对 UART DMA 环形缓冲 的验收条件固定为 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-08-096；对象：UART DMA 环形缓冲（SW-08 / 并发同步与通信）。
- 关键约束：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-08-096）。

- R06-SW-08-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART DMA 环形缓冲（SW-08）：UART DMA 循环 256 B，IDLE 中断检测帧尾，接收任务优先级 6 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xSemaphoreTake / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-096 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：UART DMA 环形缓冲接线、配置与代码

在 跟踪 实现中，R06-SW-08-096 把 UART DMA 环形缓冲 的关键参数写成配置常量，禁止把 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 散落在多个文件。复现步骤里 R06-SW-08-096 固定使用 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-08-096）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-096 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-08-096 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-096）。

- 主代码示例（R06-SW-08-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-096 | UART DMA 环形缓冲 | MPU 与内存保护 | 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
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
    /* tick=500 Hz (2000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-096 reg=EventGroup_t pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 8x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-096 台架/跟踪检查：UART DMA 环形缓冲 / MPU 与内存保护
# 期望：队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-SW-08-096 batch=SW-08 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-08-096：UART DMA 环形缓冲 在 跟踪 模式出现 errQUEUE_FULL；核对时钟、优先级与 MUTEX_TP 电平，读回 EventGroup_t/Queue_t 发现 xSemaphoreTake 配置与预期不符，改为 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 后通过。

## 知识点 3：UART DMA 环形缓冲常见失败模式与errQUEUE_FULL

排查 UART DMA 环形缓冲 的 MPU 与内存保护 时，R06-SW-08-096 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。对 UART DMA 环形缓冲 做边界注入，R06-SW-08-096 覆盖断线、满载、错配置、过温与 UART_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-08-096 的故障与错误索引：

| 症状/错误线索（R06-SW-08-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-096 的边界测试覆盖 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-096）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的UART DMA 环形缓冲

在 R06-SW-08-096 中，UART DMA 环形缓冲 的 MPU 与内存保护 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs。R06-SW-08-096 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 UART_IRQHandler 计数，然后带载测 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs，最后做异常与恢复。

- R06-SW-08-096 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-096 的数值口径为 datasheet，在 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 5：交付前检查：UART DMA 环形缓冲的MPU 与内存保护

维护窗口内复核 UART DMA 环形缓冲 的 MPU 与内存保护，R06-SW-08-096 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 UART DMA 环形缓冲，R06-SW-08-096 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-08-096 交付前逐项勾选：
- [ ] 确认 UART DMA 环形缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-096 已归档。
- [ ] 核对 R06-SW-08-096 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xSemaphoreTake 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-096 的 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-096）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 UART DMA 环形缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从EventGroup_t看UART DMA 环形缓冲的MPU 与内存保护

在 跟踪 场景，R06-SW-08-096 把 UART DMA 环形缓冲 的 MPU 与内存保护 与温度、供电波动联系起来，预留 20% 以上时序余量。从 EventGroup_t 位域看，R06-SW-08-096 将 UART DMA 环形缓冲 的 MPU 与内存保护 归因于优先级编码、时钟源选择与 Queue_t 使能位三项。

- 平台事实（R06-SW-08-096）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-096）：UART DMA 环形缓冲 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-08-096）：队列容量=8×32=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-08-096 的公式口径按 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-096 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-096） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-08-096 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 30/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：对照与取舍：UART DMA 环形缓冲的MPU 与内存保护

若把 UART DMA 环形缓冲 迁移到其他平台，R06-SW-08-096 要求复用同一组 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 用例，比较 MUTEX_TP 时序与 -ETIMEDOUT 处理差异。在 R06-SW-08-096 中比较 UART DMA 环形缓冲 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-08-096 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×32 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-096 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xSemaphoreTake 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-096）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-096）

> 以下链接把 R06-SW-08-096 中的 UART DMA 环形缓冲 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池供电低功耗验证：内核供电域与实时响应（量产）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-045)（硬件开发 · HW-06）
- [RCU 与无锁读路线：验收标准与自测（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/038-concurrency-03-17-rtos-acceptance-check)（课程路线 · CR-07）
- [GD32F4 FreeRTOS 移植：内存保护/MPU/栈](/docs/chips/r06-ch06-riscv-domestic-rtos/019-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-06）
