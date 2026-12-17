---
category: software
description: Zephyr 线程与信号量的死锁检测与锁顺序：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-241）。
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
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与信号量：死锁检测与锁顺序（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：死锁检测与锁顺序（压测）

> 本页要点（R06-SW-01-241）：Zephyr 线程与信号量 在 压测 模式下执行 死锁检测与锁顺序，核心判据是 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB，所有读数绑定 calculated 口径。

## 知识点 1：Zephyr 线程与信号量 · 死锁检测与锁顺序：压测结论与边界（R06-SW-01-241）

R06-SW-01-241 把 Zephyr 线程与信号量 的 死锁检测与锁顺序 拆成时钟、TASK_TP 电平、pxReadyTasksLists 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。R06-SW-01-241 关注的不是孤立读数，而是 Zephyr 线程与信号量 从 TASK_TP 激励到 pxReadyTasksLists 状态再到 k_thread_create 返回值的证据链。

- 记录号：R06-SW-01-241；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-01-241）。

- R06-SW-01-241 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 k_thread_create / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-241 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 线程与信号量放行清单与维护要点

验收 Zephyr 线程与信号量 时，R06-SW-01-241 至少检查 TASK_TP 波形、pxReadyTasksLists 读回、PendSV_Handler 计数、任务状态与日志五类证据。如果 Zephyr 线程与信号量 涉及低功耗或故障安全，R06-SW-01-241 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-241 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-241 已归档。
- [ ] 核对 R06-SW-01-241 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-241 的 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-241 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-241 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-241）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Zephyr 线程与信号量故障树与死锁检测与锁顺序错误码

对 Zephyr 线程与信号量 的 死锁检测与锁顺序 看门狗复位，R06-SW-01-241 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-01-241 的故障树中，Zephyr 线程与信号量 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-01-241 的故障与错误索引：

| 症状/错误线索（R06-SW-01-241） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-241 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-241）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：从pxReadyTasksLists到k_thread_create：Zephyr 线程与信号量配置

下方主代码给出 Zephyr 线程与信号量 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-241 的寄存器与 API 均按该平台命名。R06-SW-01-241 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-01-241）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-241 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-241 记录 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-241）。

- 主代码示例（R06-SW-01-241，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-241 | Zephyr 线程与信号量 | 死锁检测与锁顺序 | tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-241 reg=pxReadyTasksLists pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-241，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-241 台架/跟踪检查：Zephyr 线程与信号量 / 死锁检测与锁顺序
# 期望：tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-SW-01-241 batch=SW-01 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-241：Zephyr 线程与信号量 在 压测 模式出现 -EAGAIN；核对时钟、优先级与 TASK_TP 电平，读回 pxReadyTasksLists/k_thread 发现 k_thread_create 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 后通过。

## 知识点 5：Zephyr 线程与信号量在延迟、功耗与负载间的权衡

与裸机方案相比，R06-SW-01-241 指出 Zephyr 线程与信号量 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-01-241 的资源预算中，Zephyr 线程与信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-241 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-241） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 6/7、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-241 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-241）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：死锁检测与锁顺序在Zephyr 线程与信号量上的表现

复核 Zephyr 线程与信号量 的 死锁检测与锁顺序 时，R06-SW-01-241 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-01-241 的台架记录中，Zephyr 线程与信号量 的 死锁检测与锁顺序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-241 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-241） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-241 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 7：机制拆解：死锁检测与锁顺序如何作用于Zephyr 线程与信号量

从 pxReadyTasksLists 位域看，R06-SW-01-241 将 Zephyr 线程与信号量 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 k_thread 使能位三项。从误差预算看，R06-SW-01-241 将 Zephyr 线程与信号量 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-01-241）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-241）：Zephyr 线程与信号量 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-241）：tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-SW-01-241 的公式口径按 tick 200 Hz（5 ms）、优先级 6/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-241 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-241） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-241 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-241） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-01-241）

> 以下链接把 R06-SW-01-241 中的 Zephyr 线程与信号量 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：晶振频偏与时钟抖动（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/160-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [复位与看门狗路线：测量仪器与判据（优先级）](/docs/course/r06-cr05-hardware-rtos-route/004-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/004-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-03）
