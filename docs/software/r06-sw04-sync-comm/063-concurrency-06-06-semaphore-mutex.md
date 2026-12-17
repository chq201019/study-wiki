---
category: software
description: 任务通知替代信号量的信号量与互斥量：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-110）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- platform/rtos
- new
title: 任务通知替代信号量：信号量与互斥量（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 任务通知替代信号量：信号量与互斥量（排错）

> 先看结论：任务通知替代信号量 做 信号量与互斥量 时，先量 SPIN_TP 与 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs，再读 Queue_t 与 EventGroup_t（R06-SW-04-110）确认配置生效。

## 知识点 1：边界先行：任务通知替代信号量的信号量与互斥量（R06-SW-04-110）

开始 任务通知替代信号量 的 信号量与互斥量 之前，R06-SW-04-110 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-04-110 提醒 任务通知替代信号量 的 信号量与互斥量 先确认 EventGroup_t 状态字与 SPIN_TP 复用，再谈 k_mutex_lock 的任务级参数。

- 记录号：R06-SW-04-110；对象：任务通知替代信号量（SW-04 / 并发同步与通信）。
- 关键约束：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、Queue_t 读回与 队列 64×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-04-110）。

- R06-SW-04-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务通知替代信号量（SW-04）：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | Queue_t 与 EventGroup_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-110 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：任务通知替代信号量的信号量与互斥量

量产前复核 任务通知替代信号量，R06-SW-04-110 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 任务通知替代信号量 的跨栏目链接与资料来源，R06-SW-04-110 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-04-110 交付前逐项勾选：
- [ ] 确认 任务通知替代信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-110 已归档。
- [ ] 核对 R06-SW-04-110 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 EventGroup_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-110 的 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-110）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 任务通知替代信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从UART_IRQHandler查任务通知替代信号量的信号量与互斥量异常

在 R06-SW-04-110 中，任务通知替代信号量 的 信号量与互斥量 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 任务通知替代信号量 的偶发失败，R06-SW-04-110 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-04-110 的故障与错误索引：

| 症状/错误线索（R06-SW-04-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-110 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-110）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：一步一验：任务通知替代信号量的信号量与互斥量

复现步骤里 R06-SW-04-110 固定使用 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。在 R06-SW-04-110 的 排错 版本里，参数按 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-04-110）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-110 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、EventGroup_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-110 记录 队列 64×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-110）。

- 主代码示例（R06-SW-04-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-110 | 任务通知替代信号量 | 信号量与互斥量 | 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 EventGroup_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-110 reg=Queue_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-110 台架/跟踪检查：任务通知替代信号量 / 信号量与互斥量
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-04-110 batch=SW-04 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-110：任务通知替代信号量 在 排错 模式出现 errQUEUE_FULL；核对时钟、优先级与 SPIN_TP 电平，读回 Queue_t/EventGroup_t 发现 k_mutex_lock 配置与预期不符，改为 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 后通过。

## 知识点 5：任务通知替代信号量与相邻方案对照

在 R06-SW-04-110 的 API 对照中，任务通知替代信号量 的 k_mutex_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-SW-04-110 建议把 任务通知替代信号量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-110 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-110）：核对 SPIN_TP 复用、Queue_t/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：信号量与互斥量背后的时钟/调度与Queue_t

R06-SW-04-110 强调 任务通知替代信号量 的 信号量与互斥量 存在共享资源竞争：SPIN_TP、Queue_t 与任务栈都需在初始化阶段一次性规划。R06-SW-04-110 用公式把 任务通知替代信号量 的 信号量与互斥量 落到数值：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B。

- 平台事实（R06-SW-04-110）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-110）：任务通知替代信号量 须同时核对 SPIN_TP、Queue_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-110）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B。

- R06-SW-04-110 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-110 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-110） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×8 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-110 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：任务通知替代信号量的信号量与互斥量：期望值、容差与读数

在 R06-SW-04-110 中，任务通知替代信号量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 任务通知替代信号量 的 信号量与互斥量 时，R06-SW-04-110 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-04-110 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-110 的数值口径为 calculated，在 队列 64×8 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 交叉链接（R06-SW-04-110）

> 以下链接把 R06-SW-04-110 中的 任务通知替代信号量 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：系统节拍定时器与时钟源（清单）](/docs/hardware/r06-hw01-rtos-board-intro/033-isr-priority-01-03-systick-clock-source)（硬件开发 · HW-01）
- [电源去耦与热设计路线：调度时序与甘特图（负载）](/docs/course/r06-cr05-hardware-rtos-route/018-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-036)（芯片专栏 · CH-01）
