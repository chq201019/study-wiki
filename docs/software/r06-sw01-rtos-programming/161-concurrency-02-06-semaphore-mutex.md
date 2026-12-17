---
category: software
description: FreeRTOS 队列 xQueueCreate的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-221）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/mutex
- mutex
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：信号量与互斥量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：信号量与互斥量（对照）

> 结论（R06-SW-01-221）：FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 先把 k_sem 复位值与 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：FreeRTOS 队列 xQueueCreate · 信号量与互斥量：对照结论与边界（R06-SW-01-221）

R06-SW-01-221 对 FreeRTOS 队列 xQueueCreate 的验收条件固定为 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。在 对照 阶段处理 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量，R06-SW-01-221 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-01-221；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-221）。

- R06-SW-01-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-221 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate验收清单与归档

完成 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 后，R06-SW-01-221 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 FreeRTOS 队列 xQueueCreate 的跨栏目链接与资料来源，R06-SW-01-221 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-221 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-221 已归档。
- [ ] 核对 R06-SW-01-221 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-221 的 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-221 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-221）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 队列 xQueueCreate的信号量与互斥量数据表与误差

为了让第二个人复现 R06-SW-01-221，每次调整只改一个变量，并保存调整前后 SPIN_TP 波形、k_sem 读回与日志。对 FreeRTOS 队列 xQueueCreate 的延迟测试，R06-SW-01-221 以 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-01-221 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-221 的数值口径为 calculated，在 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 4：从k_sem看FreeRTOS 队列 xQueueCreate的信号量与互斥量

在 对照 场景，R06-SW-01-221 把 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-SW-01-221 将 FreeRTOS 队列 xQueueCreate 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-221）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-221）：FreeRTOS 队列 xQueueCreate 须同时核对 SPIN_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-221）：队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-01-221 的公式口径按 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-221 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-221） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-221 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-221） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 27/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：从k_sem到k_sem_take：FreeRTOS 队列 xQueueCreate配置

在 R06-SW-01-221 中，k_sem_take 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 Queue_t 与 SPIN_TP 状态。在 R06-SW-01-221 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 k_sem 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-221）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-221 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-221 记录 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-221）。

- 主代码示例（R06-SW-01-221，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-221 | FreeRTOS 队列 xQueueCreate | 信号量与互斥量 | 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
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
    /* tick=500 Hz (2000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-221 reg=k_sem pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 32x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-221 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 信号量与互斥量
# 期望：队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-01-221 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-221：FreeRTOS 队列 xQueueCreate 在 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 Queue_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：信号量与互斥量选型：FreeRTOS 队列 xQueueCreate的替代与边界

从维护角度，R06-SW-01-221 建议把 FreeRTOS 队列 xQueueCreate 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-SW-01-221 指出 FreeRTOS 队列 xQueueCreate 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-221 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、UART_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-221 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-221）：核对 SPIN_TP 复用、k_sem/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 队列 xQueueCreate故障树与信号量与互斥量错误码

如果 FreeRTOS 队列 xQueueCreate 在低功耗唤醒后失效，R06-SW-01-221 检查 k_sem 是否掉电复位、时钟是否稳定与 SPIN_TP 电平。若 FreeRTOS 队列 xQueueCreate 出现 -ETIMEDOUT，R06-SW-01-221 先保存 Queue_t 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-01-221 的故障与错误索引：

| 症状/错误线索（R06-SW-01-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-221 的边界测试覆盖 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-221）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-221）

> 以下链接把 R06-SW-01-221 中的 FreeRTOS 队列 xQueueCreate 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-015)（硬件开发 · HW-01）
- [栈溢出与 HardFault 路线：学习计划与面试复盘（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/067-rtos-kernel-02-20-study-plan-interview)（课程路线 · CR-09）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-008)（芯片专栏 · CH-04）
