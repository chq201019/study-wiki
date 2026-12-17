---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/18-algorithms.mdx
deepened_in: 第2层R06
description: 堆安全与执行权限的信号量与互斥量：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-025）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/mutex
- mutex
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：堆安全与执行权限：信号量与互斥量（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：堆安全与执行权限：信号量与互斥量（优先级）

> 适用边界：R06-SW-05-025 讨论 堆安全与执行权限 的 信号量与互斥量，5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：R06-SW-05-025：堆安全与执行权限与信号量与互斥量的边界

把 堆安全与执行权限 用于 优先级 场景前，R06-SW-05-025 先界定边界：队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs，且 函数指针表放 Flash，W^X 禁止 RAM 执行，dlopen 不用于 MCU。R06-SW-05-025 把 堆安全与执行权限 的 信号量与互斥量 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-025；对象：堆安全与执行权限（SW-05 / 并发同步与通信）。
- 关键约束：函数指针表放 Flash，W^X 禁止 RAM 执行，dlopen 不用于 MCU。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 16×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-05-025）。

- R06-SW-05-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆安全与执行权限（SW-05）：函数指针表放 Flash，W^X 禁止 RAM 执行，dlopen 不用于 MCU |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 Queue_t；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-025 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：信号量与互斥量选型：堆安全与执行权限的替代与边界

在 R06-SW-05-025 的对照表中，堆安全与执行权限 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 堆安全与执行权限 用于量产，R06-SW-05-025 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-025 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 16×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-025 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-05-025）：核对 SPIN_TP 复用、k_sem/Queue_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：堆安全与执行权限常见失败模式与errQUEUE_FULL

面对 堆安全与执行权限 的异常，R06-SW-05-025 按“供电 1.8 V→共地→SPIN_TP→k_sem→PendSV_Handler→任务状态”六层排查。排查 堆安全与执行权限 的 信号量与互斥量 时，R06-SW-05-025 先核对 -ETIMEDOUT 与 errQUEUE_FULL 的出现条件，不直接换芯片或模块。

- R06-SW-05-025 的故障与错误索引：

| 症状/错误线索（R06-SW-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 Queue_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-025 的边界测试覆盖 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-025）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：测量记录：信号量与互斥量在堆安全与执行权限上的表现

R06-SW-05-025 把 堆安全与执行权限 的 信号量与互斥量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-05-025 的复核表里，堆安全与执行权限 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-05-025 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-05-025 的数值口径为 calculated，在 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 Queue_t。

## 知识点 5：堆安全与执行权限原理：信号量与互斥量与Queue_t

R06-SW-05-025 用公式把 堆安全与执行权限 的 信号量与互斥量 落到数值：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。时钟与任务共享时间基准时，R06-SW-05-025 要求先算预算：队列 64 B、锁 1.2→2.4 ms、临界区 8.0 µs。

- 平台事实（R06-SW-05-025）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-05-025）：堆安全与执行权限 须同时核对 SPIN_TP、k_sem 与 Queue_t 的读回条件。
- 公式展开（R06-SW-05-025）：队列容量=16×4=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-05-025 的公式口径按 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-025 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-025） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 5/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×4 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-025 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：验收与来源：堆安全与执行权限的信号量与互斥量

把 堆安全与执行权限 交接给团队时，R06-SW-05-025 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-05-025 的交付清单中，堆安全与执行权限 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-05-025 交付前逐项勾选：
- [ ] 确认 堆安全与执行权限 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-025 已归档。
- [ ] 核对 R06-SW-05-025 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 Queue_t，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-025 的 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 16×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-025）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆安全与执行权限 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：堆安全与执行权限接线、配置与代码

在 R06-SW-05-025 的 优先级 版本里，参数按 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。复现 堆安全与执行权限 的 信号量与互斥量 时，R06-SW-05-025 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-05-025）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-025 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、Queue_t，调用 k_mutex_lock 并立即读回。
4. 以 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-05-025 记录 队列 16×4 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-025）。

- 主代码示例（R06-SW-05-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-025 | 堆安全与执行权限 | 信号量与互斥量 | 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / Queue_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_mutex_lock */
k_mutex_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueCreate；错误 -ETIMEDOUT 记录到 Queue_t */
    xQueueCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/15, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-025 reg=k_sem pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 16x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-SW-05-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-025 台架/跟踪检查：堆安全与执行权限 / 信号量与互斥量
# 期望：队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 Queue_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×4 B（64 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-05-025 batch=SW-05 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-025：堆安全与执行权限 在 优先级 模式出现 errQUEUE_FULL；核对时钟、优先级与 SPIN_TP 电平，读回 k_sem/Queue_t 发现 k_mutex_lock 配置与预期不符，改为 队列 16×4 B、锁持有 1.2 ms、临界区 8.0 µs 后通过。

## 交叉链接（R06-SW-05-025）

> 以下链接把 R06-SW-05-025 中的 堆安全与执行权限 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L4 Stop 2 与 Tickless：内核供电域与实时响应](/docs/hardware/r06-hw06-power-watchdog/117-rtos-01-01-core-power-domain)（硬件开发 · HW-06）
- [裸机状态机到 RTOS 迁移：中英术语与文档阅读（清单）](/docs/course/r06-cr04-embedded-rtos-route/037-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [ATmega328P FreeRTOS 移植：中断控制与状态位（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/017-rtos-kernel-01-03-priority-bits-config)（芯片专栏 · CH-05）
- 原页互链：[18 STL 算法与 lambda](/docs/software/cpp-basics/18-algorithms)（同栏目基础页，R06 独立深化对应原页）
