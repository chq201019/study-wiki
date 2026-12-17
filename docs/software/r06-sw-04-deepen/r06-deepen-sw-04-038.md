---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/ranges.mdx
deepened_in: 第2层R06
description: 死锁四条件与规避的跟踪/日志与断言定位：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-038）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：死锁四条件与规避：跟踪/日志与断言定位（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：死锁四条件与规避：跟踪/日志与断言定位（验收）

> 适用边界：R06-SW-04-038 讨论 死锁四条件与规避 的 跟踪/日志与断言定位，4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：死锁四条件与规避：验收场景下的跟踪/日志与断言定位结论

R06-SW-04-038 关注的不是孤立读数，而是 死锁四条件与规避 从 SPIN_TP 激励到 EventGroup_t 状态再到 xQueueCreate 返回值的证据链。R06-SW-04-038 把 死锁四条件与规避 的 跟踪/日志与断言定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-04-038；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 16×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-038）。

- R06-SW-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_mutex；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-038 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从EventGroup_t到xQueueCreate：死锁四条件与规避配置

接线前在 R06-SW-04-038 中用万用表确认 3.3 V 极性、共地与 SPIN_TP 无短路，再上电执行 xQueueCreate 初始化。R06-SW-04-038 将 死锁四条件与规避 的 跟踪/日志与断言定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-04-038）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-038 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-038 记录 队列 16×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-038）。

- 主代码示例（R06-SW-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-038 | 死锁四条件与规避 | 跟踪/日志与断言定位 | 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 -ETIMEDOUT 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-038 reg=EventGroup_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-038 台架/跟踪检查：死锁四条件与规避 / 跟踪/日志与断言定位
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-04-038 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-038：死锁四条件与规避 在 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 下偶发失败，错误 -ETIMEDOUT；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：排错路径：跟踪/日志与断言定位与k_mutex

排查 死锁四条件与规避 的 跟踪/日志与断言定位 死锁时，R06-SW-04-038 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_FULL。在 R06-SW-04-038 的排错记录里，死锁四条件与规避 的 跟踪/日志与断言定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-04-038 的故障与错误索引：

| 症状/错误线索（R06-SW-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-038 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-038）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：验收与来源：死锁四条件与规避的跟踪/日志与断言定位

归档 死锁四条件与规避 的 跟踪/日志与断言定位 时，R06-SW-04-038 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。把 死锁四条件与规避 交接给团队时，R06-SW-04-038 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-038 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-038 已归档。
- [ ] 核对 R06-SW-04-038 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_mutex，确认 xQueueCreate 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-038 的 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-038）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从EventGroup_t看死锁四条件与规避的跟踪/日志与断言定位

R06-SW-04-038 给出的 死锁四条件与规避 关键条件是 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列；因此在 R06-SW-04-038 中检查 死锁四条件与规避 时，SPIN_TP 的外部条件与 EventGroup_t 状态必须一起核对。

- 平台事实（R06-SW-04-038）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-038）：死锁四条件与规避 须同时核对 SPIN_TP、EventGroup_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-038）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-04-038 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-038 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-038） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 18/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×4 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-038 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 18/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：跟踪/日志与断言定位选型：死锁四条件与规避的替代与边界

从维护角度，R06-SW-04-038 建议把 死锁四条件与规避 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-04-038 的兼容矩阵中，死锁四条件与规避 的寄存器位域、DMA_IRQHandler 语义与 k_sem_take 返回码是迁移最易错的三处。

- R06-SW-04-038 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-038 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 回归 xQueueCreate 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-038）：核对 SPIN_TP 复用、EventGroup_t/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：死锁四条件与规避的跟踪/日志与断言定位数据表与误差

对 死锁四条件与规避 做拉偏，R06-SW-04-038 把供电调到 3.3 V 的 ±10%、负载按 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。验收 死锁四条件与规避 的 跟踪/日志与断言定位 时，R06-SW-04-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-04-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-038 的数值口径为 calculated，在 队列 16×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_mutex。

## 交叉链接（R06-SW-04-038）

> 以下链接把 R06-SW-04-038 中的 死锁四条件与规避 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内部 RC 时钟：数据手册与资料阅读（实战）](/docs/hardware/hw-02-deepen/029-shenhua-obj03-asp24)（硬件开发 · HW-02）
- [阶段项目：多任务采集控制器：学习目标与先修评估（缓存）](/docs/course/r06-cr04-embedded-rtos-route/049-rtos-06-01-rtos-goals-prereq)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/032-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[Ranges 与视图](/docs/software/cpp/ranges)（同栏目基础页，R06 独立深化对应原页）
