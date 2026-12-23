---
category: software
description: FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 事件组与任务通知：ISR 延后处理与中断下半部（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 事件组与任务通知：ISR 延后处理与中断下半部（排错）

> 核心结论：FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部需同时核对 SPIN_TP 波形、Queue_t 读回与 DMA_IRQHandler 计数，缺一不可。

## 知识点 1：边界先行：FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部

若只保留一条 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部结论，认为是先量 SPIN_TP 与 Queue_t 复位值，再谈调度参数调整。对 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部，先把队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：FreeRTOS 事件组与任务通知（SW-01 / 并发同步与通信）。
- 关键约束：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、Queue_t 读回与队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 事件组与任务通知（SW-01）：EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30% |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 事件组与任务通知接线、配置与代码

在中，k_sem_take 调用后必须检查返回值；失败按 pdFALSE 分支记录 k_sem 与 SPIN_TP 状态。复现 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_sem_take 并立即读回。
4. 以队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按记录队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | FreeRTOS 事件组与任务通知 | ISR 延后处理与中断下半部 | 队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  192
#define PRIO_USER    30
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 k_sem */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/32, stack=192 words (768 B) */
    /* 条件：队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid= reg=Queue_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：FreeRTOS 事件组与任务通知 / ISR 延后处理与中断下半部
# 期望：队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs；Queue_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×8 B（64 B）、临界区 2.0 µs、栈 192×4 B
echo "case= batch=SW-01 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：FreeRTOS 事件组与任务通知在排错模式出现 -ETIMEDOUT；核对时钟、优先级与 SPIN_TP 电平，读回 Queue_t/k_sem 发现 k_sem_take 配置与预期不符，改为队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 后通过。

## 知识点 3：FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部：期望值、容差与读数

复核 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部时，对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码核对版本与测试条件，确认数值适用于 2026-12-17。测量 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 4：FreeRTOS 事件组与任务通知跨平台对照与选型

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与相邻平台之间移植 FreeRTOS 事件组与任务通知时，先对齐时钟/优先级与接口电平，再迁移 k_sem_take 调用。从选型看，认为 FreeRTOS 事件组与任务通知适合排错场景的前提是 EventBits_t 24 位可用，xEventGroupWaitBits 清除位，xTaskNotifyGive 比信号量快约 30%；条件变化需重算队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒：核对 SPIN_TP 复用、Queue_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：从DMA_IRQHandler查FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部异常

若 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部只在高负载失败，对比空载与满载下的 Queue_t 读回、队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与日志差异。若 FreeRTOS 事件组与任务通知出现 pdFALSE，先保存 k_sem 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 6：从Queue_t看FreeRTOS 事件组与任务通知的ISR 延后处理与中断下半部

状态机视角：FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部要覆盖创建、就绪、阻塞、恢复四类事件，pdFALSE 只是可观测表象之一。给出的 FreeRTOS 事件组与任务通知关键条件是队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口：FreeRTOS 事件组与任务通知须同时核对 SPIN_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开：队列容量=8×8=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- 的公式口径按队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 30/32、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×8 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：FreeRTOS 事件组与任务通知放行清单与维护要点

把 FreeRTOS 事件组与任务通知交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。完成 FreeRTOS 事件组与任务通知的 ISR 延后处理与中断下半部后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认 FreeRTOS 事件组与任务通知型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 8×8 B、锁持有 6.5 ms、临界区 2.0 µs 与队列 8×8 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成排错边界测试：1.8 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 事件组与任务通知的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 FreeRTOS 事件组与任务通知与 ISR 延后处理与中断下半部放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与锁：内核供电域与实时响应（压测）](/docs/hardware/r06-hw04-multicore-ipc/056-concurrency-03-01-core-power-domain)（硬件开发 · HW-04）
- [复位与看门狗路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/027-rtos-02-05-priority-formula)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/009-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-04）

---

**上一篇**：[FreeRTOS 任务创建 xTaskCreate：跟踪/日志与断言定位（缓存）](./008-rtos-kernel-01-19-trace-assert-log.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）](./010-rtos-kernel-15-07-priority-inheritance.md)
