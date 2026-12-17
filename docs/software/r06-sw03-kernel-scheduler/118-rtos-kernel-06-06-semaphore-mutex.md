---
category: software
description: Zephyr 线程与 k_thread的信号量与互斥量：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-164）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mutex
- mutex
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与 k_thread：信号量与互斥量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与 k_thread：信号量与互斥量

> 先看结论：Zephyr 线程与 k_thread 做 信号量与互斥量 时，先量 TASK_TP 与 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B，再读 pxReadyTasksLists 与 k_thread（R06-SW-03-164）确认配置生效。

## 知识点 1：Zephyr 线程与 k_thread：基础场景下的信号量与互斥量结论

对 Zephyr 线程与 k_thread 的 信号量与互斥量，R06-SW-03-164 先把 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-03-164 把 Zephyr 线程与 k_thread 的 信号量与互斥量 拆成时钟、TASK_TP 电平、pxReadyTasksLists 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-164；对象：Zephyr 线程与 k_thread（SW-03 / RTOS 内核与任务）。
- 关键约束：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-03-164）。

- R06-SW-03-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与 k_thread（SW-03）：k_thread_create 优先级 5 栈 1024 B，k_sleep K_MSEC(50)，k_wakeup 提前唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-164 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：信号量与互斥量与k_thread

对 Zephyr 线程与 k_thread 的偶发失败，R06-SW-03-164 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 Zephyr 线程与 k_thread 的 信号量与互斥量 时，R06-SW-03-164 先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。

- R06-SW-03-164 的故障与错误索引：

| 症状/错误线索（R06-SW-03-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-164 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-164）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：Zephyr 线程与 k_thread与相邻方案对照

把 Zephyr 线程与 k_thread 的 信号量与互斥量 与其他方案对照时，R06-SW-03-164 比较 pxReadyTasksLists、xTaskCreate、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-03-164 的对照表中，Zephyr 线程与 k_thread 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-164 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-164 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 回归 xTaskCreate 与 pdFAIL。

- 兼容提醒（R06-SW-03-164）：核对 TASK_TP 复用、pxReadyTasksLists/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr 线程与 k_thread的基础实现与代码

R06-SW-03-164 将 Zephyr 线程与 k_thread 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 Zephyr 线程与 k_thread 的 信号量与互斥量，R06-SW-03-164 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-164）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-164 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-164 记录 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-164）。

- 主代码示例（R06-SW-03-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-164 | Zephyr 线程与 k_thread | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 k_thread */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-164 reg=pxReadyTasksLists pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-164 台架/跟踪检查：Zephyr 线程与 k_thread / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B；pxReadyTasksLists 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 6、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-03-164 batch=SW-03 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-164：Zephyr 线程与 k_thread 在 基础 模式出现 -EAGAIN；核对时钟、优先级与 TASK_TP 电平，读回 pxReadyTasksLists/k_thread 发现 xTaskCreate 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 后通过。

## 知识点 5：公式与事实：Zephyr 线程与 k_thread的信号量与互斥量

对 Zephyr 线程与 k_thread，R06-SW-03-164 提醒量程与调度参数是两回事：xTaskCreate 的参数须与 TASK_TP 电平及 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 匹配。在 R06-SW-03-164 中，Zephyr 线程与 k_thread 的 信号量与互斥量 依赖 xTaskCreate 与 k_sleep 的协作，任一返回错误都会让 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB 偏离预期。

- 平台事实（R06-SW-03-164）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-164）：Zephyr 线程与 k_thread 须同时核对 TASK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-03-164）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 8 KB。

- R06-SW-03-164 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-164 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-164） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×32 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-03-164 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-164） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：Zephyr 线程与 k_thread的信号量与互斥量数据表与误差

对 Zephyr 线程与 k_thread 做拉偏，R06-SW-03-164 把供电调到 1.8 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 扩展 1.5 倍观察容差。为了让第二个人复现 R06-SW-03-164，每次调整只改一个变量，并保存调整前后 TASK_TP 波形、pxReadyTasksLists 读回与日志。

- R06-SW-03-164 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-164 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 7：交付前检查：Zephyr 线程与 k_thread的信号量与互斥量

验收 Zephyr 线程与 k_thread 时，R06-SW-03-164 至少检查 TASK_TP 波形、pxReadyTasksLists 读回、SysTick_Handler 计数、任务状态与日志五类证据。最后检查 Zephyr 线程与 k_thread 的跨栏目链接与资料来源，R06-SW-03-164 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-03-164 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与 k_thread 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-164 已归档。
- [ ] 核对 R06-SW-03-164 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 xTaskCreate 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-164 的 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 与 tick 1000 Hz、优先级 6/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-164）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与 k_thread 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-03-164）：对 Zephyr 线程与 k_thread 的 信号量与互斥量 再做一次交叉验证，同时记录 TASK_TP 波形、pxReadyTasksLists 读回与 SysTick_Handler 计数。

- 复核补充 2（R06-SW-03-164）：把 Zephyr 线程与 k_thread 放到 基础 场景按 tick 1000 Hz（1 ms）、优先级 6/31、栈 192×4 B 拉偏，观察 pdFAIL 是否出现并记录恢复时间。

## 交叉链接（R06-SW-03-164）

> 以下链接把 R06-SW-03-164 中的 Zephyr 线程与 k_thread 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时钟抖动与 PLL 供电：EMC 与信号完整性（验收）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/053-rtos-10-17-emc-si-jitter)（硬件开发 · HW-09）
- [Rust RTIC 与 FreeRTOS-rust 路线：多任务首例（排错）](/docs/course/r06-cr06-rust-concurrency-route/001-rtos-kernel-04-08-multitask-first-run)（课程路线 · CR-06）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/027-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
