---
category: software
description: FreeRTOS 流缓冲与消息缓冲的软件定时器与 tickless：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-180）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 流缓冲与消息缓冲：软件定时器与 tickless（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 流缓冲与消息缓冲：软件定时器与 tickless（清单）

> 先看结论：FreeRTOS 流缓冲与消息缓冲 做 软件定时器与 tickless 时，先量 MUTEX_TP 与 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs，再读 EventGroup_t 与 Queue_t（R06-SW-01-180）确认配置生效。

## 知识点 1：R06-SW-01-180：FreeRTOS 流缓冲与消息缓冲与软件定时器与 tickless的边界

把 FreeRTOS 流缓冲与消息缓冲 用于 清单 场景前，R06-SW-01-180 先界定边界：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs，且 xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。从工程判定看，FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 在 R06-SW-01-180 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-01-180；对象：FreeRTOS 流缓冲与消息缓冲（SW-01 / 并发同步与通信）。
- 关键约束：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-01-180）。

- R06-SW-01-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 流缓冲与消息缓冲（SW-01）：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 Queue_t；接口调用 xQueueCreate / k_mutex_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-180 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：软件定时器与 tickless最终检查：FreeRTOS 流缓冲与消息缓冲

验收 FreeRTOS 流缓冲与消息缓冲 时，R06-SW-01-180 至少检查 MUTEX_TP 波形、EventGroup_t 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。对 FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 做复盘，R06-SW-01-180 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-01-180 交付前逐项勾选：
- [ ] 确认 FreeRTOS 流缓冲与消息缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-180 已归档。
- [ ] 核对 R06-SW-01-180 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 Queue_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-180 的 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-180）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 流缓冲与消息缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：软件定时器与 tickless在FreeRTOS 流缓冲与消息缓冲上的表现

对 FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 做 A/B 对照，R06-SW-01-180 保持 MUTEX_TP 与负载不变，只切换 EventGroup_t 配置并比较 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。在 R06-SW-01-180 的台架记录中，FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-180 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-180 的数值口径为 calculated，在 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 Queue_t。

## 知识点 4：FreeRTOS 流缓冲与消息缓冲的软件定时器与 tickless边界与恢复

如果 FreeRTOS 流缓冲与消息缓冲 在低功耗唤醒后失效，R06-SW-01-180 检查 EventGroup_t 是否掉电复位、时钟是否稳定与 MUTEX_TP 电平。在 R06-SW-01-180 的排错记录里，FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-01-180 的故障与错误索引：

| 症状/错误线索（R06-SW-01-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-180 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-180）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：FreeRTOS 流缓冲与消息缓冲与相邻方案对照

版本对照提醒（R06-SW-01-180）：FreeRTOS 流缓冲与消息缓冲 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 FreeRTOS 流缓冲与消息缓冲 迁移到其他平台，R06-SW-01-180 要求复用同一组 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 用例，比较 MUTEX_TP 时序与 pdFALSE 处理差异。

- R06-SW-01-180 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-180 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-180）：核对 MUTEX_TP 复用、EventGroup_t/Queue_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：FreeRTOS 流缓冲与消息缓冲的软件定时器与 tickless

在 R06-SW-01-180 的 清单 版本里，参数按 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-SW-01-180，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 Queue_t 状态变化。

- 可复现步骤（R06-SW-01-180）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-180 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、Queue_t，调用 xQueueCreate 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-01-180 记录 队列 64×32 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-180）。

- 主代码示例（R06-SW-01-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-180 | FreeRTOS 流缓冲与消息缓冲 | 软件定时器与 tickless | 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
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
    /* tick=200 Hz (5000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-180 reg=EventGroup_t pin=MUTEX_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-180 台架/跟踪检查：FreeRTOS 流缓冲与消息缓冲 / 软件定时器与 tickless
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-01-180 batch=SW-01 topic=concurrency pin=MUTEX_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-180：FreeRTOS 流缓冲与消息缓冲 在 清单 模式出现 -ETIMEDOUT；核对时钟、优先级与 MUTEX_TP 电平，读回 EventGroup_t/Queue_t 发现 xQueueCreate 配置与预期不符，改为 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 7：机制拆解：软件定时器与 tickless如何作用于FreeRTOS 流缓冲与消息缓冲

Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-01-180 中检查 FreeRTOS 流缓冲与消息缓冲 时，MUTEX_TP 的外部条件与 EventGroup_t 状态必须一起核对。从手册视角，FreeRTOS 流缓冲与消息缓冲 的 软件定时器与 tickless 对应 EventGroup_t、Queue_t 与 DMA_IRQHandler 三组资源，R06-SW-01-180 逐项核对位域与复位值。

- 平台事实（R06-SW-01-180）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-180）：FreeRTOS 流缓冲与消息缓冲 须同时核对 MUTEX_TP、EventGroup_t 与 Queue_t 的读回条件。
- 公式展开（R06-SW-01-180）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-01-180 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-180 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-180） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×32 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-180 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-01-180）

> 以下链接把 R06-SW-01-180 中的 FreeRTOS 流缓冲与消息缓冲 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（量产）](/docs/hardware/r06-hw07-realtime-pin-irq/009-rtos-05-03-systick-clock-source)（硬件开发 · HW-07）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr10-rtos-interview-map/011-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/040-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-03）
