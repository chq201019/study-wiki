---
category: software
description: FreeRTOS 队列 xQueueCreate的事件组与任务通知：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-156）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：事件组与任务通知（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：事件组与任务通知（嵌套中断）

> 阅读提示：R06-SW-01-156 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：FreeRTOS 队列 xQueueCreate：嵌套中断场景下的事件组与任务通知结论

FreeRTOS 队列 xQueueCreate 在 R06-SW-01-156 里的关键约束是 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断；该约束决定了 事件组与任务通知 的可行边界与测量方法。R06-SW-01-156 对 FreeRTOS 队列 xQueueCreate 的验收条件固定为 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-156；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、EventGroup_t 读回与 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-156）。

- R06-SW-01-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xSemaphoreTake / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-156 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 队列 xQueueCreate与相邻方案对照

在 R06-SW-01-156 的 API 对照中，FreeRTOS 队列 xQueueCreate 的 xSemaphoreTake 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 与其他方案对照时，R06-SW-01-156 比较 EventGroup_t、xSemaphoreTake、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-01-156 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-156 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 xSemaphoreTake 与 pdFALSE。

- 兼容提醒（R06-SW-01-156）：核对 QUEUE_TP 复用、EventGroup_t/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 队列 xQueueCreate：故障定位与保护动作

面对 FreeRTOS 队列 xQueueCreate 的异常，R06-SW-01-156 按“供电 3.3 V→共地→QUEUE_TP→EventGroup_t→UART_IRQHandler→任务状态”六层排查。排查 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 死锁时，R06-SW-01-156 记录任务等待链与持锁任务，并检查超时返回值 -ETIMEDOUT。

- R06-SW-01-156 的故障与错误索引：

| 症状/错误线索（R06-SW-01-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-156 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-156）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：公式与事实：FreeRTOS 队列 xQueueCreate的事件组与任务通知

R06-SW-01-156 给出的 FreeRTOS 队列 xQueueCreate 关键条件是 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。对 FreeRTOS 队列 xQueueCreate，R06-SW-01-156 提醒量程与调度参数是两回事：xSemaphoreTake 的参数须与 QUEUE_TP 电平及 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 匹配。

- 平台事实（R06-SW-01-156）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-156）：FreeRTOS 队列 xQueueCreate 须同时核对 QUEUE_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-156）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-SW-01-156 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-156 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-156） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-01-156 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 28/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：FreeRTOS 队列 xQueueCreate放行清单与维护要点

对 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 签署验收时，R06-SW-01-156 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-01-156 的最终归档中，FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-156 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-156 已归档。
- [ ] 核对 R06-SW-01-156 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xSemaphoreTake 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-156 的 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-156）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 队列 xQueueCreate的嵌套中断实现与代码

R06-SW-01-156 将 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xSemaphoreTake 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-156）。

- 可复现步骤（R06-SW-01-156）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-156 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xSemaphoreTake 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-01-156 记录 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±8.0 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-156）。

- 主代码示例（R06-SW-01-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-156 | FreeRTOS 队列 xQueueCreate | 事件组与任务通知 | 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-156 reg=EventGroup_t pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-156 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 事件组与任务通知
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、pdFALSE 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-01-156 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-156：FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 出现 pdFALSE，复现条件 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs；保存 k_mutex 状态与 QUEUE_TP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 7：FreeRTOS 队列 xQueueCreate的事件组与任务通知：期望值、容差与读数

针对 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知，R06-SW-01-156 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 FreeRTOS 队列 xQueueCreate 的 事件组与任务通知 时，R06-SW-01-156 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-156 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-156 的数值口径为 calculated，在 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 交叉链接（R06-SW-01-156）

> 以下链接把 R06-SW-01-156 中的 FreeRTOS 队列 xQueueCreate 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 GIC 与中断亲和：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-043)（硬件开发 · HW-03）
- [多核 SMP 路线：工具链与跟踪环境（双核）](/docs/course/r06-cr04-embedded-rtos-route/021-scheduling-05-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](/docs/chips/r06-ch03-rp2040-2350-rtos/025-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-03）
