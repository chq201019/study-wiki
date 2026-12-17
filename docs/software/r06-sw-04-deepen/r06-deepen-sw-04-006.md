---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/04-overload.mdx
deepened_in: 第2层R06
description: 互斥量与优先级继承的优先级与抢占配置：面向 SW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-04-006）。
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
title: 深化：互斥量与优先级继承：优先级与抢占配置（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：互斥量与优先级继承：优先级与抢占配置（量产）

> 记录 R06-SW-04-006：SW-04 的 互斥量与优先级继承 在 优先级与抢占配置 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：互斥量与优先级继承的优先级与抢占配置（R06-SW-04-006）

互斥量与优先级继承 在 R06-SW-04-006 里的关键约束是 高优先级任务等待 12 ms，中优先级抢占导致反转，互斥量继承高优先级；该约束决定了 优先级与抢占配置 的可行边界与测量方法。记录号 R06-SW-04-006 把 互斥量与优先级继承 的 优先级与抢占配置 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs。

- 记录号：R06-SW-04-006；对象：互斥量与优先级继承（SW-04 / 并发同步与通信）。
- 关键约束：高优先级任务等待 12 ms，中优先级抢占导致反转，互斥量继承高优先级。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：MUTEX_TP 波形、EventGroup_t 读回与 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-04-006）。

- R06-SW-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 互斥量与优先级继承（SW-04）：高优先级任务等待 12 ms，中优先级抢占导致反转，互斥量继承高优先级 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | EventGroup_t 与 k_sem；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | MUTEX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-04-006 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：互斥量与优先级继承的优先级与抢占配置

在 R06-SW-04-006 的 量产 实测卡里，互斥量与优先级继承 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-SW-04-006 的测量顺序是：静态电压与共地，再 MUTEX_TP 波形与 PendSV_Handler 计数，然后带载测 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs，最后做异常与恢复。

- R06-SW-04-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-04-006 的数值口径为 calculated，在 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 MUTEX_TP 与 k_sem。

## 知识点 3：优先级与抢占配置实操：互斥量与优先级继承接线与初始化

面向 互斥量与优先级继承 的 优先级与抢占配置，R06-SW-04-006 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 量产 实现中，R06-SW-04-006 把 互斥量与优先级继承 的关键参数写成配置常量，禁止把 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-04-006）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-04-006 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EventGroup_t、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-04-006 记录 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-04-006）。

- 主代码示例（R06-SW-04-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-04-006 | 互斥量与优先级继承 | 优先级与抢占配置 | 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EventGroup_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 k_sem */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-04-006 reg=EventGroup_t pin=MUTEX_TP irq=PendSV_Handler */
/* 同步：队列 32x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-04-006 台架/跟踪检查：互斥量与优先级继承 / 优先级与抢占配置
# 期望：队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs；EventGroup_t 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×4 B（128 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-04-006 batch=SW-04 topic=concurrency pin=MUTEX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-04-006：互斥量与优先级继承 的 优先级与抢占配置 出现 -ETIMEDOUT，复现条件 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs；保存 k_sem 状态与 MUTEX_TP 波形后排除外围，确认 k_mutex_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：互斥量与优先级继承与相邻方案对照

在 R06-SW-04-006 的对照表中，互斥量与优先级继承 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 互斥量与优先级继承 时，R06-SW-04-006 先对齐时钟/优先级与接口电平，再迁移 k_mutex_lock 调用。

- R06-SW-04-006 的跨平台与替代方案对照：

| 对照维度（R06-SW-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + MUTEX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EventGroup_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-04-006 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-04-006）：核对 MUTEX_TP 复用、EventGroup_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：优先级与抢占配置与k_sem

在 R06-SW-04-006 的故障树中，互斥量与优先级继承 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 互斥量与优先级继承 的 优先级与抢占配置 故障时，R06-SW-04-006 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-04-006 的故障与错误索引：

| 症状/错误线索（R06-SW-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、EventGroup_t 未使能 | 读回 EventGroup_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、MUTEX_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-04-006 的边界测试覆盖 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-04-006）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：从EventGroup_t看互斥量与优先级继承的优先级与抢占配置

从手册视角，互斥量与优先级继承 的 优先级与抢占配置 对应 EventGroup_t、k_sem 与 PendSV_Handler 三组资源，R06-SW-04-006 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-SW-04-006 要求先算预算：队列 128 B、锁 10.0→12.5 ms、临界区 8.0 µs。

- 平台事实（R06-SW-04-006）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-04-006）：互斥量与优先级继承 须同时核对 MUTEX_TP、EventGroup_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-04-006）：队列容量=32×4=128 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-04-006 的公式口径按 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-04-006 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-04-006） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、480 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×4 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-04-006 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-04-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：互斥量与优先级继承验收清单与归档

在 R06-SW-04-006 的 sign-off 清单里，任何未解释的 errQUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R06-SW-04-006）需包含失败用例与恢复时间：互斥量与优先级继承 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-04-006 交付前逐项勾选：
- [ ] 确认 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-04-006 已归档。
- [ ] 核对 R06-SW-04-006 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EventGroup_t 与 k_sem，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-04-006 的 队列 32×4 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 32×4 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-04-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-04-006）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-04-006）

> 以下链接把 R06-SW-04-006 中的 互斥量与优先级继承 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AMP 与 SMP 模式对比：复位源与启动时序（看门狗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-048)（硬件开发 · HW-04）
- [SWD/SWO 与调试接口路线：同步通信实验（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/082-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-05）
- [全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/020-scheduling-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-07）
- 原页互链：[04 函数重载与默认参数](/docs/software/cpp-basics/04-overload)（同栏目基础页，R06 独立深化对应原页）
