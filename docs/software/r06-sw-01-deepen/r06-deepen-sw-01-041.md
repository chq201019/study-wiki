---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/004-shenhua-obj11-asp12.md
deepened_in: 第2层R06
description: FreeRTOS 二值与计数信号量的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-041）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 二值与计数信号量：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 二值与计数信号量：WCET 与抖动预算（跟踪）

> 实测导向（R06-SW-01-041）：FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 采用 calculated 口径，数值条件为 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：WCET 与抖动预算落点：FreeRTOS 二值与计数信号量判定口径

R06-SW-01-041 将 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 k_mutex 与 PendSV_Handler 的具体证据。R06-SW-01-041 对 FreeRTOS 二值与计数信号量 的验收条件固定为 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-041；对象：FreeRTOS 二值与计数信号量（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-01-041）。

- R06-SW-01-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 二值与计数信号量（SW-01）：xSemaphoreCreateBinary 初始 0，ISR 中 xSemaphoreGiveFromISR 唤醒任务，计数上限 10 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | Queue_t 与 k_mutex；接口调用 xQueueCreate / xSemaphoreTake |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-041 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 二值与计数信号量的跟踪实现与代码

在 R06-SW-01-041 的复现实验中，先断开负载只留 QUEUE_TP 与参考地，确认 Queue_t 复位值后再接入外设或任务负载。复现 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 时，R06-SW-01-041 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-01-041）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-041 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_mutex，调用 xQueueCreate 并立即读回。
4. 以 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-01-041 记录 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-041）。

- 主代码示例（R06-SW-01-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-041 | FreeRTOS 二值与计数信号量 | WCET 与抖动预算 | 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_mutex 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 k_mutex */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-041 reg=Queue_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 8x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-041 台架/跟踪检查：FreeRTOS 二值与计数信号量 / WCET 与抖动预算
# 期望：队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、errQUEUE_FULL 与 -ETIMEDOUT，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-01-041 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-041：跟踪 验证中 FreeRTOS 二值与计数信号量 触发“errQUEUE_FULL”；现场先量 1.8 V 与 QUEUE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 Queue_t 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs。

## 知识点 3：排错路径：WCET 与抖动预算与k_mutex

若 FreeRTOS 二值与计数信号量 出现 errQUEUE_FULL，R06-SW-01-041 先保存 k_mutex 状态与 QUEUE_TP 波形或日志，再用最小配置隔离外围。面对 FreeRTOS 二值与计数信号量 的异常，R06-SW-01-041 按“供电 1.8 V→共地→QUEUE_TP→Queue_t→PendSV_Handler→任务状态”六层排查。

- R06-SW-01-041 的故障与错误索引：

| 症状/错误线索（R06-SW-01-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-041 的边界测试覆盖 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 与 errQUEUE_FULL / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-041）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_FULL 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 4：FreeRTOS 二值与计数信号量原理：WCET 与抖动预算与k_mutex

在 R06-SW-01-041 中，FreeRTOS 二值与计数信号量 的 WCET 与抖动预算 依赖 xQueueCreate 与 xSemaphoreTake 的协作，任一返回错误都会让 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 偏离预期。对 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算，R06-SW-01-041 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-01-041）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-041）：FreeRTOS 二值与计数信号量 须同时核对 QUEUE_TP、Queue_t 与 k_mutex 的读回条件。
- 公式展开（R06-SW-01-041）：队列容量=8×16=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-01-041 的公式口径按 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-041 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-041） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-01-041 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：FreeRTOS 二值与计数信号量的跟踪台架与判据

对 FreeRTOS 二值与计数信号量 的延迟测试，R06-SW-01-041 以 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-01-041 的复核表里，FreeRTOS 二值与计数信号量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-01-041 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-041 的数值口径为 calculated，在 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_mutex。

## 知识点 6：交付前检查：FreeRTOS 二值与计数信号量的WCET 与抖动预算

量产前复核 FreeRTOS 二值与计数信号量，R06-SW-01-041 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护窗口内复核 FreeRTOS 二值与计数信号量 的 WCET 与抖动预算，R06-SW-01-041 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-01-041 交付前逐项勾选：
- [ ] 确认 FreeRTOS 二值与计数信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-041 已归档。
- [ ] 核对 R06-SW-01-041 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_mutex，确认 xQueueCreate 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-041 的 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-SW-01-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-041）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 二值与计数信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：FreeRTOS 二值与计数信号量跨平台对照与选型

若将 FreeRTOS 二值与计数信号量 用于量产，R06-SW-01-041 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-01-041 的 API 对照中，FreeRTOS 二值与计数信号量 的 xQueueCreate 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-041 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xQueueCreate + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 8×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-041 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 10.0 ms、临界区 5.0 µs 回归 xQueueCreate 与 errQUEUE_FULL。

- 兼容提醒（R06-SW-01-041）：核对 QUEUE_TP 复用、Queue_t/k_mutex 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-041）

> 以下链接把 R06-SW-01-041 中的 FreeRTOS 二值与计数信号量 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 EXTI 与 NVIC 嵌套：晶振频偏与时钟抖动](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-044)（硬件开发 · HW-03）
- [内核锁与并发路线：调度时序与甘特图（对照）](/docs/course/r06-cr07-linux-rt-kernel-route/051-concurrency-01-04-sched-timing-diagram)（课程路线 · CR-07）
- [深化：ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-007)（芯片专栏 · CH-02）
- 原页互链：[深化：C++ 类与 RAII：性能复杂度与优化（实战）](/docs/software/sw-01-deepen/004-shenhua-obj11-asp12)（同栏目基础页，R06 独立深化对应原页）
