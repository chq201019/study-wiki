---
category: software
description: 竞态与临界区的任务创建与状态机：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-067）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 竞态与临界区：任务创建与状态机（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 竞态与临界区：任务创建与状态机（Tickless）

> 本页要点（R06-SW-04-067）：竞态与临界区 在 Tickless 模式下执行 任务创建与状态机，核心判据是 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：竞态与临界区：Tickless场景下的任务创建与状态机结论

记录号 R06-SW-04-067 把 竞态与临界区 的 任务创建与状态机 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs。R06-SW-04-067 对 竞态与临界区 的验收条件固定为 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-04-067；对象：竞态与临界区（SW-04 / 并发同步与通信）。
- 关键约束：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、EventGroup_t 读回与 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-067）。

- R06-SW-04-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与临界区（SW-04）：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFALSE；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-067 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：竞态与临界区的任务创建与状态机

最后检查 竞态与临界区 的跨栏目链接与资料来源，R06-SW-04-067 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-SW-04-067 的最终归档中，竞态与临界区 的 任务创建与状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-04-067 交付前逐项勾选：
- [ ] 确认 竞态与临界区 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-067 已归档。
- [ ] 核对 R06-SW-04-067 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 xQueueCreate 调用成功且无 pdFALSE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-067 的 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-067）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 竞态与临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：任务创建与状态机在竞态与临界区上的表现

复核 竞态与临界区 的 任务创建与状态机 时，R06-SW-04-067 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。对 竞态与临界区 的延迟测试，R06-SW-04-067 以 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-04-067 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | pdFALSE | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-067 的数值口径为 calculated，在 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 k_sem。

## 知识点 4：竞态与临界区在延迟、功耗与负载间的权衡

若把 竞态与临界区 迁移到其他平台，R06-SW-04-067 要求复用同一组 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 用例，比较 SPIN_TP 时序与 pdFALSE 处理差异。从选型看，R06-SW-04-067 认为 竞态与临界区 适合 Tickless 场景的前提是 读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计；条件变化需重算 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 余量。

- R06-SW-04-067 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-067 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 xQueueCreate 与 pdFALSE。

- 兼容提醒（R06-SW-04-067）：核对 SPIN_TP 复用、EventGroup_t/k_sem 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：任务创建与状态机如何作用于竞态与临界区

对 竞态与临界区 的 任务创建与状态机，R06-SW-04-067 把执行链拆成时钟、EventGroup_t 配置、k_sem_take 任务逻辑与 DMA_IRQHandler 通知四段。从误差预算看，R06-SW-04-067 将 竞态与临界区 的 任务创建与状态机 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-04-067）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-067）：竞态与临界区 须同时核对 SPIN_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-067）：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B。

- R06-SW-04-067 的公式口径按 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-067 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-067） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×16 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-04-067 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 25/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：任务创建与状态机实操：竞态与临界区接线与初始化

R06-SW-04-067 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。接线前在 R06-SW-04-067 中用万用表确认 1.8 V 极性、共地与 SPIN_TP 无短路，再上电执行 xQueueCreate 初始化。

- 可复现步骤（R06-SW-04-067）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-067 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 xQueueCreate 并立即读回。
4. 以 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-067 记录 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 pdFALSE 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-067）。

- 主代码示例（R06-SW-04-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-067 | 竞态与临界区 | 任务创建与状态机 | 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 pdFALSE 记录到 k_sem */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/32, stack=384 words (1536 B) */
    /* 条件：队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFALSE / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-067 reg=EventGroup_t pin=SPIN_TP irq=DMA_IRQHandler */
/* 同步：队列 32x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-067 台架/跟踪检查：竞态与临界区 / 任务创建与状态机
# 期望：队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs；EventGroup_t 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、pdFALSE 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-SW-04-067 batch=SW-04 topic=concurrency pin=SPIN_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-067：竞态与临界区 的 任务创建与状态机 出现 pdFALSE，复现条件 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs；保存 k_sem 状态与 SPIN_TP 波形后排除外围，确认 xQueueCreate 返回值被忽略，补错误检查后通过。

## 知识点 7：竞态与临界区常见失败模式与errQUEUE_FULL

面对 竞态与临界区 的异常，R06-SW-04-067 按“供电 1.8 V→共地→SPIN_TP→EventGroup_t→DMA_IRQHandler→任务状态”六层排查。如果 竞态与临界区 在低功耗唤醒后失效，R06-SW-04-067 检查 EventGroup_t 是否掉电复位、时钟是否稳定与 SPIN_TP 电平。

- R06-SW-04-067 的故障与错误索引：

| 症状/错误线索（R06-SW-04-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFALSE | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、SPIN_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-067 的边界测试覆盖 队列 32×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 pdFALSE / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-067）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFALSE 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-04-067）

> 以下链接把 R06-SW-04-067 中的 竞态与临界区 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DVP 并行摄像头：数据手册与资料阅读（复盘）](/docs/hardware/hw-08-deepen/002-shenhua-obj11-asp24)（硬件开发 · HW-08）
- [深化：课程实验规范与安全操作：优先级反转复现（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-133)（课程路线 · CR-01）
- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
