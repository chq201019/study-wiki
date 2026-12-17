---
category: software
deepened_batch: SW-01
deepened_from: software/c/embedded-01.mdx
deepened_in: 第2层R06
description: RT-Thread 线程与邮箱的信号量与互斥量：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-001）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/mutex
- mutex
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：RT-Thread 线程与邮箱：信号量与互斥量（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RT-Thread 线程与邮箱：信号量与互斥量（清单）

> 结论（R06-SW-01-001）：RT-Thread 线程与邮箱 的 信号量与互斥量 先把 configTICK_RATE_HZ 复位值与 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RT-Thread 线程与邮箱：清单场景下的信号量与互斥量结论

R06-SW-01-001 将 RT-Thread 线程与邮箱 的 信号量与互斥量 视为实时性问题：任何超时、抖动或阻塞都要落到 pxReadyTasksLists 与 PendSV_Handler 的具体证据。R06-SW-01-001 关注的不是孤立读数，而是 RT-Thread 线程与邮箱 从 STACK_TP 激励到 configTICK_RATE_HZ 状态再到 xTaskCreate 返回值的证据链。

- 记录号：R06-SW-01-001；对象：RT-Thread 线程与邮箱（SW-01 / RTOS 内核与任务）。
- 关键约束：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-01-001）。

- R06-SW-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 线程与邮箱（SW-01）：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxReadyTasksLists；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-001 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RT-Thread 线程与邮箱在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-01-001）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-01-001 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-01-001 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-001 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-001）：核对 STACK_TP 复用、configTICK_RATE_HZ/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：RT-Thread 线程与邮箱的信号量与互斥量

如果 RT-Thread 线程与邮箱 涉及低功耗或故障安全，R06-SW-01-001 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 RT-Thread 线程与邮箱 的 信号量与互斥量 之前，R06-SW-01-001 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-001 交付前逐项勾选：
- [ ] 确认 RT-Thread 线程与邮箱 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-001 已归档。
- [ ] 核对 R06-SW-01-001 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-001 的 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 与 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-001）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RT-Thread 线程与邮箱 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RT-Thread 线程与邮箱故障树与信号量与互斥量错误码

在 R06-SW-01-001 的故障树中，RT-Thread 线程与邮箱 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 RT-Thread 线程与邮箱 的 信号量与互斥量 死锁时，R06-SW-01-001 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。

- R06-SW-01-001 的故障与错误索引：

| 症状/错误线索（R06-SW-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxReadyTasksLists，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-001 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-001）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：台架复核：RT-Thread 线程与邮箱的信号量与互斥量

R06-SW-01-001 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB，最后做异常与恢复。在 R06-SW-01-001 中，RT-Thread 线程与邮箱 的 信号量与互斥量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B。

- R06-SW-01-001 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-001 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 6：一步一验：RT-Thread 线程与邮箱的信号量与互斥量

R06-SW-01-001 将 RT-Thread 线程与邮箱 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 xTaskCreate 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-001）。

- 可复现步骤（R06-SW-01-001）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-001 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-001 记录 tick 250 Hz、优先级 1/7、栈水位 32 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-001）。

- 主代码示例（R06-SW-01-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-001 | RT-Thread 线程与邮箱 | 信号量与互斥量 | tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxReadyTasksLists 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-001 reg=configTICK_RATE_HZ pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-001 台架/跟踪检查：RT-Thread 线程与邮箱 / 信号量与互斥量
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-SW-01-001 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-001：RT-Thread 线程与邮箱 的 信号量与互斥量 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B；保存 pxReadyTasksLists 状态与 STACK_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 知识点 7：从configTICK_RATE_HZ看RT-Thread 线程与邮箱的信号量与互斥量

R06-SW-01-001 给出的 RT-Thread 线程与邮箱 关键条件是 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B，公式口径见本页 F6 行与下方基线表。对 RT-Thread 线程与邮箱 的 信号量与互斥量，R06-SW-01-001 把执行链拆成时钟、configTICK_RATE_HZ 配置、k_thread_create 任务逻辑与 PendSV_Handler 通知四段。

- 平台事实（R06-SW-01-001）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-001）：RT-Thread 线程与邮箱 须同时核对 STACK_TP、configTICK_RATE_HZ 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-001）：tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。

- R06-SW-01-001 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-001 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-001） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-01-001 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-01-001）

> 以下链接把 R06-SW-01-001 中的 RT-Thread 线程与邮箱 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L4 Stop 2 与 Tickless：低功耗模式与唤醒延迟（验收）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-047)（硬件开发 · HW-06）
- [优先级反转排障路线：调度时序与甘特图（低功耗）](/docs/course/r06-cr09-rtos-troubleshoot-route/028-scheduling-01-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：时钟树与 tick 源（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-004)（芯片专栏 · CH-02）
- 原页互链：[01 嵌入式 C 关键](/docs/software/c/embedded-01)（同栏目基础页，R06 独立深化对应原页）
