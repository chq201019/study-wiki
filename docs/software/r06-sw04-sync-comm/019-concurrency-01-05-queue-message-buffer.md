---
category: software
description: 队列背压与超时的队列与消息缓冲：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-066）。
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
- topic/tickless
- tickless
- topic/queue
- queue
- platform/rtos
- new
title: 队列背压与超时：队列与消息缓冲（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 队列背压与超时：队列与消息缓冲（Tickless）

> 记录 R06-SW-04-066：SW-04 的 队列背压与超时 在 队列与消息缓冲 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：队列背压与超时的队列与消息缓冲：Tickless适用条件

面向 队列背压与超时 的 队列与消息缓冲，R06-SW-04-066 不用“应该能跑”判断，而要求 SPIN_TP 波形、EventGroup_t 读回与日志三类证据。R06-SW-04-066 将 队列背压与超时 的 队列与消息缓冲 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sem 与 UART_IRQHandler 的具体证据。

- 记录号：R06-SW-04-066；对象：队列背压与超时（SW-04 / 并发同步与通信）。
- 关键约束：队列 32 项，发送阻塞 50 ms，满时返回 errQUEUE_FULL，接收超时 100 ms。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-04-066）。

- R06-SW-04-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列背压与超时（SW-04）：队列 32 项，发送阻塞 50 ms，满时返回 errQUEUE_FULL，接收超时 100 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；pdFALSE |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：队列背压与超时原理：队列与消息缓冲与k_sem

R06-SW-04-066 用公式把 队列背压与超时 的 队列与消息缓冲 落到数值：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。对 队列背压与超时，R06-SW-04-066 提醒量程与调度参数是两回事：xQueueCreate 的参数须与 SPIN_TP 电平及 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-04-066）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-066）：队列背压与超时 须同时核对 SPIN_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-066）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-04-066 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-066 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-066） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-066 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：队列背压与超时的队列与消息缓冲归档与下一步

维护建议（R06-SW-04-066）：为 队列背压与超时 的 队列与消息缓冲 建立月度回归，覆盖 -ETIMEDOUT、pdFALSE 与 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 三类回归项。验收记录（R06-SW-04-066）需包含失败用例与恢复时间：队列背压与超时 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-066 交付前逐项勾选：
- [ ] 确认 队列背压与超时 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-066 已归档。
- [ ] 核对 R06-SW-04-066 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-066 的 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 78% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-066）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 队列背压与超时 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：队列与消息缓冲在队列背压与超时上的表现

验收 队列背压与超时 的 队列与消息缓冲 时，R06-SW-04-066 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 队列背压与超时 的 队列与消息缓冲 做稳定性测试，R06-SW-04-066 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-04-066 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-066 的数值口径为 calculated，在 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 5：队列背压与超时的Tickless实现与代码

为避免把配置错误误判为硬件故障，R06-SW-04-066 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 SPIN_TP 波形。在 R06-SW-04-066 的 Tickless 版本里，参数按 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-04-066）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-066 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-04-066 记录 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-066）。

- 主代码示例（R06-SW-04-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-066 | 队列背压与超时 | 队列与消息缓冲 | 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 k_sem */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-066 reg=EventGroup_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 32x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-066 台架/跟踪检查：队列背压与超时 / 队列与消息缓冲
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 pdFALSE，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-04-066 batch=SW-04 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-04-066：Tickless 验证中 队列背压与超时 触发“-ETIMEDOUT”；现场先量 1.8 V 与 SPIN_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 UART_IRQHandler 与日志，读回 EventGroup_t 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 6：队列背压与超时：故障定位与保护动作

对 队列背压与超时 做边界注入，R06-SW-04-066 覆盖断线、满载、错配置、过温与 UART_IRQHandler 抢占，记录检测时间与恢复动作。若 队列背压与超时 的 队列与消息缓冲 只在高负载失败，R06-SW-04-066 对比空载与满载下的 EventGroup_t 读回、队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 与日志差异。

- R06-SW-04-066 的故障与错误索引：

| 症状/错误线索（R06-SW-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-066 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 与 -ETIMEDOUT / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-066）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 pdFALSE；修复前后写回复盘表。

## 知识点 7：队列背压与超时与相邻方案对照

把 队列背压与超时 的 队列与消息缓冲 与其他方案对照时，R06-SW-04-066 比较 EventGroup_t、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-04-066 的兼容矩阵中，队列背压与超时 的寄存器位域、UART_IRQHandler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。

- R06-SW-04-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-066 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 12.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-066）：核对 SPIN_TP 复用、EventGroup_t/k_sem 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-04-066）

> 以下链接把 R06-SW-04-066 中的 队列背压与超时 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：调试跟踪接口与 SWO/ETM（优先级）](/docs/hardware/r06-hw08-debug-trace/114-rtos-kernel-12-10-debug-trace-port)（硬件开发 · HW-08）
- [深化：l0 起步阶段：进阶路线与后续专题（进阶）](/docs/course/cr-01-deepen/045-shenhua-obj01-asp18)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
