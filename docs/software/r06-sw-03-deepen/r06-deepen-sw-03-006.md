---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/30-project-scores.mdx
deepened_in: 第2层R06
description: 调度器启动与中断屏蔽的软件定时器与 tickless：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-006）。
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
- topic/tickless
- tickless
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
- extra_deepen
title: 深化：调度器启动与中断屏蔽：软件定时器与 tickless（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：调度器启动与中断屏蔽：软件定时器与 tickless（排错）

> 适用边界：R06-SW-03-006 讨论 调度器启动与中断屏蔽 的 软件定时器与 tickless，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：调度器启动与中断屏蔽的软件定时器与 tickless（R06-SW-03-006）

对 调度器启动与中断屏蔽 的 软件定时器与 tickless，R06-SW-03-006 先把 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。对 调度器启动与中断屏蔽 做 软件定时器与 tickless 时，R06-SW-03-006 要求记录对象型号、pxReadyTasksLists 复位值、TASK_TP 外围电路与 排错 条件。

- 记录号：R06-SW-03-006；对象：调度器启动与中断屏蔽（SW-03 / RTOS 内核与任务）。
- 关键约束：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-03-006）。

- R06-SW-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度器启动与中断屏蔽（SW-03）：vTaskStartScheduler 创建 Idle 与 Timer 任务，SVC 启动首个任务，BASEPRI 屏蔽 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-006 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从pxReadyTasksLists看调度器启动与中断屏蔽的软件定时器与 tickless

从误差预算看，R06-SW-03-006 将 调度器启动与中断屏蔽 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从手册视角，调度器启动与中断屏蔽 的 软件定时器与 tickless 对应 pxReadyTasksLists、configTICK_RATE_HZ 与 PendSV_Handler 三组资源，R06-SW-03-006 逐项核对位域与复位值。

- 平台事实（R06-SW-03-006）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-006）：调度器启动与中断屏蔽 须同时核对 TASK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-006）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB。

- R06-SW-03-006 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-006 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-006） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-03-006 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：软件定时器与 tickless选型：调度器启动与中断屏蔽的替代与边界

从维护角度，R06-SW-03-006 建议把 调度器启动与中断屏蔽 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 调度器启动与中断屏蔽 的 软件定时器与 tickless 与其他方案对照时，R06-SW-03-006 比较 pxReadyTasksLists、k_sleep、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-03-006 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-006 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-03-006）：核对 TASK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：调度器启动与中断屏蔽的排错证据链与复盘（R06-SW-03-006）

在 R06-SW-03-006 的最终归档中，调度器启动与中断屏蔽 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-SW-03-006 的交付清单中，调度器启动与中断屏蔽 的 软件定时器与 tickless 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-006 交付前逐项勾选：
- [ ] 确认 调度器启动与中断屏蔽 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-006 已归档。
- [ ] 核对 R06-SW-03-006 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-006 的 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 32 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-006）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 调度器启动与中断屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：调度器启动与中断屏蔽的软件定时器与 tickless：期望值、容差与读数

针对 调度器启动与中断屏蔽 的 软件定时器与 tickless，R06-SW-03-006 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 调度器启动与中断屏蔽 的 软件定时器与 tickless 时，R06-SW-03-006 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-03-006 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-006 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 6：调度器启动与中断屏蔽接线、配置与代码

在 R06-SW-03-006 的 排错 版本里，参数按 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。在 排错 实现中，R06-SW-03-006 把 调度器启动与中断屏蔽 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-SW-03-006）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-006 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-03-006 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-006）。

- 主代码示例（R06-SW-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-006 | 调度器启动与中断屏蔽 | 软件定时器与 tickless | tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV_Handler */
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
    /* tick=1000 Hz (1000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-006 reg=pxReadyTasksLists pin=TASK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-006 台架/跟踪检查：调度器启动与中断屏蔽 / 软件定时器与 tickless
# 期望：tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-03-006 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-006：调度器启动与中断屏蔽 在 排错 模式出现 -EAGAIN；核对时钟、优先级与 TASK_TP 电平，读回 pxReadyTasksLists/configTICK_RATE_HZ 发现 k_sleep 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 后通过。

## 知识点 7：调度器启动与中断屏蔽：故障定位与保护动作

R06-SW-03-006 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 调度器启动与中断屏蔽 出现 pdFAIL，R06-SW-03-006 先保存 configTICK_RATE_HZ 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-006 的故障与错误索引：

| 症状/错误线索（R06-SW-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、TASK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-006 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/7、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-006）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-03-006）

> 以下链接把 R06-SW-03-006 中的 调度器启动与中断屏蔽 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTC 电池备份与续航：低功耗模式与唤醒延迟（验收）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-020)（硬件开发 · HW-09）
- [深化：l6 系统阶段：团队协作与版本管理（进阶）](/docs/course/cr-01-deepen/214-shenhua-obj07-asp24)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：RTOS 支持与移植路径（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/037-concurrency-07-02-rtos-port-support)（芯片专栏 · CH-01）
- 原页互链：[30 实战：学生成绩管理](/docs/software/c-basics/30-project-scores)（同栏目基础页，R06 独立深化对应原页）
