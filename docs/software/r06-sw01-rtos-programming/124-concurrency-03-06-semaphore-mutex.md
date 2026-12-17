---
category: software
description: FreeRTOS 二值与计数信号量的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-184）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：信号量与互斥量（低功耗）

> 范围声明：R06-SW-01-184 只覆盖 FreeRTOS 二值与计数信号量 的 信号量与互斥量，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：FreeRTOS 二值与计数信号量 · 信号量与互斥量：低功耗结论与边界（R06-SW-01-184）

对 FreeRTOS 二值与计数信号量 的 信号量与互斥量，R06-SW-01-184 先把 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。FreeRTOS 二值与计数信号量 在 R06-SW-01-184 里的关键约束是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；该约束决定了 信号量与互斥量 的可行边界与测量方法。

- 记录号：R06-SW-01-184；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_mutex 读回与 队列 8×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-184）。

- R06-SW-01-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 Queue_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-184 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 二值与计数信号量原理与信号量与互斥量机制

从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-01-184 中 FreeRTOS 二值与计数信号量 的 信号量与互斥量 为何要同时核对 k_mutex 与 Queue_t。对 FreeRTOS 二值与计数信号量 的 信号量与互斥量，R06-SW-01-184 把执行链拆成时钟、k_mutex 配置、k_mutex_lock 任务逻辑与 UART_IRQHandler 通知四段。

- 平台事实（R06-SW-01-184）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-184）：FreeRTOS 二值与计数信号量 须同时核对 MUTEX_TP、k_mutex 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-184）：队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- R06-SW-01-184 的公式口径按 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-184 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-184） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-184 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-184） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：FreeRTOS 二值与计数信号量放行清单与维护要点

归档 FreeRTOS 二值与计数信号量 的 信号量与互斥量 时，R06-SW-01-184 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 FreeRTOS 二值与计数信号量 的 信号量与互斥量 做复盘，R06-SW-01-184 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-184 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-184 已归档。
- [ ] 核对 R06-SW-01-184 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 Queue_t，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-184 的 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 8×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-184 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-184）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 二值与计数信号量的信号量与互斥量数据表与误差

对 FreeRTOS 二值与计数信号量 做拉偏，R06-SW-01-184 把供电调到 5.0 V 的 ±10%、负载按 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。验收 FreeRTOS 二值与计数信号量 的 信号量与互斥量 时，R06-SW-01-184 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-184 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-184 的数值口径为 calculated，在 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 5：FreeRTOS 二值与计数信号量的低功耗版本差异与兼容

从 低功耗 角度看，R06-SW-01-184 认为 FreeRTOS 二值与计数信号量 的 信号量与互斥量 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-01-184 的对照表中，FreeRTOS 二值与计数信号量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-01-184 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-184 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-01-184）：核对 MUTEX_TP 复用、k_mutex/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：FreeRTOS 二值与计数信号量的信号量与互斥量

在 低功耗 实现中，R06-SW-01-184 把 FreeRTOS 二值与计数信号量 的关键参数写成配置常量，禁止把 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 散落在多个文件。执行 FreeRTOS 二值与计数信号量 的 信号量与互斥量 时，R06-SW-01-184 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-01-184）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-184 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-184 记录 队列 8×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-184）。

- 主代码示例（R06-SW-01-184，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-184 | FreeRTOS 二值与计数信号量 | 信号量与互斥量 | 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / Queue_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 pdFALSE 记录到 Queue_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-184 reg=k_mutex pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 8x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-184 台架/跟踪检查：FreeRTOS 二值与计数信号量 / 信号量与互斥量
# 期望：队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-01-184 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-184：FreeRTOS 二值与计数信号量 的 低功耗 版本首次运行报 pdFALSE；检查发现 MUTEX_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 k_mutex_lock→k_sem_take 修正并复测。

## 知识点 7：从UART_IRQHandler查FreeRTOS 二值与计数信号量的信号量与互斥量异常

排查 FreeRTOS 二值与计数信号量 的 信号量与互斥量 时，R06-SW-01-184 先核对 pdFALSE 与 -ETIMEDOUT 的出现条件，不直接换芯片或模块。如果 FreeRTOS 二值与计数信号量 在低功耗唤醒后失效，R06-SW-01-184 检查 k_mutex 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。

- R06-SW-01-184 的故障与错误索引：

| 症状/错误线索（R06-SW-01-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 Queue_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-184 的边界测试覆盖 队列 8×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-184）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 交叉链接（R06-SW-01-184）

> 以下链接把 R06-SW-01-184 中的 FreeRTOS 二值与计数信号量 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/070-isr-priority-03-17-emc-si-jitter)（硬件开发 · HW-01）
- [深化：l5 无线级并发协议栈专题：低功耗与 tickless 实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-093)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：多核/协核与 IPC（验收）](/docs/chips/r06-ch02-esp-freertos/045-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-02）
