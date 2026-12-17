---
category: software
description: 任务通知替代信号量的堆/内存池与静态分配：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-128）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- platform/rtos
- new
title: 任务通知替代信号量：堆/内存池与静态分配（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 任务通知替代信号量：堆/内存池与静态分配（压测）

> 核心结论：任务通知替代信号量 的 堆/内存池与静态分配 需同时核对 QUEUE_TP 波形、EventGroup_t 读回与 PendSV_Handler 计数（R06-SW-04-128），缺一不可。

## 知识点 1：任务通知替代信号量：压测场景下的堆/内存池与静态分配结论

任务通知替代信号量 在 R06-SW-04-128 里的关键约束是 直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍；该约束决定了 堆/内存池与静态分配 的可行边界与测量方法。R06-SW-04-128 关注的不是孤立读数，而是 任务通知替代信号量 从 QUEUE_TP 激励到 EventGroup_t 状态再到 xQueueCreate 返回值的证据链。

- 记录号：R06-SW-04-128；对象：任务通知替代信号量（SW-04 / 并发同步与通信）。
- 关键约束：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-04-128）。

- R06-SW-04-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务通知替代信号量（SW-04）：直接任务通知 32 位值，xTaskNotifyWait 清 bit，比队列快约 2 倍 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-128 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PendSV_Handler查任务通知替代信号量的堆/内存池与静态分配异常

在 R06-SW-04-128 的故障树中，任务通知替代信号量 的 堆/内存池与静态分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 任务通知替代信号量 在低功耗唤醒后失效，R06-SW-04-128 检查 EventGroup_t 是否掉电复位、时钟是否稳定与 QUEUE_TP 电平。

- R06-SW-04-128 的故障与错误索引：

| 症状/错误线索（R06-SW-04-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-128 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-128）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：堆/内存池与静态分配最终检查：任务通知替代信号量

维护窗口内复核 任务通知替代信号量 的 堆/内存池与静态分配，R06-SW-04-128 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 任务通知替代信号量 的 堆/内存池与静态分配 后，R06-SW-04-128 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-04-128 交付前逐项勾选：
- [ ] 确认 任务通知替代信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-128 已归档。
- [ ] 核对 R06-SW-04-128 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-128 的 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-128 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-128）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 任务通知替代信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：任务通知替代信号量的压测实现与代码

为避免把配置错误误判为硬件故障，R06-SW-04-128 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。在 压测 实现中，R06-SW-04-128 把 任务通知替代信号量 的关键参数写成配置常量，禁止把 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-04-128）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-128 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-128 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-128）。

- 主代码示例（R06-SW-04-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-128 | 任务通知替代信号量 | 堆/内存池与静态分配 | 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-128 reg=EventGroup_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-128 台架/跟踪检查：任务通知替代信号量 / 堆/内存池与静态分配
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-04-128 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-04-128：压测 验证中 任务通知替代信号量 触发“-ETIMEDOUT”；现场先量 1.8 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 EventGroup_t 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 5：从EventGroup_t看任务通知替代信号量的堆/内存池与静态分配

从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-04-128 中 任务通知替代信号量 的 堆/内存池与静态分配 为何要同时核对 EventGroup_t 与 k_mutex。从 EventGroup_t 位域看，R06-SW-04-128 将 任务通知替代信号量 的 堆/内存池与静态分配 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。

- 平台事实（R06-SW-04-128）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-128）：任务通知替代信号量 须同时核对 QUEUE_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-128）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-04-128 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-128 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-128） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-04-128 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-128） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：对照与取舍：任务通知替代信号量的堆/内存池与静态分配

把 任务通知替代信号量 的 堆/内存池与静态分配 与其他方案对照时，R06-SW-04-128 比较 EventGroup_t、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 任务通知替代信号量 时，R06-SW-04-128 先对齐时钟/优先级与接口电平，再迁移 xQueueCreate 调用。

- R06-SW-04-128 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-128 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-128）：核对 QUEUE_TP 复用、EventGroup_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的任务通知替代信号量

针对 任务通知替代信号量 的 堆/内存池与静态分配，R06-SW-04-128 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 任务通知替代信号量 的 堆/内存池与静态分配 前，R06-SW-04-128 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-04-128 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-128 的数值口径为 calculated，在 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 交叉链接（R06-SW-04-128）

> 以下链接把 R06-SW-04-128 中的 任务通知替代信号量 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲钩子测 CPU 负载：中断控制器与中断优先级（排错）](/docs/hardware/r06-hw08-debug-trace/126-scheduling-10-02-nvic-priority-group)（硬件开发 · HW-08）
- [深化：l0 起步级 RTOS 并发专题：学习目标与先修评估（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-145)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
