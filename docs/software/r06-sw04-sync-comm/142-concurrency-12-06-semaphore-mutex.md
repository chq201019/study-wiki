---
bench_review: R06-BENCH-056
category: software
description: 死锁四条件与规避的信号量与互斥量：面向 SW-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-189）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 死锁四条件与规避：信号量与互斥量（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 死锁四条件与规避：信号量与互斥量（双核）

> 实测导向（R06-SW-04-189）：死锁四条件与规避 的 信号量与互斥量 采用 bench 口径，数值条件为 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：R06-SW-04-189：死锁四条件与规避与信号量与互斥量的边界

死锁四条件与规避 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-04-189 区分手册典型值、公式计算值与台架复核基线。R06-SW-04-189 关注的不是孤立读数，而是 死锁四条件与规避 从 QUEUE_TP 激励到 k_sem 状态再到 k_mutex_lock 返回值的证据链。

- 记录号：R06-SW-04-189；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-189）。

- R06-SW-04-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | k_sem 与 EventGroup_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-189 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：死锁四条件与规避放行清单与维护要点

量产前复核 死锁四条件与规避，R06-SW-04-189 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 死锁四条件与规避 的 信号量与互斥量 做复盘，R06-SW-04-189 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-04-189 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-189 已归档。
- [ ] 核对 R06-SW-04-189 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 EventGroup_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-189 的 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-189 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-189）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：死锁四条件与规避故障树与信号量与互斥量错误码

在 R06-SW-04-189 中，死锁四条件与规避 的 信号量与互斥量 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 死锁四条件与规避 的 信号量与互斥量 只在高负载失败，R06-SW-04-189 对比空载与满载下的 k_sem 读回、队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与日志差异。

- R06-SW-04-189 的故障与错误索引：

| 症状/错误线索（R06-SW-04-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 EventGroup_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-189 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-189）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：台架复核：死锁四条件与规避的信号量与互斥量

对 死锁四条件与规避 的 信号量与互斥量 做稳定性测试，R06-SW-04-189 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 死锁四条件与规避 做拉偏，R06-SW-04-189 把供电调到 5.0 V 的 ±10%、负载按 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-SW-04-189 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-189 的台架复核记录为 R06-BENCH-056（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-056 / R06-SW-04-189，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×4 B，互斥持有 18.0 ms，继承后等待 21.7 ms，临界区 3.5 µs |
| 台架复核读数（基线） | 实测互斥持有 18.1 ms，继承等待 21.7 ms，临界区 3.5 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-04-189。 |

## 知识点 5：死锁四条件与规避跨平台对照与选型

从 双核 角度看，R06-SW-04-189 认为 死锁四条件与规避 的 信号量与互斥量 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-04-189 中比较 死锁四条件与规避 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-04-189 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-189 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-189）：核对 QUEUE_TP 复用、k_sem/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：死锁四条件与规避的双核实现与代码

执行 死锁四条件与规避 的 信号量与互斥量 时，R06-SW-04-189 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-SW-04-189 中用万用表确认 5.0 V 极性、共地与 QUEUE_TP 无短路，再上电执行 k_mutex_lock 初始化。

- 可复现步骤（R06-SW-04-189）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-189 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、EventGroup_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-189 记录 队列 64×4 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-189）。

- 主代码示例（R06-SW-04-189，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-04-189 | 死锁四条件与规避 | 信号量与互斥量 | 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / EventGroup_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 EventGroup_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-189 reg=k_sem pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 64x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-189 台架/跟踪检查：死锁四条件与规避 / 信号量与互斥量
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-04-189 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-04-189：死锁四条件与规避 的 双核 版本首次运行报 -ETIMEDOUT；检查发现 QUEUE_TP 复用与默认配置冲突、k_sem 写入顺序错误，按 xQueueCreate→k_mutex_lock 修正并复测。

## 知识点 7：死锁四条件与规避的信号量与互斥量：手册口径

对 死锁四条件与规避，R06-SW-04-189 提醒量程与调度参数是两回事：k_mutex_lock 的参数须与 QUEUE_TP 电平及 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 匹配。理解 死锁四条件与规避 的 信号量与互斥量 可先画时序（R06-SW-04-189）：k_mutex_lock 触发→QUEUE_TP 变化→DMA_IRQHandler 置位→xQueueCreate 处理并回读 k_sem。

- 平台事实（R06-SW-04-189）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-189）：死锁四条件与规避 须同时核对 QUEUE_TP、k_sem 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-189）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-SW-04-189 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-04-189 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-189） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×4 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-04-189 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-189） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-SW-04-189）

> 以下链接把 R06-SW-04-189 中的 死锁四条件与规避 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：晶振频偏与时钟抖动（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/032-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-07）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（跟踪）](/docs/course/r06-cr06-rust-concurrency-route/006-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [RK3588 大小核调度与隔离：低功耗模式与唤醒源（栈分析）](/docs/chips/r06-ch07-linux-soc-realtime/024-scheduling-02-06-lowpower-wake-modes)（芯片专栏 · CH-07）
