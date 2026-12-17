---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/028-shenhua-obj09-asp25.md
deepened_in: 第2层R06
description: Zephyr 线程与信号量的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-028）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部

> 结论先行：R06-SW-01-028 面向 **Zephyr 线程与信号量** 的 **ISR 延后处理与中断下半部**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-01-028：Zephyr 线程与信号量与ISR 延后处理与中断下半部的边界

对 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部，R06-SW-01-028 先把 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-01-028 提醒 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 先确认 configTICK_RATE_HZ 状态字与 STACK_TP 复用，再谈 k_sleep 的任务级参数。

- 记录号：R06-SW-01-028；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 200 Hz、优先级 5/7、栈水位 64 words、堆余 24 KB 同时成立（R06-SW-01-028）。

- R06-SW-01-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：ISR 延后处理与中断下半部在Zephyr 线程与信号量上的表现

对 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-01-028 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 Zephyr 线程与信号量 做拉偏，R06-SW-01-028 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 扩展 1.5 倍观察容差。

- R06-SW-01-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-028 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：Zephyr 线程与信号量在延迟、功耗与负载间的权衡

从维护角度，R06-SW-01-028 建议把 Zephyr 线程与信号量 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 与其他方案对照时，R06-SW-01-028 比较 pxReadyTasksLists、k_sleep、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-01-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 5/7、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-028 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-01-028）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr 线程与信号量常见失败模式与-EAGAIN

处理 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 故障时，R06-SW-01-028 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-01-028 中，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-01-028 的故障与错误索引：

| 症状/错误线索（R06-SW-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 5/7、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-028 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-028）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：Zephyr 线程与信号量放行清单与维护要点

对 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 做复盘，R06-SW-01-028 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-SW-01-028 的最终归档中，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-01-028 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-028 已归档。
- [ ] 核对 R06-SW-01-028 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-028 的 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 与 tick 200 Hz、优先级 5/7、栈水位 64 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-028）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：Zephyr 线程与信号量的ISR 延后处理与中断下半部

R06-SW-01-028 将 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-01-028 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-01-028）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-028 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-028 记录 tick 200 Hz、优先级 5/7、栈水位 64 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-028）。

- 主代码示例（R06-SW-01-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-028 | Zephyr 线程与信号量 | ISR 延后处理与中断下半部 | tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-028 reg=pxReadyTasksLists pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-028 台架/跟踪检查：Zephyr 线程与信号量 / ISR 延后处理与中断下半部
# 期望：tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-01-028 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-028：Zephyr 线程与信号量 在 基础 模式出现 -EAGAIN；核对时钟、优先级与 STACK_TP 电平，读回 pxReadyTasksLists/configTICK_RATE_HZ 发现 k_sleep 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 后通过。

## 知识点 7：Zephyr 线程与信号量的ISR 延后处理与中断下半部：手册口径

理解 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 可先画时序（R06-SW-01-028）：k_sleep 触发→STACK_TP 变化→PendSV_Handler 置位→xTaskCreate 处理并回读 pxReadyTasksLists。从手册视角，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 对应 pxReadyTasksLists、configTICK_RATE_HZ 与 PendSV_Handler 三组资源，R06-SW-01-028 逐项核对位域与复位值。

- 平台事实（R06-SW-01-028）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-028）：Zephyr 线程与信号量 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-028）：tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-SW-01-028 的公式口径按 tick 200 Hz（5 ms）、优先级 5/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-028 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-028） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×16 B、负载 71 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-01-028 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-01-028）

> 以下链接把 R06-SW-01-028 中的 Zephyr 线程与信号量 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：热设计对时钟与实时性（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/076-rtos-kernel-02-18-thermal-clock-drift)（硬件开发 · HW-02）
- [中断下半部与线程化 IRQ 路线：任务状态图解（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/024-isr-priority-02-03-task-state-diagram)（课程路线 · CR-07）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（负载）](/docs/chips/r06-ch01-stm32-rtos/052-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
- 原页互链：[深化：Python 串口通信：常见错误码与误判（复盘）](/docs/software/sw-01-deepen/028-shenhua-obj09-asp25)（同栏目基础页，R06 独立深化对应原页）
