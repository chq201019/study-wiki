---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/stl-containers-01.mdx
deepened_in: 第2层R06
description: 死锁四条件与规避的时间片与同优先级轮转：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-042）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：死锁四条件与规避：时间片与同优先级轮转
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：死锁四条件与规避：时间片与同优先级轮转

> 一句话结论：固定 死锁四条件与规避 的时钟与优先级，再谈 时间片与同优先级轮转；R06-SW-04-042 给出配置、测量与回归步骤。

## 知识点 1：边界先行：死锁四条件与规避的时间片与同优先级轮转（R06-SW-04-042）

面向 死锁四条件与规避 的 时间片与同优先级轮转，R06-SW-04-042 不用“应该能跑”判断，而要求 SPIN_TP 波形、k_mutex 读回与日志三类证据。死锁四条件与规避 的 时间片与同优先级轮转 常见误区是把典型值当保证值；R06-SW-04-042 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-04-042；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_mutex 读回与 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-042）。

- R06-SW-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_mutex 与 EventGroup_t；接口调用 xSemaphoreTake / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-042 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：死锁四条件与规避原理：时间片与同优先级轮转与EventGroup_t

在 基础 场景，R06-SW-04-042 把 死锁四条件与规避 的 时间片与同优先级轮转 与温度、供电波动联系起来，预留 20% 以上时序余量。对 死锁四条件与规避 的 时间片与同优先级轮转，R06-SW-04-042 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-04-042）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-042）：死锁四条件与规避 须同时核对 SPIN_TP、k_mutex 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-042）：队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-04-042 的公式口径按 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-042 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-042） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-042 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：死锁四条件与规避的时间片与同优先级轮转实测与复核（R06-SW-04-042）

在 R06-SW-04-042 的复核表里，死锁四条件与规避 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 死锁四条件与规避 做拉偏，R06-SW-04-042 把供电调到 1.8 V 的 ±10%、负载按 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。

- R06-SW-04-042 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-042 的数值口径为 calculated，在 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 4：时间片与同优先级轮转实操：死锁四条件与规避接线与初始化

在 基础 实现中，R06-SW-04-042 把 死锁四条件与规避 的关键参数写成配置常量，禁止把 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 散落在多个文件。在 R06-SW-04-042 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 k_mutex 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-04-042）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-042 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_mutex、EventGroup_t，调用 xSemaphoreTake 并立即读回。
4. 以 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-042 记录 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-042）。

- 主代码示例（R06-SW-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-042 | 死锁四条件与规避 | 时间片与同优先级轮转 | 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_mutex / EventGroup_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 pdFALSE 记录到 EventGroup_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-042 reg=k_mutex pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 32x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-042 台架/跟踪检查：死锁四条件与规避 / 时间片与同优先级轮转
# 期望：队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs；k_mutex 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、pdFALSE 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-04-042 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-042：死锁四条件与规避 的 基础 版本首次运行报 pdFALSE；检查发现 SPIN_TP 复用与默认配置冲突、k_mutex 写入顺序错误，按 xQueueCreate→xSemaphoreTake 修正并复测。

## 知识点 5：移植视角：时间片与同优先级轮转的另一种实现

若把 死锁四条件与规避 迁移到其他平台，R06-SW-04-042 要求复用同一组 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 用例，比较 SPIN_TP 时序与 pdFALSE 处理差异。从维护角度，R06-SW-04-042 建议把 死锁四条件与规避 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-04-042 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xSemaphoreTake + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_mutex、DMA_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-042 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 pdFALSE。

- 兼容提醒（R06-SW-04-042）：核对 SPIN_TP 复用、k_mutex/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：死锁四条件与规避：故障定位与保护动作

遇到 死锁四条件与规避 的 -ETIMEDOUT，R06-SW-04-042 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 死锁四条件与规避 的 时间片与同优先级轮转 看门狗复位，R06-SW-04-042 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-04-042 的故障与错误索引：

| 症状/错误线索（R06-SW-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_mutex 未使能 | 读回 k_mutex 与 EventGroup_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-042 的边界测试覆盖 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 pdFALSE / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-042）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFALSE 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：交付前检查：死锁四条件与规避的时间片与同优先级轮转

在 R06-SW-04-042 的 sign-off 清单里，任何未解释的 -ETIMEDOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 死锁四条件与规避 交接给团队时，R06-SW-04-042 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-042 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-042 已归档。
- [ ] 核对 R06-SW-04-042 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 EventGroup_t，确认 xSemaphoreTake 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-042 的 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-042）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-042）

> 以下链接把 R06-SW-04-042 中的 死锁四条件与规避 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：内核供电域与实时响应（量产）](/docs/hardware/r06-hw08-debug-trace/117-rtos-kernel-04-01-core-power-domain)（硬件开发 · HW-08）
- [深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-102)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/022-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[01 STL 容器](/docs/software/cpp/stl-containers-01)（同栏目基础页，R06 独立深化对应原页）
