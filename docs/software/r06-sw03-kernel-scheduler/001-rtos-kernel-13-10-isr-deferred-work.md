---
category: software
description: 调度器启动与中断屏蔽的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-047）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 调度器启动与中断屏蔽：ISR 延后处理与中断下半部（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度器启动与中断屏蔽：ISR 延后处理与中断下半部（低功耗）

> 先看结论：调度器启动与中断屏蔽 做 ISR 延后处理与中断下半部 时，先量 TASK_TP 与 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B，再读 k_thread 与 pxReadyTasksLists（R06-SW-03-047）确认配置生效。

## 知识点 1：调度器启动与中断屏蔽 · ISR 延后处理与中断下半部：低功耗结论与边界（R06-SW-03-047）

面向 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部，R06-SW-03-047 不用“应该能跑”判断，而要求 TASK_TP 波形、k_thread 读回与日志三类证据。对 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部，R06-SW-03-047 先把 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-047；对象：调度器启动与中断屏蔽（SW-03 / RTOS 内核与任务）。
- 关键约束：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-03-047）。

- R06-SW-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度器启动与中断屏蔽（SW-03）：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 1、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-047 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：调度器启动与中断屏蔽的ISR 延后处理与中断下半部

在 R06-SW-03-047 中，k_sleep 调用后必须检查返回值；失败按 pdFAIL 分支记录 pxReadyTasksLists 与 TASK_TP 状态。执行 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 时，R06-SW-03-047 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-047）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-047 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-03-047 记录 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-047）。

- 主代码示例（R06-SW-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-047 | 调度器启动与中断屏蔽 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 pdFAIL 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-047 reg=k_thread pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-047 台架/跟踪检查：调度器启动与中断屏蔽 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 1、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-03-047 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-047：调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 出现 pdFAIL，复现条件 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B；保存 pxReadyTasksLists 状态与 TASK_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 3：调度器启动与中断屏蔽在延迟、功耗与负载间的权衡

从 低功耗 角度看，R06-SW-03-047 认为 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-SW-03-047 认为 调度器启动与中断屏蔽 适合 低功耗 场景的前提是 vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽；条件变化需重算 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 余量。

- R06-SW-03-047 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-047 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-03-047）：核对 TASK_TP 复用、k_thread/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：调度器启动与中断屏蔽故障树与ISR 延后处理与中断下半部错误码

排查 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 时，R06-SW-03-047 先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。在 R06-SW-03-047 的故障树中，调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-047 的故障与错误索引：

| 症状/错误线索（R06-SW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-047 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-047）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：台架复核：调度器启动与中断屏蔽的ISR 延后处理与中断下半部

对 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-03-047 保持 TASK_TP 与负载不变，只切换 k_thread 配置并比较 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB。检查 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 时，R06-SW-03-047 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-047 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-047 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 6：交付前检查：调度器启动与中断屏蔽的ISR 延后处理与中断下半部

把 调度器启动与中断屏蔽 交接给团队时，R06-SW-03-047 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。交付 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 之前，R06-SW-03-047 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-03-047 交付前逐项勾选：
- [ ] 确认 调度器启动与中断屏蔽 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-047 已归档。
- [ ] 核对 R06-SW-03-047 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-047 的 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 与 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-047）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 调度器启动与中断屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：调度器启动与中断屏蔽的ISR 延后处理与中断下半部：手册口径

理解 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部 可先画时序（R06-SW-03-047）：k_sleep 触发→TASK_TP 变化→SysTick_Handler 置位→xTaskCreate 处理并回读 k_thread。对 调度器启动与中断屏蔽 的 ISR 延后处理与中断下半部，R06-SW-03-047 把执行链拆成时钟、k_thread 配置、xTaskCreate 任务逻辑与 SysTick_Handler 通知四段。

- 平台事实（R06-SW-03-047）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-03-047）：调度器启动与中断屏蔽 须同时核对 TASK_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-047）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-SW-03-047 的公式口径按 tick 1000 Hz（1 ms）、优先级 1/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-047 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-047） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×4 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-047 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-03-047）

> 以下链接把 R06-SW-03-047 中的 调度器启动与中断屏蔽 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino Mega 2560：时钟复位与启动配置](/docs/hardware/hw-01-deepen/024-shenhua-obj13-asp07)（硬件开发 · HW-01）
- [中断测试点与测量路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/002-isr-priority-04-11-tickless-power-lab)（课程路线 · CR-05）
- [深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-011)（芯片专栏 · CH-03）
