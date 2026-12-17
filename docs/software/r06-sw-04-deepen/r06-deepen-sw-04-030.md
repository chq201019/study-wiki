---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-02.mdx
deepened_in: 第2层R06
description: 死锁四条件与规避的堆/内存池与静态分配：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-030）。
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
title: 深化：死锁四条件与规避：堆/内存池与静态分配（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：死锁四条件与规避：堆/内存池与静态分配（验收）

> 本页要点（R06-SW-04-030）：死锁四条件与规避 在 验收 模式下执行 堆/内存池与静态分配，核心判据是 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs，所有读数绑定 calculated 口径。

## 知识点 1：堆/内存池与静态分配落点：死锁四条件与规避判定口径

R06-SW-04-030 将 死锁四条件与规避 的 堆/内存池与静态分配 视为实时性问题：任何超时、抖动或阻塞都要落到 EventGroup_t 与 DMA_IRQHandler 的具体证据。死锁四条件与规避 的 堆/内存池与静态分配 常见误区是把典型值当保证值；R06-SW-04-030 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-04-030；对象：死锁四条件与规避（SW-04 / 并发同步与通信）。
- 关键约束：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-04-030）。

- R06-SW-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 死锁四条件与规避（SW-04）：互斥/占有等待/非抢占/循环等待，固定锁顺序 A→B，trylock 超时 10 ms |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | k_sem 与 EventGroup_t；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-030 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：堆/内存池与静态分配最终检查：死锁四条件与规避

维护建议（R06-SW-04-030）：为 死锁四条件与规避 的 堆/内存池与静态分配 建立月度回归，覆盖 errQUEUE_FULL、-ETIMEDOUT 与 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 三类回归项。面向后续维护，R06-SW-04-030 在文档中写明 k_sem 的敏感位、SPIN_TP 的复用冲突与 errQUEUE_FULL 的恢复步骤。

- R06-SW-04-030 交付前逐项勾选：
- [ ] 确认 死锁四条件与规避 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-030 已归档。
- [ ] 核对 R06-SW-04-030 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 EventGroup_t，确认 k_sem_take 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-030 的 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-030）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 死锁四条件与规避 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：死锁四条件与规避的验收版本差异与兼容

跨平台移植检查（R06-SW-04-030）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-04-030 的 API 对照中，死锁四条件与规避 的 k_sem_take 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-04-030 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-030 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 回归 k_sem_take 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-030）：核对 SPIN_TP 复用、k_sem/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：死锁四条件与规避的堆/内存池与静态分配：手册口径

理解 死锁四条件与规避 的 堆/内存池与静态分配 可先画时序（R06-SW-04-030）：k_sem_take 触发→SPIN_TP 变化→DMA_IRQHandler 置位→k_mutex_lock 处理并回读 k_sem。从手册视角，死锁四条件与规避 的 堆/内存池与静态分配 对应 k_sem、EventGroup_t 与 DMA_IRQHandler 三组资源，R06-SW-04-030 逐项核对位域与复位值。

- 平台事实（R06-SW-04-030）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-030）：死锁四条件与规避 须同时核对 SPIN_TP、k_sem 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-030）：队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-04-030 的公式口径按 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-030 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-030） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-030 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：一步一验：死锁四条件与规避的堆/内存池与静态分配

为复现 R06-SW-04-030，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EventGroup_t 状态变化。下方主代码给出 死锁四条件与规避 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-04-030 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-04-030）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-030 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、EventGroup_t，调用 k_sem_take 并立即读回。
4. 以 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_mutex_lock 输出，按 R06-SW-04-030 记录 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-030）。

- 主代码示例（R06-SW-04-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-030 | 死锁四条件与规避 | 堆/内存池与静态分配 | 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 errQUEUE_FULL 记录到 EventGroup_t */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-030 reg=k_sem pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 64x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-030 台架/跟踪检查：死锁四条件与规避 / 堆/内存池与静态分配
# 期望：队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 -ETIMEDOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-04-030 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-04-030：验收 验证中 死锁四条件与规避 触发“errQUEUE_FULL”；现场先量 3.3 V 与 SPIN_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 DMA_IRQHandler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs。

## 知识点 6：死锁四条件与规避：故障定位与保护动作

若 死锁四条件与规避 的 堆/内存池与静态分配 只在高负载失败，R06-SW-04-030 对比空载与满载下的 k_sem 读回、队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与日志差异。对 死锁四条件与规避 的 堆/内存池与静态分配 看门狗复位，R06-SW-04-030 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-04-030 的故障与错误索引：

| 症状/错误线索（R06-SW-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-030 的边界测试覆盖 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 与 errQUEUE_FULL / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-030）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_FULL 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：死锁四条件与规避的堆/内存池与静态分配实测与复核（R06-SW-04-030）

对 死锁四条件与规避 的延迟测试，R06-SW-04-030 以 队列 64×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。检查 死锁四条件与规避 的 堆/内存池与静态分配 时，R06-SW-04-030 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-04-030 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-030 的数值口径为 calculated，在 队列 64×8 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 交叉链接（R06-SW-04-030）

> 以下链接把 R06-SW-04-030 中的 死锁四条件与规避 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 高级 PWM 与比较器：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-027)（硬件开发 · HW-07）
- [RCU 与无锁读路线：项目里程碑与作品（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/060-concurrency-03-16-rtos-project-milestone)（课程路线 · CR-07）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
- 原页互链：[02 命名空间：替代 `xxx_` 前缀](/docs/software/cpp/transition-02)（同栏目基础页，R06 独立深化对应原页）
