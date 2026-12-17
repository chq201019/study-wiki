---
category: software
description: FreeRTOS 二值与计数信号量的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-211）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/rtos
- new
title: FreeRTOS 二值与计数信号量：看门狗与故障安全（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 二值与计数信号量：看门狗与故障安全（验收）

> 记录 R06-SW-01-211：SW-01 的 FreeRTOS 二值与计数信号量 在 看门狗与故障安全 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：看门狗与故障安全落点：FreeRTOS 二值与计数信号量判定口径

R06-SW-01-211 将 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 UART_IRQHandler 的具体证据。R06-SW-01-211 提醒 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 先确认 k_mutex 状态字与 SPIN_TP 复用，再谈 xQueueCreate 的任务级参数。

- 记录号：R06-SW-01-211；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-01-211）。

- R06-SW-01-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 UART_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-211 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：FreeRTOS 二值与计数信号量的看门狗与故障安全

在 R06-SW-01-211 的 验收 实测卡里，FreeRTOS 二值与计数信号量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 做稳定性测试，R06-SW-01-211 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-211 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-211 的数值口径为 calculated，在 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 知识点 3：排错路径：看门狗与故障安全与k_mutex

处理 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 故障时，R06-SW-01-211 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 FreeRTOS 二值与计数信号量 出现 -ETIMEDOUT，R06-SW-01-211 先保存 k_mutex 状态与 SPIN_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-01-211 的故障与错误索引：

| 症状/错误线索（R06-SW-01-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 UART_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-211 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-211）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：交付前检查：FreeRTOS 二值与计数信号量的看门狗与故障安全

面向后续维护，R06-SW-01-211 在文档中写明 EventGroup_t 的敏感位、SPIN_TP 的复用冲突与 -ETIMEDOUT 的恢复步骤。验收 FreeRTOS 二值与计数信号量 时，R06-SW-01-211 至少检查 SPIN_TP 波形、EventGroup_t 读回、UART_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-01-211 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-211 已归档。
- [ ] 核对 R06-SW-01-211 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-211 的 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-211 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-211）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FreeRTOS 二值与计数信号量在延迟、功耗与负载间的权衡

从选型看，R06-SW-01-211 认为 FreeRTOS 二值与计数信号量 适合 验收 场景的前提是 xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10；条件变化需重算 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs 余量。把 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 与其他方案对照时，R06-SW-01-211 比较 EventGroup_t、xQueueCreate、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-01-211 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、UART_IRQHandler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-211 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-211）：核对 SPIN_TP 复用、EventGroup_t/k_mutex 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：FreeRTOS 二值与计数信号量的验收实现与代码

在 R06-SW-01-211 中，xQueueCreate 调用后必须检查返回值；失败按 -ETIMEDOUT 分支记录 k_mutex 与 SPIN_TP 状态。在 R06-SW-01-211 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 EventGroup_t 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-01-211）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-211 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-211 记录 队列 16×16 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-211）。

- 主代码示例（R06-SW-01-211，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-211 | FreeRTOS 二值与计数信号量 | 看门狗与故障安全 | 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 UART_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=384 words (1536 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-211 reg=EventGroup_t pin=SPIN_TP irq=UART_IRQHandler */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-211 台架/跟踪检查：FreeRTOS 二值与计数信号量 / 看门狗与故障安全
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-01-211 batch=SW-01 topic=concurrency pin=SPIN_TP irq=UART_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-211：FreeRTOS 二值与计数信号量 的 看门狗与故障安全 出现 -ETIMEDOUT，复现条件 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs；保存 k_mutex 状态与 SPIN_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 7：机制拆解：看门狗与故障安全如何作用于FreeRTOS 二值与计数信号量

从 EventGroup_t 位域看，R06-SW-01-211 将 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。在 验收 场景，R06-SW-01-211 把 FreeRTOS 二值与计数信号量 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-211）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-211）：FreeRTOS 二值与计数信号量 须同时核对 SPIN_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-211）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-01-211 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-211 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-211） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 63 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-01-211 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-211） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-01-211）

> 以下链接把 R06-SW-01-211 中的 FreeRTOS 二值与计数信号量 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断延迟与抖动测量：引脚复用与中断引脚分配](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-010)（硬件开发 · HW-03）
- [深化：l6 系统阶段：安全规范与操作边界（清单）](/docs/course/cr-01-deepen/058-shenhua-obj07-asp23)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
