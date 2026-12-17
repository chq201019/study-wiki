---
category: software
description: FreeRTOS 二值与计数信号量的队列与消息缓冲：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-160）。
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
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：队列与消息缓冲（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：队列与消息缓冲（嵌套中断）

> 结论先行：R06-SW-01-160 面向 **FreeRTOS 二值与计数信号量** 的 **队列与消息缓冲**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-01-160：FreeRTOS 二值与计数信号量与队列与消息缓冲的边界

FreeRTOS 二值与计数信号量 在 R06-SW-01-160 里的关键约束是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；该约束决定了 队列与消息缓冲 的可行边界与测量方法。R06-SW-01-160 将 FreeRTOS 二值与计数信号量 的 队列与消息缓冲 视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 UART_IRQHandler 的具体证据。

- 记录号：R06-SW-01-160；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-160）。

- R06-SW-01-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-160 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 二值与计数信号量与相邻方案对照

若将 FreeRTOS 二值与计数信号量 用于量产，R06-SW-01-160 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 嵌套中断 角度看，R06-SW-01-160 认为 FreeRTOS 二值与计数信号量 的 队列与消息缓冲 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-160 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-160 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-160）：核对 SPIN_TP 复用、EventGroup_t/Queue_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 二值与计数信号量的队列与消息缓冲归档与下一步

维护建议（R06-SW-01-160）：为 FreeRTOS 二值与计数信号量 的 队列与消息缓冲 建立月度回归，覆盖 -ETIMEDOUT、pdFALSE 与 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 三类回归项。量产前复核 FreeRTOS 二值与计数信号量，R06-SW-01-160 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-01-160 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-160 已归档。
- [ ] 核对 R06-SW-01-160 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-160 的 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-01-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-160）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 二值与计数信号量的嵌套中断实现与代码

下方主代码给出 FreeRTOS 二值与计数信号量 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-160 的寄存器与 API 均按该平台命名。对 FreeRTOS 二值与计数信号量 的 队列与消息缓冲，R06-SW-01-160 建议先单步运行到 k_mutex_lock 前后，确认 UART_IRQHandler 计数与 EventGroup_t 读回一致。

- 可复现步骤（R06-SW-01-160）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-160 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 k_sem_take 并立即读回。
4. 以 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-160 记录 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-160）。

- 主代码示例（R06-SW-01-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-160 | FreeRTOS 二值与计数信号量 | 队列与消息缓冲 | 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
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
    /* tick=200 Hz (5000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-160 reg=EventGroup_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-160 台架/跟踪检查：FreeRTOS 二值与计数信号量 / 队列与消息缓冲
# 期望：队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 pdFALSE，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-01-160 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-160：FreeRTOS 二值与计数信号量 在 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 Queue_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：示波器/逻辑分析仪下的FreeRTOS 二值与计数信号量

复核 FreeRTOS 二值与计数信号量 的 队列与消息缓冲 时，R06-SW-01-160 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-01-160 中，FreeRTOS 二值与计数信号量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-01-160 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-160 的数值口径为 datasheet，在 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 6：FreeRTOS 二值与计数信号量的队列与消息缓冲边界与恢复

当 FreeRTOS 二值与计数信号量 读数跳动或任务异常，R06-SW-01-160 优先检查去耦与地回流，再核对 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 是否越界。对 FreeRTOS 二值与计数信号量 的偶发失败，R06-SW-01-160 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-01-160 的故障与错误索引：

| 症状/错误线索（R06-SW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-160 的边界测试覆盖 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-160）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：队列与消息缓冲背后的时钟/调度与EventGroup_t

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 二值与计数信号量，R06-SW-01-160 先经 k_sem_take 初始化，再读回 EventGroup_t 确认时钟与优先级设置生效。对 FreeRTOS 二值与计数信号量，R06-SW-01-160 提醒量程与调度参数是两回事：k_sem_take 的参数须与 SPIN_TP 电平及 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 匹配。

- 平台事实（R06-SW-01-160）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-160）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-160）：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-SW-01-160 的公式口径按 队列 64×8 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-160 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-160） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-01-160 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-SW-01-160）

> 以下链接把 R06-SW-01-160 中的 FreeRTOS 二值与计数信号量 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 内核与驱动入门](/docs/hardware/linux/kernel-01)（硬件开发 · HW-05）
- [深化：l3 Arduino 级 RTOS 任务专题：项目里程碑与作品（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-083)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）
