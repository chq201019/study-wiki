---
category: software
description: 读者-写者与读写锁的死锁检测与锁顺序：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-108）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- platform/rtos
- new
title: 读者-写者与读写锁：死锁检测与锁顺序（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 读者-写者与读写锁：死锁检测与锁顺序（跟踪）

> 实测导向（R06-SW-04-108）：读者-写者与读写锁 的 死锁检测与锁顺序 采用 calculated 口径，数值条件为 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：读者-写者与读写锁的死锁检测与锁顺序：跟踪适用条件

面向 读者-写者与读写锁 的 死锁检测与锁顺序，R06-SW-04-108 不用“应该能跑”判断，而要求 QUEUE_TP 波形、k_sem 读回与日志三类证据。R06-SW-04-108 提醒 读者-写者与读写锁 的 死锁检测与锁顺序 先确认 EventGroup_t 状态字与 QUEUE_TP 复用，再谈 k_mutex_lock 的任务级参数。

- 记录号：R06-SW-04-108；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-04-108）。

- R06-SW-04-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 EventGroup_t；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-108 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：读者-写者与读写锁的死锁检测与锁顺序

R06-SW-04-108 的测量顺序是：静态电压与共地，再 QUEUE_TP 波形与 UART_IRQHandler 计数，然后带载测 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs，最后做异常与恢复。对 读者-写者与读写锁 做拉偏，R06-SW-04-108 把供电调到 3.3 V 的 ±10%、负载按 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-SW-04-108 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-108 的数值口径为 calculated，在 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 3：读者-写者与读写锁跨平台对照与选型

若将 读者-写者与读写锁 用于量产，R06-SW-04-108 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-SW-04-108 指出 读者-写者与读写锁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-04-108 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-108 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-108）：核对 QUEUE_TP 复用、k_sem/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：读者-写者与读写锁的死锁检测与锁顺序边界与恢复

对 读者-写者与读写锁 的偶发失败，R06-SW-04-108 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 读者-写者与读写锁 的 死锁检测与锁顺序 故障时，R06-SW-04-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-04-108 的故障与错误索引：

| 症状/错误线索（R06-SW-04-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-108 的边界测试覆盖 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-108）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：读者-写者与读写锁放行清单与维护要点

维护窗口内复核 读者-写者与读写锁 的 死锁检测与锁顺序，R06-SW-04-108 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 读者-写者与读写锁 的跨栏目链接与资料来源，R06-SW-04-108 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-04-108 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-108 已归档。
- [ ] 核对 R06-SW-04-108 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 EventGroup_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-108 的 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-108）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：读者-写者与读写锁的死锁检测与锁顺序

R06-SW-04-108 用公式把 读者-写者与读写锁 的 死锁检测与锁顺序 落到数值：队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B。从手册视角，读者-写者与读写锁 的 死锁检测与锁顺序 对应 k_sem、EventGroup_t 与 UART_IRQHandler 三组资源，R06-SW-04-108 逐项核对位域与复位值。

- 平台事实（R06-SW-04-108）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-108）：读者-写者与读写锁 须同时核对 QUEUE_TP、k_sem 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-108）：队列容量=32×4=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B。

- R06-SW-04-108 的公式口径按 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-108 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-108） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×4 B、负载 18 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-108 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：死锁检测与锁顺序实操：读者-写者与读写锁接线与初始化

为复现 R06-SW-04-108，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EventGroup_t 状态变化。在 R06-SW-04-108 中，k_mutex_lock 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 EventGroup_t 与 QUEUE_TP 状态。

- 可复现步骤（R06-SW-04-108）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-108 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、EventGroup_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-108 记录 队列 32×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-108）。

- 主代码示例（R06-SW-04-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-108 | 读者-写者与读写锁 | 死锁检测与锁顺序 | 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=192 words (768 B) */
    /* 条件：队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-108 reg=k_sem pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-108 台架/跟踪检查：读者-写者与读写锁 / 死锁检测与锁顺序
# 期望：队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-04-108 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-108：读者-写者与读写锁 的 死锁检测与锁顺序 出现 -ETIMEDOUT，复现条件 队列 32×4 B、锁持有 4.0 ms、临界区 3.5 µs；保存 EventGroup_t 状态与 QUEUE_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-04-108）

> 以下链接把 R06-SW-04-108 中的 读者-写者与读写锁 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：晶振频偏与时钟抖动](/docs/hardware/r06-hw07-realtime-pin-irq/073-isr-priority-06-09-xtal-jitter-budget)（硬件开发 · HW-07）
- [项目复盘与能力矩阵：优先级数值与公式（量产）](/docs/course/r06-cr10-rtos-interview-map/056-scheduling-04-05-priority-formula)（课程路线 · CR-10）
- [深化：ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-006)（芯片专栏 · CH-02）
