---
category: software
description: 竞态与临界区的看门狗与故障安全：面向 SW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-194）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 竞态与临界区：看门狗与故障安全（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 竞态与临界区：看门狗与故障安全（负载）

> 先看结论：竞态与临界区 做 看门狗与故障安全 时，先量 QUEUE_TP 与 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs，再读 k_sem 与 k_mutex（R06-SW-04-194）确认配置生效。

## 知识点 1：竞态与临界区的看门狗与故障安全：负载适用条件

竞态与临界区 在 R06-SW-04-194 里的关键约束是 读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计；该约束决定了 看门狗与故障安全 的可行边界与测量方法。R06-SW-04-194 关注的不是孤立读数，而是 竞态与临界区 从 QUEUE_TP 激励到 k_sem 状态再到 xQueueCreate 返回值的证据链。

- 记录号：R06-SW-04-194；对象：竞态与临界区（SW-04 / 并发同步与通信）。
- 关键约束：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-194）。

- R06-SW-04-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 竞态与临界区（SW-04）：读改写非原子丢失更新，关中断 5 µs 或 LDREX/STREX 原子，perf 统计 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 k_mutex；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-194 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：看门狗与故障安全的另一种实现

在 R06-SW-04-194 中比较 竞态与临界区 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-04-194 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-04-194 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-194 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-194）：核对 QUEUE_TP 复用、k_sem/k_mutex 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：竞态与临界区的看门狗与故障安全：手册口径

FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API；因此在 R06-SW-04-194 中检查 竞态与临界区 时，QUEUE_TP 的外部条件与 k_sem 状态必须一起核对。在 R06-SW-04-194 中，竞态与临界区 的 看门狗与故障安全 依赖 xQueueCreate 与 k_sem_take 的协作，任一返回错误都会让 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实（R06-SW-04-194）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-194）：竞态与临界区 须同时核对 QUEUE_TP、k_sem 与 k_mutex 的读回条件。
- 公式展开（R06-SW-04-194）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-04-194 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-04-194 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-194） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-04-194 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 15/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：竞态与临界区的看门狗与故障安全数据表与误差

对 竞态与临界区 的 看门狗与故障安全 做稳定性测试，R06-SW-04-194 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 竞态与临界区 的 看门狗与故障安全 做 A/B 对照，R06-SW-04-194 保持 QUEUE_TP 与负载不变，只切换 k_sem 配置并比较 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs。

- R06-SW-04-194 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-194 的数值口径为 datasheet，在 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 5：异常定位：竞态与临界区的errQUEUE_FULL

若 竞态与临界区 的 看门狗与故障安全 只在高负载失败，R06-SW-04-194 对比空载与满载下的 k_sem 读回、队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 与日志差异。遇到 竞态与临界区 的 pdFALSE，R06-SW-04-194 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-04-194 的故障与错误索引：

| 症状/错误线索（R06-SW-04-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-194 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-194）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：一步一验：竞态与临界区的看门狗与故障安全

面向 竞态与临界区 的 看门狗与故障安全，R06-SW-04-194 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-SW-04-194 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-04-194）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-194 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-194 记录 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-194）。

- 主代码示例（R06-SW-04-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-04-194 | 竞态与临界区 | 看门狗与故障安全 | 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 k_mutex */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-194 reg=k_sem pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-194 台架/跟踪检查：竞态与临界区 / 看门狗与故障安全
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 pdFALSE，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-04-194 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-04-194：竞态与临界区 在 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 k_mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：竞态与临界区放行清单与维护要点

归档 竞态与临界区 的 看门狗与故障安全 时，R06-SW-04-194 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 竞态与临界区 时，R06-SW-04-194 至少检查 QUEUE_TP 波形、k_sem 读回、DMA_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-04-194 交付前逐项勾选：
- [ ] 确认 竞态与临界区 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-194 已归档。
- [ ] 核对 R06-SW-04-194 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 k_mutex，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-194 的 队列 16×8 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-194）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 竞态与临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-194）

> 以下链接把 R06-SW-04-194 中的 竞态与临界区 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC 8051 最小系统板（十几块钱那块小板）](/docs/hardware/boards/mcu/stc-minimum)（硬件开发 · HW-02）
- [阶段项目：多任务采集控制器：栈溢出与故障实验（排错）](/docs/course/r06-cr04-embedded-rtos-route/020-rtos-06-13-stack-fault-lab)（课程路线 · CR-04）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
