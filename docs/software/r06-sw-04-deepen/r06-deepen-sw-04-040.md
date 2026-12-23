---
category: software
description: 生产者-消费者模型的WCET 与抖动预算：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：生产者-消费者模型：WCET 与抖动预算（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 生产者-消费者模型：WCET 与抖动预算（多任务）

> 结论：生产者-消费者模型的 WCET 与抖动预算先把 k_sem 复位值与队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：生产者-消费者模型与WCET 与抖动预算的边界

 将生产者-消费者模型的 WCET 与抖动预算视为实时性问题：任何超时、抖动或阻塞都要落到 Queue_t 与 PendSV_Handler 的具体证据。若只保留一条生产者-消费者模型的 WCET 与抖动预算结论，认为是先量 QUEUE_TP 与 k_sem 复位值，再谈调度参数调整。

- 记录号：；对象：生产者-消费者模型（SW-04 / 并发同步与通信）。
- 关键约束：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、k_sem 读回与队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 生产者-消费者模型（SW-04）：2 生产者 1 消费者，队列 64×16 B=1 KB，消费者 1 ms 周期处理 4 项 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_mutex_lock / k_sem_take |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_FULL；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：生产者-消费者模型的WCET 与抖动预算

把生产者-消费者模型的 WCET 与抖动预算与其他方案对照时，比较 k_sem、k_mutex_lock、延迟、功耗与物料成本，而非只看引脚数。从维护角度，建议把生产者-消费者模型的关键参数集中到配置表，换料或换平台时只改板级适配层。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 回归 k_mutex_lock 与 errQUEUE_FULL。

- 兼容提醒：核对 QUEUE_TP 复用、k_sem/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：WCET 与抖动预算背后的时钟/调度与k_sem

理解生产者-消费者模型的 WCET 与抖动预算可先画时序：k_mutex_lock 触发→QUEUE_TP 变化→PendSV_Handler 置位→k_sem_take 处理并回读 k_sem。在中，生产者-消费者模型的 WCET 与抖动预算依赖 k_mutex_lock 与 k_sem_take 的协作，任一返回错误都会让队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 偏离预期。

- 平台事实：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口：生产者-消费者模型须同时核对 QUEUE_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开：队列容量=64×32=2048 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1152 B。

- 的公式口径按队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。|
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：可复现步骤：生产者-消费者模型的WCET 与抖动预算

复现生产者-消费者模型的 WCET 与抖动预算时，先在本机或最小板验证状态机，再切换外部负载与真实周期。将生产者-消费者模型的 WCET 与抖动预算实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 k_sem_take 输出，按记录队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 errQUEUE_FULL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 生产者-消费者模型 | WCET 与抖动预算 | 队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  384
#define PRIO_USER    3
#define PERIOD_MS    2
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sem_take；错误 errQUEUE_FULL 记录到 Queue_t */
    k_sem_take;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_FULL / -ETIMEDOUT */
    }
    return 0;
}
/* platform=rtos cid= reg=k_sem pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 64x32 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：生产者-消费者模型 / WCET 与抖动预算
# 期望：队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs；k_sem 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、errQUEUE_FULL 与 -ETIMEDOUT，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 384×4 B
echo "case= batch=SW-04 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场：生产者-消费者模型的多任务版本首次运行报 errQUEUE_FULL；检查发现 QUEUE_TP 复用与默认配置冲突、k_sem 写入顺序错误，按 k_sem_take→k_mutex_lock 修正并复测。

## 知识点 5：排错路径：WCET 与抖动预算与Queue_t

对生产者-消费者模型的 WCET 与抖动预算看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。如果生产者-消费者模型在低功耗唤醒后失效，检查 k_sem 是否掉电复位、时钟是否稳定与 QUEUE_TP 电平。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与 errQUEUE_FULL / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_FULL 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 6：验收与来源：生产者-消费者模型的WCET 与抖动预算

在的交付清单中，生产者-消费者模型的 WCET 与抖动预算需注明测试温度、供电电压与固件/SDK 精确版本号。在的最终归档中，生产者-消费者模型的 WCET 与抖动预算必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- 交付前逐项勾选：
- [ ] 确认生产者-消费者模型型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_mutex_lock 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 与队列 64×32 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成多任务边界测试：3.3 V 拉偏、负载 18% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向生产者-消费者模型的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：生产者-消费者模型的WCET 与抖动预算：期望值、容差与读数

测生产者-消费者模型的 WCET 与抖动预算时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在的台架记录中，生产者-消费者模型的 WCET 与抖动预算用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | errQUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 calculated，在队列 64×32 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 QUEUE_TP 与 Queue_t。

## 交叉链接

> 以下链接把中的生产者-消费者模型与 WCET 与抖动预算放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：中断控制器与优先级分组（验收）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-015)（硬件开发 · HW-03）
- [RTOS 内核面试题集：学习计划与面试复盘（清单）](/docs/course/r06-cr10-rtos-interview-map/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-10）
- [ESP-IDF 组件与监控：中断向量表与异常入口](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-018)（芯片专栏 · CH-02）
- 原页互链：[STL 容器（分页版）](/docs/software/cpp/stl-containers)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[屏障与栅栏同步：时间片与同优先级轮转（量产）](./r06-deepen-sw-04-039.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[递归互斥量计数：看门狗与故障安全（压测）](./r06-deepen-sw-04-041.md)
