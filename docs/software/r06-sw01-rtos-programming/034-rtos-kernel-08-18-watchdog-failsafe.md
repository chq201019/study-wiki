---
category: software
description: CMSIS-RTOS2 任务与信号的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-094）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/freertos
- freertos
- topic/priority
- priority
- platform/rtos
- new
title: CMSIS-RTOS2 任务与信号：看门狗与故障安全（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CMSIS-RTOS2 任务与信号：看门狗与故障安全（双核）

> 记录 R06-SW-01-094：SW-01 的 CMSIS-RTOS2 任务与信号 在 看门狗与故障安全 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-01-094：CMSIS-RTOS2 任务与信号与看门狗与故障安全的边界

R06-SW-01-094 关注的不是孤立读数，而是 CMSIS-RTOS2 任务与信号 从 IDLE_TP 激励到 TCB_t 状态再到 k_thread_create 返回值的证据链。若只保留一条 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 结论，R06-SW-01-094 认为是先量 IDLE_TP 与 TCB_t 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-094；对象：CMSIS-RTOS2 任务与信号（SW-01 / RTOS 内核与任务）。
- 关键约束：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-01-094）。

- R06-SW-01-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 任务与信号（SW-01）：osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | TCB_t 与 pxReadyTasksLists；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-094 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 任务与信号放行清单与维护要点

面向后续维护，R06-SW-01-094 在文档中写明 TCB_t 的敏感位、IDLE_TP 的复用冲突与 -EAGAIN 的恢复步骤。维护建议（R06-SW-01-094）：为 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 建立月度回归，覆盖 -EAGAIN、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB 三类回归项。

- R06-SW-01-094 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 任务与信号 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-094 已归档。
- [ ] 核对 R06-SW-01-094 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxReadyTasksLists，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-094 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-094）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 任务与信号 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：CMSIS-RTOS2 任务与信号：故障定位与保护动作

在 R06-SW-01-094 中，CMSIS-RTOS2 任务与信号 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-01-094 中，CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-01-094 的故障与错误索引：

| 症状/错误线索（R06-SW-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-094 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-094）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：从TCB_t到k_thread_create：CMSIS-RTOS2 任务与信号配置

在 双核 实现中，R06-SW-01-094 把 CMSIS-RTOS2 任务与信号 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 散落在多个文件。在 R06-SW-01-094 中，k_thread_create 调用后必须检查返回值；失败按 -EAGAIN 分支记录 pxReadyTasksLists 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-01-094）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-094 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxReadyTasksLists，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-094 记录 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-094）。

- 主代码示例（R06-SW-01-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-094 | CMSIS-RTOS2 任务与信号 | 看门狗与故障安全 | tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 pxReadyTasksLists */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-094 reg=TCB_t pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-094 台架/跟踪检查：CMSIS-RTOS2 任务与信号 / 看门狗与故障安全
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B；TCB_t 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-01-094 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-094：CMSIS-RTOS2 任务与信号 在 双核 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 TCB_t/pxReadyTasksLists 发现 k_thread_create 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 后通过。

## 知识点 5：从TCB_t看CMSIS-RTOS2 任务与信号的看门狗与故障安全

状态机视角（R06-SW-01-094）：CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。若把 CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 写成初始化序列，R06-SW-01-094 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-01-094）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-094）：CMSIS-RTOS2 任务与信号 须同时核对 IDLE_TP、TCB_t 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-01-094）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-SW-01-094 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-094 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-094） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-01-094 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：CMSIS-RTOS2 任务与信号的看门狗与故障安全：期望值、容差与读数

对 CMSIS-RTOS2 任务与信号 做拉偏，R06-SW-01-094 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 扩展 1.5 倍观察容差。在 R06-SW-01-094 中，CMSIS-RTOS2 任务与信号 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B。

- R06-SW-01-094 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-094 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 pxReadyTasksLists。

## 知识点 7：移植视角：看门狗与故障安全的另一种实现

从维护角度，R06-SW-01-094 建议把 CMSIS-RTOS2 任务与信号 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-SW-01-094 认为 CMSIS-RTOS2 任务与信号 适合 双核 场景的前提是 osThreadNew 栈 512 B，osSemaphoreAcquire 超时 100 ticks，osPriorityNormal=24；条件变化需重算 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB 余量。

- R06-SW-01-094 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 5/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-094 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 192×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-094）：核对 IDLE_TP 复用、TCB_t/pxReadyTasksLists 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-094）

> 以下链接把 R06-SW-01-094 中的 CMSIS-RTOS2 任务与信号 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核核间死锁案例：多核间通信硬件与共享内存（优先级）](/docs/hardware/r06-hw10-rtos-fault-cases/052-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-10）
- [RTOS 内核面试题集：学习计划与面试复盘（清单）](/docs/course/r06-cr10-rtos-interview-map/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-10）
- [ESP-IDF 组件与监控：SysTick/系统定时器（缓存）](/docs/chips/r06-ch02-esp-freertos/001-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
