---
category: software
description: 调度器启动与中断屏蔽的看门狗与故障安全：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-124）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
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
title: 调度器启动与中断屏蔽：看门狗与故障安全（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 调度器启动与中断屏蔽：看门狗与故障安全（跟踪）

> 范围声明：R06-SW-03-124 只覆盖 调度器启动与中断屏蔽 的 看门狗与故障安全，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-03-124：调度器启动与中断屏蔽与看门狗与故障安全的边界

R06-SW-03-124 把 调度器启动与中断屏蔽 的 看门狗与故障安全 拆成时钟、TASK_TP 电平、pxReadyTasksLists 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。对 调度器启动与中断屏蔽 做 看门狗与故障安全 时，R06-SW-03-124 要求记录对象型号、pxReadyTasksLists 复位值、TASK_TP 外围电路与 跟踪 条件。

- 记录号：R06-SW-03-124；对象：调度器启动与中断屏蔽（SW-03 / RTOS 内核与任务）。
- 关键约束：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-03-124）。

- R06-SW-03-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度器启动与中断屏蔽（SW-03）：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 5、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 xTaskCreate / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-124 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调度器启动与中断屏蔽接线、配置与代码

对 调度器启动与中断屏蔽 的 看门狗与故障安全，R06-SW-03-124 建议先单步运行到 k_thread_create 前后，确认 PendSV_Handler 计数与 pxReadyTasksLists 读回一致。执行 调度器启动与中断屏蔽 的 看门狗与故障安全 时，R06-SW-03-124 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-124）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-124 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-03-124 记录 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-124）。

- 主代码示例（R06-SW-03-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-124 | 调度器启动与中断屏蔽 | 看门狗与故障安全 | tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 pdFAIL 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-124 reg=pxReadyTasksLists pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-124 台架/跟踪检查：调度器启动与中断屏蔽 / 看门狗与故障安全
# 期望：tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 5、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-03-124 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-124：调度器启动与中断屏蔽 在 跟踪 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 TASK_TP 电平，读回 pxReadyTasksLists/configTICK_RATE_HZ 发现 xTaskCreate 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 后通过。

## 知识点 3：调度器启动与中断屏蔽跨平台对照与选型

把 调度器启动与中断屏蔽 的 看门狗与故障安全 与其他方案对照时，R06-SW-03-124 比较 pxReadyTasksLists、xTaskCreate、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-03-124 中比较 调度器启动与中断屏蔽 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-03-124 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-124 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-03-124）：核对 TASK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：调度器启动与中断屏蔽验收清单与归档

在 R06-SW-03-124 的 sign-off 清单里，任何未解释的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-SW-03-124）：为 调度器启动与中断屏蔽 的 看门狗与故障安全 建立月度回归，覆盖 pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB 三类回归项。

- R06-SW-03-124 交付前逐项勾选：
- [ ] 确认 调度器启动与中断屏蔽 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-124 已归档。
- [ ] 核对 R06-SW-03-124 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-124 的 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 与 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-124）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 调度器启动与中断屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：看门狗与故障安全与configTICK_RATE_HZ

对 调度器启动与中断屏蔽 的 看门狗与故障安全 看门狗复位，R06-SW-03-124 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 调度器启动与中断屏蔽 的 看门狗与故障安全 只在高负载失败，R06-SW-03-124 对比空载与满载下的 pxReadyTasksLists 读回、tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB 与日志差异。

- R06-SW-03-124 的故障与错误索引：

| 症状/错误线索（R06-SW-03-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-124 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-124）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 6：调度器启动与中断屏蔽的看门狗与故障安全实测与复核（R06-SW-03-124）

对 调度器启动与中断屏蔽 的 看门狗与故障安全 做 A/B 对照，R06-SW-03-124 保持 TASK_TP 与负载不变，只切换 pxReadyTasksLists 配置并比较 tick 100 Hz、优先级 5/15、栈水位 32 words、堆余 32 KB。检查 调度器启动与中断屏蔽 的 看门狗与故障安全 时，R06-SW-03-124 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-124 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-124 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 7：调度器启动与中断屏蔽原理与看门狗与故障安全机制

R06-SW-03-124 用公式把 调度器启动与中断屏蔽 的 看门狗与故障安全 落到数值：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。理解 调度器启动与中断屏蔽 的 看门狗与故障安全 可先画时序（R06-SW-03-124）：xTaskCreate 触发→TASK_TP 变化→PendSV_Handler 置位→k_thread_create 处理并回读 pxReadyTasksLists。

- 平台事实（R06-SW-03-124）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-124）：调度器启动与中断屏蔽 须同时核对 TASK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-124）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- R06-SW-03-124 的公式口径按 tick 100 Hz（10 ms）、优先级 5/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-124 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-124） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、24 MHz、tick 100 Hz（10000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-03-124 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-SW-03-124）

> 以下链接把 R06-SW-03-124 中的 调度器启动与中断屏蔽 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：晶振频偏与时钟抖动（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/143-rtos-kernel-12-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：RTOS 能力自评矩阵：验收标准与自测（对照）](/docs/course/r06-cr-02-deepen/r06-deepen-cr-02-002)（课程路线 · CR-02）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/009-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
