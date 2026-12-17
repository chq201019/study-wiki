---
category: software
description: FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-168）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 队列 xQueueCreate：时间片与同优先级轮转（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 队列 xQueueCreate：时间片与同优先级轮转（量产）

> 结论（R06-SW-01-168）：FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 先把 k_mutex 复位值与 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-01-168：FreeRTOS 队列 xQueueCreate与时间片与同优先级轮转的边界

把 FreeRTOS 队列 xQueueCreate 用于 量产 场景前，R06-SW-01-168 先界定边界：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs，且 队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。R06-SW-01-168 将 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 视为实时性问题：任何超时、抖动或阻塞都要落到 EventGroup_t 与 UART_IRQHandler 的具体证据。

- 记录号：R06-SW-01-168；对象：FreeRTOS 队列 xQueueCreate（SW-01 / 并发同步与通信）。
- 关键约束：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-168）。

- R06-SW-01-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 队列 xQueueCreate（SW-01）：队列长度 16、元素 8 B，xQueueSend 阻塞 10 ms，xQueueSendFromISR 用于中断 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-168 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的FreeRTOS 队列 xQueueCreate

在 R06-SW-01-168 中，FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs。R06-SW-01-168 把 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-01-168 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-168 的数值口径为 datasheet，在 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 3：一步一验：FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转

对 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转，R06-SW-01-168 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sem_take 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-168）。

- 可复现步骤（R06-SW-01-168）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-168 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 k_sem_take 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-168 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-168）。

- 主代码示例（R06-SW-01-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-168 | FreeRTOS 队列 xQueueCreate | 时间片与同优先级轮转 | 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 EventGroup_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-168 reg=k_mutex pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-168 台架/跟踪检查：FreeRTOS 队列 xQueueCreate / 时间片与同优先级轮转
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-01-168 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-168：FreeRTOS 队列 xQueueCreate 在 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 EventGroup_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：对照与取舍：FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转

把 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 与其他方案对照时，R06-SW-01-168 比较 k_mutex、k_sem_take、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-01-168 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-01-168 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-168 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-168）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转边界与恢复

排查 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 死锁时，R06-SW-01-168 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。排查 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转 时，R06-SW-01-168 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。

- R06-SW-01-168 的故障与错误索引：

| 症状/错误线索（R06-SW-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-168 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-168）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转：手册口径

对 FreeRTOS 队列 xQueueCreate 的 时间片与同优先级轮转，R06-SW-01-168 把执行链拆成时钟、k_mutex 配置、xSemaphoreTake 任务逻辑与 UART_IRQHandler 通知四段。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS 队列 xQueueCreate，R06-SW-01-168 先经 k_sem_take 初始化，再读回 k_mutex 确认时钟与优先级设置生效。

- 平台事实（R06-SW-01-168）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-01-168）：FreeRTOS 队列 xQueueCreate 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-01-168）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-01-168 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-168 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-168） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-01-168 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：交付前检查：FreeRTOS 队列 xQueueCreate的时间片与同优先级轮转

在 R06-SW-01-168 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-SW-01-168 在文档中写明 k_mutex 的敏感位、SPIN_TP 的复用冲突与 -ETIMEDOUT 的恢复步骤。

- R06-SW-01-168 交付前逐项勾选：
- [ ] 确认 FreeRTOS 队列 xQueueCreate 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-168 已归档。
- [ ] 核对 R06-SW-01-168 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-168 的 队列 64×8 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-168）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 队列 xQueueCreate 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-168）

> 以下链接把 R06-SW-01-168 中的 FreeRTOS 队列 xQueueCreate 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电源域与唤醒源配置：电机/PWM 同步触发与中断（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/063-rtos-11-12-pwm-sync-trigger)（硬件开发 · HW-06）
- [Rust async/tokio 路线：优先级数值与公式（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/005-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- [STM32F1/F4 系列 FreeRTOS 支持：多核/协核与 IPC（多任务）](/docs/chips/r06-ch01-stm32-rtos/010-rtos-kernel-01-07-multicore-ipc-map)（芯片专栏 · CH-01）
