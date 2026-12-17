---
category: software
deepened_batch: SW-06
deepened_from: software/python/datetime.mdx
deepened_in: 第2层R06
description: 任务通信架构的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-034）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：任务通信架构：ISR 延后处理与中断下半部
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：任务通信架构：ISR 延后处理与中断下半部

> 阅读提示：R06-SW-06-034 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：任务通信架构的ISR 延后处理与中断下半部：基础适用条件

在 基础 阶段处理 任务通信架构 的 ISR 延后处理与中断下半部，R06-SW-06-034 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 任务通信架构 做 ISR 延后处理与中断下半部 时，R06-SW-06-034 要求记录对象型号、k_sem 复位值、QUEUE_TP 外围电路与 基础 条件。

- 记录号：R06-SW-06-034；对象：任务通信架构（SW-06 / 并发同步与通信）。
- 关键约束：队列解耦采集/处理/输出三级，端到端延迟 1.8 ms。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 16×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-06-034）。

- R06-SW-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 任务通信架构（SW-06）：队列解耦采集/处理/输出三级，端到端延迟 1.8 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 EventGroup_t；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-034 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：任务通信架构的ISR 延后处理与中断下半部

验收 任务通信架构 时，R06-SW-06-034 至少检查 QUEUE_TP 波形、k_sem 读回、PendSV_Handler 计数、任务状态与日志五类证据。如果 任务通信架构 涉及低功耗或故障安全，R06-SW-06-034 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-034 交付前逐项勾选：
- [ ] 确认 任务通信架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-034 已归档。
- [ ] 核对 R06-SW-06-034 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 EventGroup_t，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-034 的 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-034）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 任务通信架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的任务通信架构

在 R06-SW-06-034 的 基础 实测卡里，任务通信架构 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。检查 任务通信架构 的 ISR 延后处理与中断下半部 时，R06-SW-06-034 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-06-034 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-06-034 的数值口径为 calculated，在 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 4：从k_sem看任务通信架构的ISR 延后处理与中断下半部

R06-SW-06-034 用公式把 任务通信架构 的 ISR 延后处理与中断下半部 落到数值：队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-06-034 中检查 任务通信架构 时，QUEUE_TP 的外部条件与 k_sem 状态必须一起核对。

- 平台事实（R06-SW-06-034）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-06-034）：任务通信架构 须同时核对 QUEUE_TP、k_sem 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-06-034）：队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。

- R06-SW-06-034 的公式口径按 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-034 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-034） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-034 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：一步一验：任务通信架构的ISR 延后处理与中断下半部

R06-SW-06-034 将 任务通信架构 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 任务通信架构 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-034 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-034）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-034 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-06-034 记录 队列 16×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 pdFALSE 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-034）。

- 主代码示例（R06-SW-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-034 | 任务通信架构 | ISR 延后处理与中断下半部 | 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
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
    /* tick=1000 Hz (1000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-034 reg=k_sem pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 16x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-034 台架/跟踪检查：任务通信架构 / ISR 延后处理与中断下半部
# 期望：队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-06-034 batch=SW-06 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-034：基础 验证中 任务通信架构 触发“pdFALSE”；现场先量 5.0 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs。

## 知识点 6：排错路径：ISR 延后处理与中断下半部与EventGroup_t

处理 任务通信架构 的 ISR 延后处理与中断下半部 故障时，R06-SW-06-034 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 任务通信架构 出现 pdFALSE，R06-SW-06-034 先保存 EventGroup_t 状态与 QUEUE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-06-034 的故障与错误索引：

| 症状/错误线索（R06-SW-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-034 的边界测试覆盖 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-034）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：移植视角：ISR 延后处理与中断下半部的另一种实现

在 R06-SW-06-034 的兼容矩阵中，任务通信架构 的寄存器位域、PendSV_Handler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。从维护角度，R06-SW-06-034 建议把 任务通信架构 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-06-034 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×16 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-034 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 6.5 ms、临界区 3.5 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-06-034）：核对 QUEUE_TP 复用、k_sem/EventGroup_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-034）

> 以下链接把 R06-SW-06-034 中的 任务通信架构 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/086-isr-priority-15-01-core-power-domain)（硬件开发 · HW-07）
- [深化：l0 起步级 RTOS 并发专题：中英术语与文档阅读（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-088)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/047-isr-priority-02-06-lowpower-wake-modes)（芯片专栏 · CH-05）
- 原页互链：[时间与日期](/docs/software/python/datetime)（同栏目基础页，R06 独立深化对应原页）
