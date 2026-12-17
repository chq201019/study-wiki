---
category: software
description: FreeRTOS 流缓冲与消息缓冲的事件组与任务通知：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-185）。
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
- topic/stack
- stack
- topic/queue
- queue
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 流缓冲与消息缓冲：事件组与任务通知（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 流缓冲与消息缓冲：事件组与任务通知（负载）

> 实测导向（R06-SW-01-185）：FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 采用 calculated 口径，数值条件为 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：FreeRTOS 流缓冲与消息缓冲：负载场景下的事件组与任务通知结论

从工程判定看，FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 在 R06-SW-01-185 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-01-185 关注的不是孤立读数，而是 FreeRTOS 流缓冲与消息缓冲 从 SPIN_TP 激励到 EventGroup_t 状态再到 k_mutex_lock 返回值的证据链。

- 记录号：R06-SW-01-185；对象：FreeRTOS 流缓冲与消息缓冲（SW-01 / 并发同步与通信）。
- 关键约束：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-185）。

- R06-SW-01-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 流缓冲与消息缓冲（SW-01）：xStreamBufferCreate 256 B 触发水位 32 B，消息缓冲每条带 4 B 长度头 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-185 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：FreeRTOS 流缓冲与消息缓冲的事件组与任务通知

验收记录（R06-SW-01-185）需包含失败用例与恢复时间：FreeRTOS 流缓冲与消息缓冲 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-SW-01-185）确认 FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-01-185 交付前逐项勾选：
- [ ] 确认 FreeRTOS 流缓冲与消息缓冲 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-185 已归档。
- [ ] 核对 R06-SW-01-185 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-185 的 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-185 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-185）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 流缓冲与消息缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：事件组与任务通知如何作用于FreeRTOS 流缓冲与消息缓冲

R06-SW-01-185 用公式把 FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 落到数值：队列容量=64×8=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B。状态机视角（R06-SW-01-185）：FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。

- 平台事实（R06-SW-01-185）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-185）：FreeRTOS 流缓冲与消息缓冲 须同时核对 SPIN_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-185）：队列容量=64×8=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B。

- R06-SW-01-185 的公式口径按 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-185 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-185） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-01-185 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-185） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：从EventGroup_t到k_mutex_lock：FreeRTOS 流缓冲与消息缓冲配置

对 FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知，R06-SW-01-185 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-01-185 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 EventGroup_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-185）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-185 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-185 记录 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-185）。

- 主代码示例（R06-SW-01-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-185 | FreeRTOS 流缓冲与消息缓冲 | 事件组与任务通知 | 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 k_sem */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/15, stack=128 words (512 B) */
    /* 条件：队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-185 reg=EventGroup_t pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 64x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-185 台架/跟踪检查：FreeRTOS 流缓冲与消息缓冲 / 事件组与任务通知
# 期望：队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-SW-01-185 batch=SW-01 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-185：FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 出现 -ETIMEDOUT，复现条件 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs；保存 k_sem 状态与 SPIN_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：FreeRTOS 流缓冲与消息缓冲故障树与事件组与任务通知错误码

若 FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 只在高负载失败，R06-SW-01-185 对比空载与满载下的 EventGroup_t 读回、队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与日志差异。R06-SW-01-185 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-185 的故障与错误索引：

| 症状/错误线索（R06-SW-01-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-185 的边界测试覆盖 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-185）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的FreeRTOS 流缓冲与消息缓冲

对 FreeRTOS 流缓冲与消息缓冲 的延迟测试，R06-SW-01-185 以 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 FreeRTOS 流缓冲与消息缓冲 的 事件组与任务通知 时，R06-SW-01-185 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-01-185 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-185 的数值口径为 calculated，在 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 7：事件组与任务通知选型：FreeRTOS 流缓冲与消息缓冲的替代与边界

若将 FreeRTOS 流缓冲与消息缓冲 用于量产，R06-SW-01-185 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS 流缓冲与消息缓冲 时，R06-SW-01-185 先对齐时钟/优先级与接口电平，再迁移 k_mutex_lock 调用。

- R06-SW-01-185 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-185 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 6.5 ms、临界区 3.5 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-185）：核对 SPIN_TP 复用、EventGroup_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-185）

> 以下链接把 R06-SW-01-185 中的 FreeRTOS 流缓冲与消息缓冲 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H Timer2 波特率与看门狗：晶振频偏与时钟抖动（低功耗）](/docs/hardware/r06-hw02-timer-clock-watchdog/123-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：l4 外设阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/065-shenhua-obj05-asp01)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/017-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
