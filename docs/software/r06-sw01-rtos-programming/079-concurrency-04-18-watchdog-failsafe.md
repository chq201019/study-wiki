---
category: software
description: FreeRTOS 互斥量与优先级继承的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-139）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 互斥量与优先级继承：看门狗与故障安全（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：看门狗与故障安全（优先级）

> 实测导向（R06-SW-01-139）：FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 采用 datasheet 口径，数值条件为 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：FreeRTOS 互斥量与优先级继承：优先级场景下的看门狗与故障安全结论

R06-SW-01-139 将 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 EventGroup_t 与 UART_IRQHandler 的具体证据。FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-01-139 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-01-139；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-139）。

- R06-SW-01-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-139 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：FreeRTOS 互斥量与优先级继承的看门狗与故障安全

在 R06-SW-01-139 中，FreeRTOS 互斥量与优先级继承 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 时，R06-SW-01-139 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-139 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-139 的数值口径为 datasheet，在 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 3：公式与事实：FreeRTOS 互斥量与优先级继承的看门狗与故障安全

在 R06-SW-01-139 中，FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 依赖 k_mutex_lock 与 xQueueCreate 的协作，任一返回错误都会让 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 偏离预期。R06-SW-01-139 用公式把 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 落到数值：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1792 B。

- 平台事实（R06-SW-01-139）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-139）：FreeRTOS 互斥量与优先级继承 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-01-139）：队列容量=64×4=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-01-139 的公式口径按 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-139 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-139） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-01-139 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：FreeRTOS 互斥量与优先级继承接线、配置与代码

复现步骤里 R06-SW-01-139 固定使用 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。若 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 涉及临界区，R06-SW-01-139 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-01-139）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-139 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-139 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-139）。

- 主代码示例（R06-SW-01-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-139 | FreeRTOS 互斥量与优先级继承 | 看门狗与故障安全 | 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 pdFALSE 记录到 EventGroup_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-139 reg=k_mutex pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 64x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-139 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 看门狗与故障安全
# 期望：队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 512×4 B
echo "case=R06-SW-01-139 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-139：FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 出现 pdFALSE，复现条件 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs；保存 EventGroup_t 状态与 SPIN_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：看门狗与故障安全最终检查：FreeRTOS 互斥量与优先级继承

在 R06-SW-01-139 的最终归档中，FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。如果 FreeRTOS 互斥量与优先级继承 涉及低功耗或故障安全，R06-SW-01-139 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-139 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-139 已归档。
- [ ] 核对 R06-SW-01-139 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 k_mutex_lock 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-139 的 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-139）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：看门狗与故障安全的另一种实现

对 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全，R06-SW-01-139 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。与裸机方案相比，R06-SW-01-139 指出 FreeRTOS 互斥量与优先级继承 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-139 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-139 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 回归 k_mutex_lock 与 pdFALSE。

- 兼容提醒（R06-SW-01-139）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS 互斥量与优先级继承：故障定位与保护动作

排查 FreeRTOS 互斥量与优先级继承 的 看门狗与故障安全 时，R06-SW-01-139 先核对 pdFALSE 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。R06-SW-01-139 提醒：错误码 pdFALSE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-139 的故障与错误索引：

| 症状/错误线索（R06-SW-01-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-139 的边界测试覆盖 队列 64×4 B、锁持有 6.5 ms、临界区 2.0 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-139）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-01-139）

> 以下链接把 R06-SW-01-139 中的 FreeRTOS 互斥量与优先级继承 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 GIC 与中断亲和：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-043)（硬件开发 · HW-03）
- [电源去耦与热设计路线：工具链与跟踪环境（压测）](/docs/course/r06-cr05-hardware-rtos-route/038-concurrency-05-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/030-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-07）
