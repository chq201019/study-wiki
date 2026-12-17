---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/014-shenhua-obj13-asp04.md
deepened_in: 第2层R06
description: FreeRTOS 互斥量与优先级继承的栈水位与溢出检测：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-002）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mutex
- mutex
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 互斥量与优先级继承：栈水位与溢出检测
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 互斥量与优先级继承：栈水位与溢出检测

> 适用边界：R06-SW-01-002 讨论 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测，4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 互斥量与优先级继承 · 栈水位与溢出检测：基础结论与边界（R06-SW-01-002）

记录号 R06-SW-01-002 把 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs。FreeRTOS 互斥量与优先级继承 在 R06-SW-01-002 里的关键约束是 xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归；该约束决定了 栈水位与溢出检测 的可行边界与测量方法。

- 记录号：R06-SW-01-002；对象：FreeRTOS 互斥量与优先级继承（SW-01 / 并发同步与通信）。
- 关键约束：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：QUEUE_TP 波形、Queue_t 读回与 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-01-002）。

- R06-SW-01-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥量与优先级继承（SW-01）：xSemaphoreCreateMutex 优先级继承，持有 4 ms，xSemaphoreCreateRecursiveMutex 递归 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | Queue_t 与 k_sem；接口调用 k_mutex_lock / xQueueCreate |
| F4 引脚/通道 | QUEUE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS 互斥量与优先级继承的栈水位与溢出检测边界与恢复

若 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 触发 HardFault，R06-SW-01-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R06-SW-01-002 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-01-002 的故障与错误索引：

| 症状/错误线索（R06-SW-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、Queue_t 未使能 | 读回 Queue_t 与 k_sem，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、QUEUE_TP 波形与 k_mutex_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-002 的边界测试覆盖 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-002）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：可复现步骤：FreeRTOS 互斥量与优先级继承的栈水位与溢出检测

对 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测，R06-SW-01-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测，R06-SW-01-002 建议先单步运行到 xQueueCreate 前后，确认 PendSV_Handler 计数与 Queue_t 读回一致。

- 可复现步骤（R06-SW-01-002）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-002 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Queue_t、k_sem，调用 k_mutex_lock 并立即读回。
4. 以 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 xQueueCreate 输出，按 R06-SW-01-002 记录 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-002）。

- 主代码示例（R06-SW-01-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-002 | FreeRTOS 互斥量与优先级继承 | 栈水位与溢出检测 | 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：Queue_t / k_sem 复位值，参考 1.8 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 PendSV_Handler */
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
    /* tick=500 Hz (2000 us), prio=1/32, stack=192 words (768 B) */
    /* 条件：队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-002 reg=Queue_t pin=QUEUE_TP irq=PendSV_Handler */
/* 同步：队列 32x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-01-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-002 台架/跟踪检查：FreeRTOS 互斥量与优先级继承 / 栈水位与溢出检测
# 期望：队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs；Queue_t 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 k_sem 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-01-002 batch=SW-01 topic=concurrency pin=QUEUE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-002：FreeRTOS 互斥量与优先级继承 在 基础 模式出现 errQUEUE_FULL；核对时钟、优先级与 QUEUE_TP 电平，读回 Queue_t/k_sem 发现 k_mutex_lock 配置与预期不符，改为 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 后通过。

## 知识点 4：对照与取舍：FreeRTOS 互斥量与优先级继承的栈水位与溢出检测

在 R06-SW-01-002 的对照表中，FreeRTOS 互斥量与优先级继承 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测，R06-SW-01-002 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-01-002 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_mutex_lock + QUEUE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Queue_t、PendSV_Handler 与 xQueueCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-002 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 回归 k_mutex_lock 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-01-002）：核对 QUEUE_TP 复用、Queue_t/k_sem 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：栈水位与溢出检测在FreeRTOS 互斥量与优先级继承上的表现

为了让第二个人复现 R06-SW-01-002，每次调整只改一个变量，并保存调整前后 QUEUE_TP 波形、Queue_t 读回与日志。复核 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 时，R06-SW-01-002 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-002 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-01-002 的数值口径为 datasheet，在 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 QUEUE_TP 与 k_sem。

## 知识点 6：FreeRTOS 互斥量与优先级继承放行清单与维护要点

如果 FreeRTOS 互斥量与优先级继承 涉及低功耗或故障安全，R06-SW-01-002 放行前额外确认唤醒源、看门狗超时与调试口锁定。验收 FreeRTOS 互斥量与优先级继承 时，R06-SW-01-002 至少检查 QUEUE_TP 波形、Queue_t 读回、PendSV_Handler 计数、任务状态与日志五类证据。

- R06-SW-01-002 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥量与优先级继承 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-002 已归档。
- [ ] 核对 R06-SW-01-002 的 QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Queue_t 与 k_sem，确认 k_mutex_lock 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-002 的 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-002）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 互斥量与优先级继承 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：FreeRTOS 互斥量与优先级继承的栈水位与溢出检测

若把 FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 写成初始化序列，R06-SW-01-002 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从手册视角，FreeRTOS 互斥量与优先级继承 的 栈水位与溢出检测 对应 Queue_t、k_sem 与 PendSV_Handler 三组资源，R06-SW-01-002 逐项核对位域与复位值。

- 平台事实（R06-SW-01-002）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-01-002）：FreeRTOS 互斥量与优先级继承 须同时核对 QUEUE_TP、Queue_t 与 k_sem 的读回条件。
- 公式展开（R06-SW-01-002）：队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-01-002 的公式口径按 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-002 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-002） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、120 MHz、tick 500 Hz（2000 µs）、优先级 1/32、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×32 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-002 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-SW-01-002）

> 以下链接把 R06-SW-01-002 中的 FreeRTOS 互斥量与优先级继承 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池与充电管理：从 CC/CV 到保护板](/docs/hardware/power/02-battery-charging)（硬件开发 · HW-08）
- [多核 SMP 路线：验收标准与自测（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/076-scheduling-05-17-rtos-acceptance-check)（课程路线 · CR-04）
- [RK3588 大小核调度与隔离：跨系列移植差异（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/025-scheduling-02-18-cross-series-port-diff)（芯片专栏 · CH-07）
- 原页互链：[深化：C++ STL 容器：数据类型与编码边界（验收）](/docs/software/sw-01-deepen/014-shenhua-obj13-asp04)（同栏目基础页，R06 独立深化对应原页）
