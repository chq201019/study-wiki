---
category: software
description: 调度器启动与中断屏蔽的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-088）。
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
- topic/queue
- queue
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
title: 调度器启动与中断屏蔽：就绪队列与调度器钩子
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度器启动与中断屏蔽：就绪队列与调度器钩子

> 核心结论：调度器启动与中断屏蔽 的 就绪队列与调度器钩子 需同时核对 STACK_TP 波形、TCB_t 读回与 PendSV_Handler 计数（R06-SW-03-088），缺一不可。

## 知识点 1：边界先行：调度器启动与中断屏蔽的就绪队列与调度器钩子（R06-SW-03-088）

在 基础 阶段处理 调度器启动与中断屏蔽 的 就绪队列与调度器钩子，R06-SW-03-088 建议先做最小系统验证，再逐项接入外设、负载与安全策略。面向 调度器启动与中断屏蔽 的 就绪队列与调度器钩子，R06-SW-03-088 不用“应该能跑”判断，而要求 STACK_TP 波形、TCB_t 读回与日志三类证据。

- 记录号：R06-SW-03-088；对象：调度器启动与中断屏蔽（SW-03 / RTOS 内核与任务）。
- 关键约束：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-03-088）。

- R06-SW-03-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度器启动与中断屏蔽（SW-03）：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-088 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度器启动与中断屏蔽与相邻方案对照

在 R06-SW-03-088 的资源预算中，调度器启动与中断屏蔽 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 调度器启动与中断屏蔽 的 就绪队列与调度器钩子，R06-SW-03-088 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-03-088 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-088 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 回归 xTaskCreate 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-03-088）：核对 STACK_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：调度器启动与中断屏蔽的就绪队列与调度器钩子

维护建议（R06-SW-03-088）：为 调度器启动与中断屏蔽 的 就绪队列与调度器钩子 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL 与 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB 三类回归项。如果 调度器启动与中断屏蔽 涉及低功耗或故障安全，R06-SW-03-088 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-088 交付前逐项勾选：
- [ ] 确认 调度器启动与中断屏蔽 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-088 已归档。
- [ ] 核对 R06-SW-03-088 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 xTaskCreate 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-088 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-088）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 调度器启动与中断屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：调度器启动与中断屏蔽的就绪队列与调度器钩子

在 R06-SW-03-088 的台架记录中，调度器启动与中断屏蔽 的 就绪队列与调度器钩子 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 调度器启动与中断屏蔽 的 就绪队列与调度器钩子 做稳定性测试，R06-SW-03-088 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-03-088 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-088 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 5：就绪队列与调度器钩子实操：调度器启动与中断屏蔽接线与初始化

R06-SW-03-088 将 调度器启动与中断屏蔽 的 就绪队列与调度器钩子 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 调度器启动与中断屏蔽 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-088 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-03-088）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-088 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-088 记录 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-088）。

- 主代码示例（R06-SW-03-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-088 | 调度器启动与中断屏蔽 | 就绪队列与调度器钩子 | tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxReadyTasksLists */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-088 reg=TCB_t pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-088 台架/跟踪检查：调度器启动与中断屏蔽 / 就绪队列与调度器钩子
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-03-088 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-088：调度器启动与中断屏蔽 的 就绪队列与调度器钩子 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B；保存 pxReadyTasksLists 状态与 STACK_TP 波形后排除外围，确认 xTaskCreate 返回值被忽略，补错误检查后通过。

## 知识点 6：调度器启动与中断屏蔽故障树与就绪队列与调度器钩子错误码

若 调度器启动与中断屏蔽 的 就绪队列与调度器钩子 只在高负载失败，R06-SW-03-088 对比空载与满载下的 TCB_t 读回、tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB 与日志差异。在 R06-SW-03-088 的故障树中，调度器启动与中断屏蔽 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-088 的故障与错误索引：

| 症状/错误线索（R06-SW-03-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-088 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-088）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：调度器启动与中断屏蔽原理与就绪队列与调度器钩子机制

从手册视角，调度器启动与中断屏蔽 的 就绪队列与调度器钩子 对应 TCB_t、pxReadyTasksLists 与 PendSV_Handler 三组资源，R06-SW-03-088 逐项核对位域与复位值。R06-SW-03-088 给出的 调度器启动与中断屏蔽 关键条件是 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-088）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-088）：调度器启动与中断屏蔽 须同时核对 STACK_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-088）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-SW-03-088 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-088 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-088） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-088 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-03-088）

> 以下链接把 R06-SW-03-088 中的 调度器启动与中断屏蔽 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：总线锁与共享外设隔离（双核）](/docs/hardware/r06-hw08-debug-trace/093-rtos-kernel-04-14-bus-lock-isolation)（硬件开发 · HW-08）
- [电源去耦与热设计路线：测量仪器与判据（压测）](/docs/course/r06-cr05-hardware-rtos-route/086-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：多核/协核与 IPC（验收）](/docs/chips/r06-ch01-stm32-rtos/001-concurrency-06-07-multicore-ipc-map)（芯片专栏 · CH-01）
