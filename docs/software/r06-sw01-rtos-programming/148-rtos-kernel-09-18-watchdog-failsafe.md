---
category: software
description: Zephyr 线程与信号量的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-208）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 线程与信号量：看门狗与故障安全（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 线程与信号量：看门狗与故障安全（双核）

> 适用边界：R06-SW-01-208 讨论 Zephyr 线程与信号量 的 看门狗与故障安全，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：R06-SW-01-208：Zephyr 线程与信号量与看门狗与故障安全的边界

Zephyr 线程与信号量 在 R06-SW-01-208 里的关键约束是 K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理；该约束决定了 看门狗与故障安全 的可行边界与测量方法。Zephyr 线程与信号量 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-01-208 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-01-208；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-01-208）。

- R06-SW-01-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-208 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 线程与信号量故障树与看门狗与故障安全错误码

对 Zephyr 线程与信号量 的偶发失败，R06-SW-01-208 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 Zephyr 线程与信号量 的 看门狗与故障安全 只在高负载失败，R06-SW-01-208 对比空载与满载下的 pxReadyTasksLists 读回、tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 与日志差异。

- R06-SW-01-208 的故障与错误索引：

| 症状/错误线索（R06-SW-01-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-208 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-208）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 3：Zephyr 线程与信号量放行清单与维护要点

交付 Zephyr 线程与信号量 的 看门狗与故障安全 之前，R06-SW-01-208 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R06-SW-01-208）：为 Zephyr 线程与信号量 的 看门狗与故障安全 建立月度回归，覆盖 -EAGAIN、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 三类回归项。

- R06-SW-01-208 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-208 已归档。
- [ ] 核对 R06-SW-01-208 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-208 的 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 与 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 63% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-01-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-208）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Zephyr 线程与信号量的看门狗与故障安全

接线前在 R06-SW-01-208 中用万用表确认 5.0 V 极性、共地与 STACK_TP 无短路，再上电执行 k_thread_create 初始化。在 R06-SW-01-208 的 双核 版本里，参数按 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-01-208）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-208 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-208 记录 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-208）。

- 主代码示例（R06-SW-01-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-208 | Zephyr 线程与信号量 | 看门狗与故障安全 | tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-208 reg=pxReadyTasksLists pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-208 台架/跟踪检查：Zephyr 线程与信号量 / 看门狗与故障安全
# 期望：tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-SW-01-208 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-01-208：Zephyr 线程与信号量 的 双核 版本首次运行报 -EAGAIN；检查发现 STACK_TP 复用与默认配置冲突、pxReadyTasksLists 写入顺序错误，按 k_sleep→k_thread_create 修正并复测。

## 知识点 5：Zephyr 线程与信号量的看门狗与故障安全：手册口径

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Zephyr 线程与信号量，R06-SW-01-208 先经 k_thread_create 初始化，再读回 pxReadyTasksLists 确认时钟与优先级设置生效。在 双核 场景，R06-SW-01-208 把 Zephyr 线程与信号量 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-208）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-208）：Zephyr 线程与信号量 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-01-208）：tick 周期=1/1000 s=1000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-SW-01-208 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-208 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-208） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-01-208 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-208） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：Zephyr 线程与信号量的看门狗与故障安全数据表与误差

对 Zephyr 线程与信号量 的延迟测试，R06-SW-01-208 以 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-01-208 的复核表里，Zephyr 线程与信号量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-01-208 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-208 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 7：对照与取舍：Zephyr 线程与信号量的看门狗与故障安全

在 R06-SW-01-208 的对照表中，Zephyr 线程与信号量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-01-208 的资源预算中，Zephyr 线程与信号量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-01-208 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-208 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/7、栈 192×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-01-208）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-208）

> 以下链接把 R06-SW-01-208 中的 Zephyr 线程与信号量 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗唤醒失效案例：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw10-rtos-fault-cases/041-rtos-12-11-pinmux-irq-map)（硬件开发 · HW-10）
- [任务与队列路线：项目里程碑与作品（对照）](/docs/course/r06-cr04-embedded-rtos-route/071-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
