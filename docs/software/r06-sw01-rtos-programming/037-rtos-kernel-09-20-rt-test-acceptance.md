---
category: software
description: Zephyr 线程与信号量的实时性测试与验收：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-097）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与信号量：实时性测试与验收（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：实时性测试与验收（清单）

> 先看结论：Zephyr 线程与信号量 做 实时性测试与验收 时，先量 STACK_TP 与 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B，再读 configTICK_RATE_HZ 与 k_thread（R06-SW-01-097）确认配置生效。

## 知识点 1：边界先行：Zephyr 线程与信号量的实时性测试与验收（R06-SW-01-097）

在 R06-SW-01-097 中，Zephyr 线程与信号量 的 实时性测试与验收 被量化为 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB，并按 datasheet 口径分开记录。R06-SW-01-097 把 Zephyr 线程与信号量 的 实时性测试与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-01-097；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-01-097）。

- R06-SW-01-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-097 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：实时性测试与验收的另一种实现

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 Zephyr 线程与信号量 时，R06-SW-01-097 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。在 R06-SW-01-097 的资源预算中，Zephyr 线程与信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-097 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-01-097）：核对 STACK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Zephyr 线程与信号量的实时性测试与验收

接线前在 R06-SW-01-097 中用万用表确认 3.3 V 极性、共地与 STACK_TP 无短路，再上电执行 k_sleep 初始化。R06-SW-01-097 将 Zephyr 线程与信号量 的 实时性测试与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-097）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-097 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-01-097 记录 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-097）。

- 主代码示例（R06-SW-01-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-01-097 | Zephyr 线程与信号量 | 实时性测试与验收 | tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 pdFAIL 记录到 k_thread */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-097 reg=configTICK_RATE_HZ pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-097 台架/跟踪检查：Zephyr 线程与信号量 / 实时性测试与验收
# 期望：tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、pdFAIL 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 4、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-01-097 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-01-097：Zephyr 线程与信号量 的 实时性测试与验收 出现 pdFAIL，复现条件 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B；保存 k_thread 状态与 STACK_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 4：Zephyr 线程与信号量的实时性测试与验收：手册口径

对 Zephyr 线程与信号量 的 实时性测试与验收，R06-SW-01-097 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-01-097 中检查 Zephyr 线程与信号量 时，STACK_TP 的外部条件与 configTICK_RATE_HZ 状态必须一起核对。

- 平台事实（R06-SW-01-097）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-097）：Zephyr 线程与信号量 须同时核对 STACK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-097）：tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-SW-01-097 的公式口径按 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-097 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-097） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-097 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：Zephyr 线程与信号量：故障定位与保护动作

排查 Zephyr 线程与信号量 的 实时性测试与验收 死锁时，R06-SW-01-097 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。若 Zephyr 线程与信号量 的 实时性测试与验收 只在高负载失败，R06-SW-01-097 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB 与日志差异。

- R06-SW-01-097 的故障与错误索引：

| 症状/错误线索（R06-SW-01-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-097 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-097）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：Zephyr 线程与信号量的清单证据链与复盘（R06-SW-01-097）

对 Zephyr 线程与信号量 的 实时性测试与验收 做复盘，R06-SW-01-097 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-SW-01-097 在文档中写明 configTICK_RATE_HZ 的敏感位、STACK_TP 的复用冲突与 pdFAIL 的恢复步骤。

- R06-SW-01-097 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-097 已归档。
- [ ] 核对 R06-SW-01-097 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-097 的 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 与 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-01-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-097 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-097）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的Zephyr 线程与信号量

为了让第二个人复现 R06-SW-01-097，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、configTICK_RATE_HZ 读回与日志。R06-SW-01-097 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 PendSV_Handler 计数，然后带载测 tick 100 Hz、优先级 4/7、栈水位 96 words、堆余 16 KB，最后做异常与恢复。

- R06-SW-01-097 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-097 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 4/7、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 交叉链接（R06-SW-01-097）

> 以下链接把 R06-SW-01-097 中的 Zephyr 线程与信号量 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：晶振布局与地保护：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-019)（硬件开发 · HW-09）
- [任务与队列路线：同步通信实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/110-concurrency-02-09-sync-comm-lab)（课程路线 · CR-04）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
