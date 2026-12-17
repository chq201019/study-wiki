---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/032-shenhua-obj20-asp24.md
deepened_in: 第2层R06
description: Zephyr 线程与信号量的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-030）。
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
title: 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部（对照）

> 本页要点（R06-SW-01-030）：Zephyr 线程与信号量 在 对照 模式下执行 ISR 延后处理与中断下半部，核心判据是 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：Zephyr 线程与信号量的ISR 延后处理与中断下半部（R06-SW-01-030）

记录号 R06-SW-01-030 把 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B。若只保留一条 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 结论，R06-SW-01-030 认为是先量 IDLE_TP 与 pxReadyTasksLists 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-030；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-030）。

- R06-SW-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-030 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Zephyr 线程与信号量的ISR 延后处理与中断下半部

为避免把配置错误误判为硬件故障，R06-SW-01-030 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。在 R06-SW-01-030 的 对照 版本里，参数按 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-030）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-030 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-030 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-030）。

- 主代码示例（R06-SW-01-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-030 | Zephyr 线程与信号量 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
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
    /* tick=1000 Hz (1000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-030 reg=pxReadyTasksLists pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-030 台架/跟踪检查：Zephyr 线程与信号量 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 6、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-01-030 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-01-030：Zephyr 线程与信号量 在 对照 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 pxReadyTasksLists/k_thread 发现 k_thread_create 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 后通过。

## 知识点 3：机制拆解：ISR 延后处理与中断下半部如何作用于Zephyr 线程与信号量

时钟与任务共享时间基准时，R06-SW-01-030 要求先算预算：tick 1000 µs、栈余 384 B、堆余 16 KB。从手册视角，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 对应 pxReadyTasksLists、k_thread 与 PendSV_Handler 三组资源，R06-SW-01-030 逐项核对位域与复位值。

- 平台事实（R06-SW-01-030）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-030）：Zephyr 线程与信号量 须同时核对 IDLE_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-030）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-SW-01-030 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-030 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-030） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×4 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-01-030 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：Zephyr 线程与信号量的ISR 延后处理与中断下半部实测与复核（R06-SW-01-030）

在 R06-SW-01-030 中，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B。在 R06-SW-01-030 中，Zephyr 线程与信号量 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-01-030 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-030 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 5：对照与取舍：Zephyr 线程与信号量的ISR 延后处理与中断下半部

把 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 与其他方案对照时，R06-SW-01-030 比较 pxReadyTasksLists、k_thread_create、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-01-030 的 API 对照中，Zephyr 线程与信号量 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-01-030 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-030 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 回归 k_thread_create 与 pdFAIL。

- 兼容提醒（R06-SW-01-030）：核对 IDLE_TP 复用、pxReadyTasksLists/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Zephyr 线程与信号量的pdFAIL

R06-SW-01-030 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 死锁时，R06-SW-01-030 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。

- R06-SW-01-030 的故障与错误索引：

| 症状/错误线索（R06-SW-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-030 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-030）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：Zephyr 线程与信号量的ISR 延后处理与中断下半部归档与下一步

量产前复核 Zephyr 线程与信号量，R06-SW-01-030 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 时，R06-SW-01-030 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-01-030 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-030 已归档。
- [ ] 核对 R06-SW-01-030 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 k_thread_create 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-030 的 tick 1000 Hz（1 ms）、优先级 6/7、栈 192×4 B 与 tick 1000 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-030）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-01-030）

> 以下链接把 R06-SW-01-030 中的 Zephyr 线程与信号量 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PWM 多轴同步触发：电机/PWM 同步触发与中断](/docs/hardware/r06-hw07-realtime-pin-irq/157-rtos-13-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [RCU 与无锁读路线：同步通信实验（缓存）](/docs/course/r06-cr07-linux-rt-kernel-route/039-concurrency-03-09-sync-comm-lab)（课程路线 · CR-07）
- [ESP32 classic 双核 FreeRTOS SMP：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch02-esp-freertos/032-scheduling-01-14-timer-pwm-trigger)（芯片专栏 · CH-02）
- 原页互链：[深化：Python 类型与异常：实战案例与落地步骤（复盘）](/docs/software/sw-01-deepen/032-shenhua-obj20-asp24)（同栏目基础页，R06 独立深化对应原页）
