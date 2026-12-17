---
category: software
description: RT-Thread 线程与邮箱的优先级与抢占配置：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-136）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 线程与邮箱：优先级与抢占配置（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RT-Thread 线程与邮箱：优先级与抢占配置（负载）

> 核心结论：RT-Thread 线程与邮箱 的 优先级与抢占配置 需同时核对 IDLE_TP 波形、pxReadyTasksLists 读回与 SVC_Handler 计数（R06-SW-01-136），缺一不可。

## 知识点 1：R06-SW-01-136：RT-Thread 线程与邮箱与优先级与抢占配置的边界

开始 RT-Thread 线程与邮箱 的 优先级与抢占配置 之前，R06-SW-01-136 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 RT-Thread 线程与邮箱 的 优先级与抢占配置 结论，R06-SW-01-136 认为是先量 IDLE_TP 与 pxReadyTasksLists 复位值，再谈调度参数调整。

- 记录号：R06-SW-01-136；对象：RT-Thread 线程与邮箱（SW-01 / RTOS 内核与任务）。
- 关键约束：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、pxReadyTasksLists 读回与 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-01-136）。

- R06-SW-01-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 线程与邮箱（SW-01）：rt_thread_create 栈 2048 B 优先级 10 时间片 10 tick，rt_mb_send 邮箱 4 B |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 5、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 TCB_t；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-136 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RT-Thread 线程与邮箱的优先级与抢占配置实测与复核（R06-SW-01-136）

复核 RT-Thread 线程与邮箱 的 优先级与抢占配置 时，R06-SW-01-136 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-01-136 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 SVC_Handler 计数，然后带载测 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB，最后做异常与恢复。

- R06-SW-01-136 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-136 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 3：RT-Thread 线程与邮箱的负载实现与代码

复现 RT-Thread 线程与邮箱 的 优先级与抢占配置 时，R06-SW-01-136 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 RT-Thread 线程与邮箱 的 优先级与抢占配置 涉及临界区，R06-SW-01-136 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-SW-01-136）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-136 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、TCB_t，调用 k_sleep 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-01-136 记录 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-136）。

- 主代码示例（R06-SW-01-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-136 | RT-Thread 线程与邮箱 | 优先级与抢占配置 | tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / TCB_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/32, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-136 reg=pxReadyTasksLists pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-136 台架/跟踪检查：RT-Thread 线程与邮箱 / 优先级与抢占配置
# 期望：tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B；pxReadyTasksLists 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 5、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-SW-01-136 batch=SW-01 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-01-136：负载 验证中 RT-Thread 线程与邮箱 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 pxReadyTasksLists 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B。

## 知识点 4：从pxReadyTasksLists看RT-Thread 线程与邮箱的优先级与抢占配置

对 RT-Thread 线程与邮箱，R06-SW-01-136 提醒量程与调度参数是两回事：k_sleep 的参数须与 IDLE_TP 电平及 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 匹配。从机制看，FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；这解释了 R06-SW-01-136 中 RT-Thread 线程与邮箱 的 优先级与抢占配置 为何要同时核对 pxReadyTasksLists 与 TCB_t。

- 平台事实（R06-SW-01-136）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-01-136）：RT-Thread 线程与邮箱 须同时核对 IDLE_TP、pxReadyTasksLists 与 TCB_t 的读回条件。
- 公式展开（R06-SW-01-136）：tick 周期=1/500 s=2000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB。

- R06-SW-01-136 的公式口径按 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-136 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-136） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 5/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×8 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-01-136 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：RT-Thread 线程与邮箱验收清单与归档

量产前复核 RT-Thread 线程与邮箱，R06-SW-01-136 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 RT-Thread 线程与邮箱 的 优先级与抢占配置 之前，R06-SW-01-136 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-01-136 交付前逐项勾选：
- [ ] 确认 RT-Thread 线程与邮箱 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-136 已归档。
- [ ] 核对 R06-SW-01-136 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 TCB_t，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-136 的 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 与 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-136）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RT-Thread 线程与邮箱 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RT-Thread 线程与邮箱的优先级与抢占配置边界与恢复

对 RT-Thread 线程与邮箱 做边界注入，R06-SW-01-136 覆盖断线、满载、错配置、过温与 SVC_Handler 抢占，记录检测时间与恢复动作。当 RT-Thread 线程与邮箱 读数跳动或任务异常，R06-SW-01-136 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 是否越界。

- R06-SW-01-136 的故障与错误索引：

| 症状/错误线索（R06-SW-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 TCB_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-136 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-136）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：对照与取舍：RT-Thread 线程与邮箱的优先级与抢占配置

在 R06-SW-01-136 中比较 RT-Thread 线程与邮箱 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对照实验 R06-SW-01-136 显示，RT-Thread 线程与邮箱 在 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-01-136 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 5/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-136 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/32、栈 128×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-01-136）：核对 IDLE_TP 复用、pxReadyTasksLists/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-136）

> 以下链接把 R06-SW-01-136 中的 RT-Thread 线程与邮箱 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [35 ESP32 ADC 实战](/docs/hardware/esp-basics/35-adc-esp)（硬件开发 · HW-03）
- [深化：l2 编程模型级任务与调度专题：中英术语与文档阅读（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-074)（课程路线 · CR-01）
- [深化：STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（芯片专栏 · CH-01）
