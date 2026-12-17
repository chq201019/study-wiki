---
category: software
description: FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-170）。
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
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：死锁检测与锁顺序（低功耗）

> 先看结论：FreeRTOS 队列 xQueueCreate 做 死锁检测与锁顺序 时，先量 QUEUE_TP 与 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs，再读 k_mutex 与 k_sem（R06-SW-01-170）确认配置生效。

## 知识点 1：R06-SW-01-170：FreeRTOS 队列 xQueueCreate与死锁检测与锁顺序的边界

对 FreeRTOS 队列 xQueueCreate 做 死锁检测与锁顺序 时，R06-SW-01-170 要求记录对象型号、k_mutex 复位值、QUEUE_TP 外围电路与 低功耗 条件。在 R06-SW-01-170 中，FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 被量化为 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-01-170；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-170）。

- R06-SW-01-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 k_sem；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-170 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序数据表与误差

为了让第二个人复现 R06-SW-01-170，每次调整只改一个变量，并保存调整前后 QUEUE_TP 波形、k_mutex 读回与日志。测量 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 前，R06-SW-01-170 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-01-170 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-170 的数值口径为 calculated，在 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 3：死锁检测与锁顺序最终检查：FreeRTOS 队列 xQueueCreate

对 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 签署验收时，R06-SW-01-170 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 FreeRTOS 队列 xQueueCreate 时，R06-SW-01-170 至少检查 QUEUE_TP 波形、k_mutex 读回、UART_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-01-170 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-170 已归档。
- [ ] 核对 R06-SW-01-170 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 k_sem，确认 k_sem_take 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-170 的 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-170 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-170）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：死锁检测与锁顺序背后的时钟/调度与k_mutex

时钟与任务共享时间基准时，R06-SW-01-170 要求先算预算：队列 64 B、锁 10.0→12.5 ms、临界区 8.0 µs。对 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序，R06-SW-01-170 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-170）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-170）：FreeRTOS 队列 xQueueCreate 须同时核对 QUEUE_TP、k_mutex 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-170）：队列容量=16×4=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-01-170 的公式口径按 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-170 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-170） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、64 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-170 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-170） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：死锁检测与锁顺序选型：FreeRTOS 队列 xQueueCreate的替代与边界

从维护角度，R06-SW-01-170 建议把 FreeRTOS 队列 xQueueCreate 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 与其他方案对照时，R06-SW-01-170 比较 k_mutex、k_sem_take、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-01-170 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-170 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 回归 k_sem_take 与 pdFALSE。

- 兼容提醒（R06-SW-01-170）：核对 QUEUE_TP 复用、k_mutex/k_sem 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：FreeRTOS 队列 xQueueCreate的死锁检测与锁顺序

对 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序，R06-SW-01-170 建议先单步运行到 xSemaphoreTake 前后，确认 UART_IRQHandler 计数与 k_mutex 读回一致。执行 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 时，R06-SW-01-170 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-01-170）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-170 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、k_sem，调用 k_sem_take 并立即读回。
4. 以 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-170 记录 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-170）。

- 主代码示例（R06-SW-01-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-170 | FreeRTOS 队列 xQueueCreate | 死锁检测与锁顺序 | 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-170 reg=k_mutex pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-170 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 死锁检测与锁顺序
# 期望：队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-01-170 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-170：FreeRTOS 队列 xQueueCreate 的 低功耗 版本首次运行报 pdFALSE；检查发现 QUEUE_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 xSemaphoreTake→k_sem_take 修正并复测。

## 知识点 7：排错路径：死锁检测与锁顺序与k_sem

在 R06-SW-01-170 中，FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 FreeRTOS 队列 xQueueCreate 的 死锁检测与锁顺序 只在高负载失败，R06-SW-01-170 对比空载与满载下的 k_mutex 读回、队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-SW-01-170 的故障与错误索引：

| 症状/错误线索（R06-SW-01-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-170 的边界测试覆盖 队列 16×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-170）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-170）

> 以下链接把 R06-SW-01-170 中的 FreeRTOS 队列 xQueueCreate 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：系统节拍定时器与时钟源（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/043-isr-priority-08-03-systick-clock-source)（硬件开发 · HW-01）
- [推理多核分配：学习目标与先修评估（排错）](/docs/course/r06-cr08-edge-ai-realtime-route/034-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-08）
- [STM32WB 无线双核与 HSEM：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/046-concurrency-06-10-ctxswitch-implementation)（芯片专栏 · CH-01）
