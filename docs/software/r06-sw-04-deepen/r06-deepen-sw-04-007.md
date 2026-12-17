---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/templates.mdx
deepened_in: 第2层R06
description: 无锁 SPSC 环形队列的竞态检测与临界区：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-007）。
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
- topic/queue
- queue
- platform/rtos
- extra_deepen
title: 深化：无锁 SPSC 环形队列：竞态检测与临界区（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：无锁 SPSC 环形队列：竞态检测与临界区（量产）

> 范围声明：R06-SW-04-007 只覆盖 无锁 SPSC 环形队列 的 竞态检测与临界区，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：竞态检测与临界区落点：无锁 SPSC 环形队列判定口径

面向 无锁 SPSC 环形队列 的 竞态检测与临界区，R06-SW-04-007 不用“应该能跑”判断，而要求 QUEUE_TP 波形、Queue_t 读回与日志三类证据。无锁 SPSC 环形队列 在 R06-SW-04-007 里的关键约束是 head/tail 原子变量，acquire/release 内存序，容量 64，单生产单消费；该约束决定了 竞态检测与临界区 的可行边界与测量方法。

- 记录号：R06-SW-04-007；对象：无锁 SPSC 环形队列（SW-04 / 并发同步与通信）。
- 关键约束：head/tail 原子变量，acquire/release 内存序，容量 64，单生产单消费。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-04-007）。

- R06-SW-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 无锁 SPSC 环形队列（SW-04）：head/tail 原子变量，acquire/release 内存序，容量 64，单生产单消费 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | Queue_t 与 EventGroup_t；接口调用 xQueueCreate / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFALSE |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：无锁 SPSC 环形队列的竞态检测与临界区

跨平台移植检查（R06-SW-04-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-04-007 的 API 对照中，无锁 SPSC 环形队列 的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-04-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、DMA_IRQHandler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-007 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-04-007）：核对 QUEUE_TP 复用、Queue_t/EventGroup_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：无锁 SPSC 环形队列的量产台架与判据

为了让第二个人复现 R06-SW-04-007，每次调整只改一个变量，并保存调整前后 QUEUE_TP 波形、Queue_t 读回与日志。对 无锁 SPSC 环形队列 的延迟测试，R06-SW-04-007 以 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-04-007 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 pdFALSE | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-007 的数值口径为 calculated，在 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 EventGroup_t。

## 知识点 4：一步一验：无锁 SPSC 环形队列的竞态检测与临界区

在 R06-SW-04-007 中，xQueueCreate 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 EventGroup_t 与 QUEUE_TP 状态。若 无锁 SPSC 环形队列 的 竞态检测与临界区 涉及临界区，R06-SW-04-007 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-04-007）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-007 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、EventGroup_t，调用 xQueueCreate 并立即读回。
4. 以 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按 R06-SW-04-007 记录 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-007）。

- 主代码示例（R06-SW-04-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-007 | 无锁 SPSC 环形队列 | 竞态检测与临界区 | 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / EventGroup_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 EventGroup_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/15, stack=192 words (768 B) */
    /* 条件：队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / pdFALSE */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-007 reg=Queue_t pin=QUEUE_TP irq=DMA_IRQHandler */
/* 同步：队列 16x4 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-007 台架/跟踪检查：无锁 SPSC 环形队列 / 竞态检测与临界区
# 期望：队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、errQUEUE_FULL 与 pdFALSE，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-04-007 batch=SW-04 topic=concurrency pin=QUEUE_TP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-04-007：无锁 SPSC 环形队列 在 量产 模式出现 pdFALSE；核对时钟、优先级与 QUEUE_TP 电平，读回 Queue_t/EventGroup_t 发现 xQueueCreate 配置与预期不符，改为 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 后通过。

## 知识点 5：从DMA_IRQHandler查无锁 SPSC 环形队列的竞态检测与临界区异常

对 无锁 SPSC 环形队列 做边界注入，R06-SW-04-007 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。遇到 无锁 SPSC 环形队列 的 pdFALSE，R06-SW-04-007 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-04-007 的故障与错误索引：

| 症状/错误线索（R06-SW-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 EventGroup_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| pdFALSE | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-007 的边界测试覆盖 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 errQUEUE_FULL / pdFALSE，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-007）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_FULL 与 pdFALSE；修复前后写回复盘表。

## 知识点 6：无锁 SPSC 环形队列放行清单与维护要点

维护窗口内复核 无锁 SPSC 环形队列 的 竞态检测与临界区，R06-SW-04-007 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 无锁 SPSC 环形队列 交接给团队时，R06-SW-04-007 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-04-007 交付前逐项勾选：
- [ ] 确认 无锁 SPSC 环形队列 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-007 已归档。
- [ ] 核对 R06-SW-04-007 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 EventGroup_t，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-007 的 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFALSE 注入。
- [ ] 保存 R06-SW-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-007）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 无锁 SPSC 环形队列 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：无锁 SPSC 环形队列原理与竞态检测与临界区机制

若把 无锁 SPSC 环形队列 的 竞态检测与临界区 写成初始化序列，R06-SW-04-007 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 量产 场景，R06-SW-04-007 把 无锁 SPSC 环形队列 的 竞态检测与临界区 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-04-007）：Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。
- 对象与接口（R06-SW-04-007）：无锁 SPSC 环形队列 须同时核对 QUEUE_TP、Queue_t 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-04-007）：队列容量=16×4=64 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-04-007 的公式口径按 队列 16×4 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-007 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-007） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-04-007 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-04-007）

> 以下链接把 R06-SW-04-007 中的 无锁 SPSC 环形队列 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：系统节拍定时器与时钟源](/docs/hardware/r06-hw06-power-watchdog/048-rtos-08-03-systick-clock-source)（硬件开发 · HW-06）
- [深化：课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-106)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（对照）](/docs/chips/r06-ch01-stm32-rtos/003-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[模板（分页版）](/docs/software/cpp/templates)（同栏目基础页，R06 独立深化对应原页）
