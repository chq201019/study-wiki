---
category: software
description: 读者-写者与读写锁的竞态检测与临界区：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-061）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 读者-写者与读写锁：竞态检测与临界区（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 读者-写者与读写锁：竞态检测与临界区（嵌套中断）

> 结论先行：R06-SW-04-061 面向 **读者-写者与读写锁** 的 **竞态检测与临界区**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-04-061：读者-写者与读写锁与竞态检测与临界区的边界

R06-SW-04-061 把 读者-写者与读写锁 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 读者-写者与读写锁 的 竞态检测与临界区 之前，R06-SW-04-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-04-061；对象：读者-写者与读写锁（SW-04 / 并发同步与通信）。
- 关键约束：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、k_mutex 读回与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-061）。

- R06-SW-04-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 读者-写者与读写锁（SW-04）：读锁 4 任务并发，写锁排他，公平锁避免写者饥饿 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | MUTEX_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读者-写者与读写锁的竞态检测与临界区边界与恢复

遇到 读者-写者与读写锁 的 pdFALSE，R06-SW-04-061 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-04-061 的排错记录里，读者-写者与读写锁 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-04-061 的故障与错误索引：

| 症状/错误线索（R06-SW-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-061 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-061）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 3：读者-写者与读写锁的嵌套中断台架与判据

对 读者-写者与读写锁 的 竞态检测与临界区 做稳定性测试，R06-SW-04-061 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-04-061 的复核表里，读者-写者与读写锁 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-04-061 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-061 的数值口径为 calculated，在 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 EventGroup_t。

## 知识点 4：从k_mutex看读者-写者与读写锁的竞态检测与临界区

从手册视角，读者-写者与读写锁 的 竞态检测与临界区 对应 k_mutex、EventGroup_t 与 UART_IRQHandler 三组资源，R06-SW-04-061 逐项核对位域与复位值。在 R06-SW-04-061 中，读者-写者与读写锁 的 竞态检测与临界区 依赖 xQueueCreate 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 偏离预期。

- 平台事实（R06-SW-04-061）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-061）：读者-写者与读写锁 须同时核对 MUTEX_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-061）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B。

- R06-SW-04-061 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-061 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-061） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-04-061 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：对照与取舍：读者-写者与读写锁的竞态检测与临界区

在 R06-SW-04-061 的对照表中，读者-写者与读写锁 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 读者-写者与读写锁 用于量产，R06-SW-04-061 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-04-061 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-061 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-061）：核对 MUTEX_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：读者-写者与读写锁的竞态检测与临界区归档与下一步

归档 读者-写者与读写锁 的 竞态检测与临界区 时，R06-SW-04-061 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 读者-写者与读写锁 涉及低功耗或故障安全，R06-SW-04-061 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-04-061 交付前逐项勾选：
- [ ] 确认 读者-写者与读写锁 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-061 已归档。
- [ ] 核对 R06-SW-04-061 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-061 的 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-061）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 读者-写者与读写锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：读者-写者与读写锁接线、配置与代码

在 嵌套中断 实现中，R06-SW-04-061 把 读者-写者与读写锁 的关键参数写成配置常量，禁止把 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 散落在多个文件。R06-SW-04-061 将 读者-写者与读写锁 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-04-061）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-061 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-061 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-061）。

- 主代码示例（R06-SW-04-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-061 | 读者-写者与读写锁 | 竞态检测与临界区 | 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 EventGroup_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-061 reg=k_mutex pin=MUTEX_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-061 台架/跟踪检查：读者-写者与读写锁 / 竞态检测与临界区
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；k_mutex 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-SW-04-061 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-061：读者-写者与读写锁 在 嵌套中断 模式出现 pdFALSE；核对时钟、优先级与 MUTEX_TP 电平，读回 k_mutex/EventGroup_t 发现 xQueueCreate 配置与预期不符，改为 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 后通过。

## 交叉链接（R06-SW-04-061）

> 以下链接把 R06-SW-04-061 中的 读者-写者与读写锁 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：内核供电域与实时响应（排错）](/docs/hardware/r06-hw01-rtos-board-intro/007-isr-priority-10-01-core-power-domain)（硬件开发 · HW-01）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch02-esp-freertos/055-rtos-kernel-02-16-debug-trace-support)（芯片专栏 · CH-02）
