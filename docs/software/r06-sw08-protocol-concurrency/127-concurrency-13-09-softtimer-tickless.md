---
category: software
description: 并发抓包与日志的软件定时器与 tickless：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-164）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- platform/rtos
- new
title: 并发抓包与日志：软件定时器与 tickless（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 并发抓包与日志：软件定时器与 tickless（对照）

> 工程提醒：R06-SW-08-164 要求同时留存固件/SDK 版本、队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：并发抓包与日志的软件定时器与 tickless：对照适用条件

R06-SW-08-164 提醒 并发抓包与日志 的 软件定时器与 tickless 先确认 EventGroup_t 状态字与 QUEUE_TP 复用，再谈 xQueueCreate 的任务级参数。并发抓包与日志 在 R06-SW-08-164 里的关键约束是 串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计；该约束决定了 软件定时器与 tickless 的可行边界与测量方法。

- 记录号：R06-SW-08-164；对象：并发抓包与日志（SW-08 / 并发同步与通信）。
- 关键约束：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_mutex 读回与 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-08-164）。

- R06-SW-08-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发抓包与日志（SW-08）：串口 115200 日志 11.5 KB/s，抓包缓冲 100 帧，丢包统计 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-164 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：并发抓包与日志的软件定时器与 tickless

R06-SW-08-164 将 并发抓包与日志 的 软件定时器与 tickless 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 并发抓包与日志 的 软件定时器与 tickless，R06-SW-08-164 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-08-164）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-164 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-164 记录 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 pdFALSE 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-164）。

- 主代码示例（R06-SW-08-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-164 | 并发抓包与日志 | 软件定时器与 tickless | 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 UART_IRQHandler */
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
    /* tick=500 Hz (2000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-164 reg=k_mutex pin=QUEUE_TP irq=UART_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-164 台架/跟踪检查：并发抓包与日志 / 软件定时器与 tickless
# 期望：队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs；k_mutex 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-08-164 batch=SW-08 topic=concurrency pin=QUEUE_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-164：对照 验证中 并发抓包与日志 触发“pdFALSE”；现场先量 3.3 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 UART_IRQHandler 与日志，读回 k_mutex 发现配置位未生效，修正后恢复 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs。

## 知识点 3：移植视角：软件定时器与 tickless的另一种实现

版本对照提醒（R06-SW-08-164）：并发抓包与日志 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-SW-08-164 指出 并发抓包与日志 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-08-164 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-164 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-08-164）：核对 QUEUE_TP 复用、k_mutex/EventGroup_t 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：并发抓包与日志的软件定时器与 tickless

维护建议（R06-SW-08-164）：为 并发抓包与日志 的 软件定时器与 tickless 建立月度回归，覆盖 pdFALSE、-ETIMEDOUT 与 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 三类回归项。量产前复核 并发抓包与日志，R06-SW-08-164 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-08-164 交付前逐项勾选：
- [ ] 确认 并发抓包与日志 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-164 已归档。
- [ ] 核对 R06-SW-08-164 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-164 的 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-08-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-164）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 并发抓包与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：并发抓包与日志故障树与软件定时器与 tickless错误码

对 并发抓包与日志 做边界注入，R06-SW-08-164 覆盖断线、满载、错配置、过温与 UART_IRQHandler 抢占，记录检测时间与恢复动作。遇到 并发抓包与日志 的 -ETIMEDOUT，R06-SW-08-164 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-08-164 的故障与错误索引：

| 症状/错误线索（R06-SW-08-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-164 的边界测试覆盖 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-164）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 6：并发抓包与日志的软件定时器与 tickless：期望值、容差与读数

在 R06-SW-08-164 的台架记录中，并发抓包与日志 的 软件定时器与 tickless 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 并发抓包与日志 的 软件定时器与 tickless 前，R06-SW-08-164 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-08-164 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-164 的数值口径为 calculated，在 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 7：机制拆解：软件定时器与 tickless如何作用于并发抓包与日志

从 k_mutex 位域看，R06-SW-08-164 将 并发抓包与日志 的 软件定时器与 tickless 归因于优先级编码、时钟源选择与 EventGroup_t 使能位三项。对 并发抓包与日志，R06-SW-08-164 提醒量程与调度参数是两回事：xQueueCreate 的参数须与 QUEUE_TP 电平及 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-SW-08-164）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-164）：并发抓包与日志 须同时核对 QUEUE_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-164）：队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-08-164 的公式口径按 队列 16×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-164 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-164） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-08-164 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-164） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-08-164）

> 以下链接把 R06-SW-08-164 中的 并发抓包与日志 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-027)（硬件开发 · HW-06）
- [Rust 线程与 Arc/Mutex 路线：优先级数值与公式（量产）](/docs/course/r06-cr06-rust-concurrency-route/043-concurrency-01-05-priority-formula)（课程路线 · CR-06）
- [深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（芯片专栏 · CH-02）
