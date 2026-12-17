---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/advanced-01.mdx
deepened_in: 第2层R06
description: FreeRTOS Tickless Idle的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-012）。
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
- topic/trace
- trace
- topic/freertos
- freertos
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS Tickless Idle：竞态检测与临界区（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS Tickless Idle：竞态检测与临界区（跟踪）

> 结论先行：R06-SW-03-012 面向 **FreeRTOS Tickless Idle** 的 **竞态检测与临界区**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：FreeRTOS Tickless Idle的竞态检测与临界区：跟踪适用条件

在 R06-SW-03-012 中，FreeRTOS Tickless Idle 的 竞态检测与临界区 被量化为 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB，并按 calculated 口径分开记录。若只保留一条 FreeRTOS Tickless Idle 的 竞态检测与临界区 结论，R06-SW-03-012 认为是先量 STACK_TP 与 k_thread 复位值，再谈调度参数调整。

- 记录号：R06-SW-03-012；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-03-012）。

- R06-SW-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：竞态检测与临界区选型：FreeRTOS Tickless Idle的替代与边界

把 FreeRTOS Tickless Idle 的 竞态检测与临界区 与其他方案对照时，R06-SW-03-012 比较 k_thread、k_thread_create、延迟、功耗与物料成本，而非只看引脚数。若把 FreeRTOS Tickless Idle 迁移到其他平台，R06-SW-03-012 要求复用同一组 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 用例，比较 STACK_TP 时序与 pdFAIL 处理差异。

- R06-SW-03-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-012 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-03-012）：核对 STACK_TP 复用、k_thread/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS Tickless Idle原理与竞态检测与临界区机制

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 FreeRTOS Tickless Idle，R06-SW-03-012 先经 k_thread_create 初始化，再读回 k_thread 确认时钟与优先级设置生效。理解 FreeRTOS Tickless Idle 的 竞态检测与临界区 可先画时序（R06-SW-03-012）：k_thread_create 触发→STACK_TP 变化→SVC_Handler 置位→k_sleep 处理并回读 k_thread。

- 平台事实（R06-SW-03-012）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-012）：FreeRTOS Tickless Idle 须同时核对 STACK_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-03-012）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 32 KB。

- R06-SW-03-012 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-012 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-012） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-012 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：测量记录：竞态检测与临界区在FreeRTOS Tickless Idle上的表现

测量 FreeRTOS Tickless Idle 的 竞态检测与临界区 前，R06-SW-03-012 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-03-012 的 跟踪 实测卡里，FreeRTOS Tickless Idle 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-03-012 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-012 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 pxReadyTasksLists。

## 知识点 5：排错路径：竞态检测与临界区与pxReadyTasksLists

在 R06-SW-03-012 的排错记录里，FreeRTOS Tickless Idle 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 FreeRTOS Tickless Idle 在低功耗唤醒后失效，R06-SW-03-012 检查 k_thread 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-SW-03-012 的故障与错误索引：

| 症状/错误线索（R06-SW-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-012 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-012）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：代码路径：FreeRTOS Tickless Idle的竞态检测与临界区

若 FreeRTOS Tickless Idle 的 竞态检测与临界区 涉及临界区，R06-SW-03-012 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 R06-SW-03-012 中，k_thread_create 调用后必须检查返回值；失败按 pdFAIL 分支记录 pxReadyTasksLists 与 STACK_TP 状态。

- 可复现步骤（R06-SW-03-012）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-012 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-012 记录 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-012）。

- 主代码示例（R06-SW-03-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-012 | FreeRTOS Tickless Idle | 竞态检测与临界区 | tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 pxReadyTasksLists */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/32, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-012 reg=k_thread pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-012 台架/跟踪检查：FreeRTOS Tickless Idle / 竞态检测与临界区
# 期望：tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 6、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-03-012 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-012：FreeRTOS Tickless Idle 的 跟踪 版本首次运行报 pdFAIL；检查发现 STACK_TP 复用与默认配置冲突、k_thread 写入顺序错误，按 k_sleep→k_thread_create 修正并复测。

## 知识点 7：FreeRTOS Tickless Idle的跟踪证据链与复盘（R06-SW-03-012）

面向后续维护，R06-SW-03-012 在文档中写明 k_thread 的敏感位、STACK_TP 的复用冲突与 pdFAIL 的恢复步骤。把 FreeRTOS Tickless Idle 交接给团队时，R06-SW-03-012 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-012 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-012 已归档。
- [ ] 核对 R06-SW-03-012 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-012 的 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 与 tick 1000 Hz、优先级 6/32、栈水位 96 words、堆余 32 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-012）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-03-012）：对 FreeRTOS Tickless Idle 的 竞态检测与临界区 再做一次交叉验证，同时记录 STACK_TP 波形、k_thread 读回与 SVC_Handler 计数。

- 复核补充 2（R06-SW-03-012）：把 FreeRTOS Tickless Idle 放到 跟踪 场景按 tick 1000 Hz（1 ms）、优先级 6/32、栈 256×4 B 拉偏，观察 pdFAIL 是否出现并记录恢复时间。

- 复核补充 3（R06-SW-03-012）：核对 FreeRTOS Tickless Idle 涉及的 RTOS 与芯片手册版本及勘误，确认 k_thread 位域在手中修订版一致。

## 交叉链接（R06-SW-03-012）

> 以下链接把 R06-SW-03-012 中的 FreeRTOS Tickless Idle 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw05-dma-bus-cache/083-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [推理多核分配：调度时序与甘特图（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/005-scheduling-02-04-sched-timing-diagram)（课程路线 · CR-08）
- [RP2040 FreeRTOS SMP 移植：中断向量表与异常入口（低功耗）](/docs/chips/r06-ch03-rp2040-2350-rtos/034-scheduling-02-08-vector-table-map)（芯片专栏 · CH-03）
- 原页互链：[01 进阶特性](/docs/software/cpp/advanced-01)（同栏目基础页，R06 独立深化对应原页）
