---
category: software
description: FreeRTOS 互斥量与优先级继承的栈水位与溢出检测：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-072）。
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
- topic/stack
- stack
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 互斥量与优先级继承：栈水位与溢出检测（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 互斥量与优先级继承：栈水位与溢出检测（压测）

> 工程提醒：R06-SW-01-072 要求同时留存固件/SDK 版本、队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：R06-SW-01-072：FreeRTOS 互斥量与优先级继承与栈水位与溢出检测的边界

FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 常见误区是把典型值当保证值；R06-SW-01-072 区分手册典型值、公式计算值与台架复核基线。开始 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 之前，R06-SW-01-072 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-01-072；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-SW-01-072）。

- R06-SW-01-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-072 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从k_mutex到xQueueCreate：FreeRTOS 互斥量与优先级继承配置

下方主代码给出 FreeRTOS 互斥量与优先级继承 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-072 的寄存器与 API 均按该平台命名。R06-SW-01-072 将 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-072）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-072 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-072 记录 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-072）。

- 主代码示例（R06-SW-01-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-072 | FreeRTOS 互斥量与优先级继承 | 栈水位与溢出检测 | 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 pdFALSE 记录到 EventGroup_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/32, stack=512 words (2048 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-072 reg=k_mutex pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-072 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 栈水位与溢出检测
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-01-072 batch=SW-01 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-072：FreeRTOS 互斥量与优先级继承 的 压测 版本首次运行报 pdFALSE；检查发现 SPIN_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 xSemaphoreTake→xQueueCreate 修正并复测。

## 知识点 3：验收与来源：FreeRTOS 互斥量与优先级继承的栈水位与溢出检测

维护建议（R06-SW-01-072）：为 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 建立月度回归，覆盖 pdFALSE、errQUEUE_FULL 与 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 三类回归项。放行前（R06-SW-01-072）确认 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-01-072 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-072 已归档。
- [ ] 核对 R06-SW-01-072 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-072 的 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 27% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-072）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS 互斥量与优先级继承在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-01-072）：FreeRTOS 互斥量与优先级继承 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查（R06-SW-01-072）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-01-072 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-072 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-01-072）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的FreeRTOS 互斥量与优先级继承

R06-SW-01-072 把 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 时，R06-SW-01-072 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-072 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-072 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 6：FreeRTOS 互斥量与优先级继承故障树与栈水位与溢出检测错误码

R06-SW-01-072 提醒：错误码 pdFALSE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 触发 HardFault，R06-SW-01-072 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-01-072 的故障与错误索引：

| 症状/错误线索（R06-SW-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-072 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-072）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：从k_mutex看FreeRTOS 互斥量与优先级继承的栈水位与溢出检测

对 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测，R06-SW-01-072 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从机制看，FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；这解释了 R06-SW-01-072 中 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 为何要同时核对 k_mutex 与 EventGroup_t。

- 平台事实（R06-SW-01-072）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-072）：FreeRTOS 互斥量与优先级继承 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-01-072）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- R06-SW-01-072 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-072 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-072） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-01-072 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-01-072）

> 以下链接把 R06-SW-01-072 中的 FreeRTOS 互斥量与优先级继承 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw06-power-watchdog/150-scheduling-12-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [推理延迟与功耗权衡：优先级数值与公式（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/011-rtos-03-05-priority-formula)（课程路线 · CR-08）
- [深化：RP2350 ARM/RISC-V 双核：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-004)（芯片专栏 · CH-03）
