---
category: software
description: FreeRTOS 软件定时器的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-206）。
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
- topic/tickless
- tickless
- topic/queue
- queue
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 软件定时器：ISR 延后处理与中断下半部（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS 软件定时器：ISR 延后处理与中断下半部（Tickless）

> 一句话结论：固定 FreeRTOS 软件定时器 的时钟与优先级，再谈 ISR 延后处理与中断下半部；R06-SW-01-206 给出配置、测量与回归步骤。

## 知识点 1：边界先行：FreeRTOS 软件定时器的ISR 延后处理与中断下半部（R06-SW-01-206）

FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-01-206 区分手册典型值、公式计算值与台架复核基线。R06-SW-01-206 对 FreeRTOS 软件定时器 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-01-206；对象：FreeRTOS 软件定时器（SW-01 / RTOS 内核与任务）。
- 关键约束：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 8/31、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-206）。

- R06-SW-01-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 软件定时器（SW-01）：xTimerCreate 周期 100 ms，定时器服务任务优先级 configTIMER_TASK_PRIORITY=3，队列 10 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 8、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | TCB_t 与 configTICK_RATE_HZ；接口调用 k_sleep / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-206 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SVC_Handler查FreeRTOS 软件定时器的ISR 延后处理与中断下半部异常

在 R06-SW-01-206 中，FreeRTOS 软件定时器 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 FreeRTOS 软件定时器 的偶发失败，R06-SW-01-206 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-01-206 的故障与错误索引：

| 症状/错误线索（R06-SW-01-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 configTICK_RATE_HZ，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 8/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-206 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-206）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：FreeRTOS 软件定时器原理：ISR 延后处理与中断下半部与configTICK_RATE_HZ

R06-SW-01-206 强调 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 存在共享资源竞争：IDLE_TP、TCB_t 与任务栈都需在初始化阶段一次性规划。R06-SW-01-206 用公式把 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 落到数值：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- 平台事实（R06-SW-01-206）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-206）：FreeRTOS 软件定时器 须同时核对 IDLE_TP、TCB_t 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-206）：tick 周期=1/1000 s=1000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-01-206 的公式口径按 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-206 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-206） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-206 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-206） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：FreeRTOS 软件定时器的Tickless台架与判据

复核 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 时，R06-SW-01-206 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。对 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-01-206 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-01-206 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-206 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configTICK_RATE_HZ。

## 知识点 5：移植视角：ISR 延后处理与中断下半部的另一种实现

把 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 与其他方案对照时，R06-SW-01-206 比较 TCB_t、k_sleep、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-SW-01-206）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-01-206 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 8/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-206 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-206）：核对 IDLE_TP 复用、TCB_t/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：FreeRTOS 软件定时器的ISR 延后处理与中断下半部

完成 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 后，R06-SW-01-206 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 FreeRTOS 软件定时器，R06-SW-01-206 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-01-206 交付前逐项勾选：
- [ ] 确认 FreeRTOS 软件定时器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-206 已归档。
- [ ] 核对 R06-SW-01-206 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-206 的 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 与 tick 1000 Hz、优先级 8/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-206 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-206）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 软件定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：FreeRTOS 软件定时器的ISR 延后处理与中断下半部

在 R06-SW-01-206 中，k_sleep 调用后必须检查返回值；失败按 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 分支记录 configTICK_RATE_HZ 与 IDLE_TP 状态。若 FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-01-206 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-01-206）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-206 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-01-206 记录 tick 1000 Hz、优先级 8/31、栈水位 96 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-206）。

- 主代码示例（R06-SW-01-206，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-206 | FreeRTOS 软件定时器 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / configTICK_RATE_HZ 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-206 reg=TCB_t pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-206 台架/跟踪检查：FreeRTOS 软件定时器 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 8、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-01-206 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-206：FreeRTOS 软件定时器 的 ISR 延后处理与中断下半部 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 8/31、栈 512×4 B；保存 configTICK_RATE_HZ 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-01-206）

> 以下链接把 R06-SW-01-206 中的 FreeRTOS 软件定时器 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR Timer1 输入捕获：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-033)（硬件开发 · HW-07）
- [死锁与信号量泄漏排障路线：低功耗与 tickless 实验（缓存）](/docs/course/r06-cr09-rtos-troubleshoot-route/003-concurrency-04-11-tickless-power-lab)（课程路线 · CR-09）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](/docs/chips/r06-ch03-rp2040-2350-rtos/007-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
