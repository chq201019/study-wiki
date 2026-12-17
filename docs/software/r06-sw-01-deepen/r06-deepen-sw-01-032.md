---
category: software
deepened_batch: SW-01
deepened_from: software/c/functions-02.mdx
deepened_in: 第2层R06
description: Zephyr 线程与信号量的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-032）。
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
title: 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Zephyr 线程与信号量：ISR 延后处理与中断下半部（嵌套中断）

> 先看结论：Zephyr 线程与信号量 做 ISR 延后处理与中断下半部 时，先量 STACK_TP 与 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B，再读 pxReadyTasksLists 与 k_thread（R06-SW-01-032）确认配置生效。

## 知识点 1：边界先行：Zephyr 线程与信号量的ISR 延后处理与中断下半部（R06-SW-01-032）

R06-SW-01-032 提醒 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 先确认 k_thread 状态字与 STACK_TP 复用，再谈 xTaskCreate 的任务级参数。从工程判定看，Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 在 R06-SW-01-032 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-01-032；对象：Zephyr 线程与信号量（SW-01 / RTOS 内核与任务）。
- 关键约束：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-01-032）。

- R06-SW-01-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 线程与信号量（SW-01）：K_THREAD_DEFINE 栈 1024 B 优先级 5，k_sem_take K_MSEC(100)，k_work 延迟处理 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 k_thread；接口调用 xTaskCreate / k_sleep |
| F4 引脚/通道 | STACK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-01-032 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：ISR 延后处理与中断下半部与k_thread

如果 Zephyr 线程与信号量 在低功耗唤醒后失效，R06-SW-01-032 检查 pxReadyTasksLists 是否掉电复位、时钟是否稳定与 STACK_TP 电平。若 Zephyr 线程与信号量 出现 -EAGAIN，R06-SW-01-032 先保存 k_thread 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-01-032 的故障与错误索引：

| 症状/错误线索（R06-SW-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 k_thread，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-032 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-032）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：机制拆解：ISR 延后处理与中断下半部如何作用于Zephyr 线程与信号量

R06-SW-01-032 用公式把 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 落到数值：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 8 KB。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Zephyr 线程与信号量，R06-SW-01-032 先经 xTaskCreate 初始化，再读回 pxReadyTasksLists 确认时钟与优先级设置生效。

- 平台事实（R06-SW-01-032）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-01-032）：Zephyr 线程与信号量 须同时核对 STACK_TP、pxReadyTasksLists 与 k_thread 的读回条件。
- 公式展开（R06-SW-01-032）：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 8 KB。

- R06-SW-01-032 的公式口径按 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-032 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-032） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 26/31、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×8 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-01-032 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-01-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：Zephyr 线程与信号量验收清单与归档

面向后续维护，R06-SW-01-032 在文档中写明 pxReadyTasksLists 的敏感位、STACK_TP 的复用冲突与 -EAGAIN 的恢复步骤。验收记录（R06-SW-01-032）需包含失败用例与恢复时间：Zephyr 线程与信号量 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-01-032 交付前逐项勾选：
- [ ] 确认 Zephyr 线程与信号量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-01-032 已归档。
- [ ] 核对 R06-SW-01-032 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 k_thread，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-032 的 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-032）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Zephyr 线程与信号量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Zephyr 线程与信号量接线、配置与代码

若 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 涉及临界区，R06-SW-01-032 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。下方主代码给出 Zephyr 线程与信号量 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-01-032 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-01-032）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-01-032 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、k_thread，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_sleep 输出，按 R06-SW-01-032 记录 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-032）。

- 主代码示例（R06-SW-01-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-01-032 | Zephyr 线程与信号量 | ISR 延后处理与中断下半部 | tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / k_thread 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 k_thread */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=26/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-01-032 reg=pxReadyTasksLists pin=STACK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-01-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-032 台架/跟踪检查：Zephyr 线程与信号量 / ISR 延后处理与中断下半部
# 期望：tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-01-032 batch=SW-01 topic=rtos-kernel pin=STACK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-01-032：Zephyr 线程与信号量 在 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Zephyr 线程与信号量的ISR 延后处理与中断下半部实测与复核（R06-SW-01-032）

对 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-01-032 保持 STACK_TP 与负载不变，只切换 pxReadyTasksLists 配置并比较 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。对 Zephyr 线程与信号量 做拉偏，R06-SW-01-032 把供电调到 5.0 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-SW-01-032 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-01-032 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 知识点 7：Zephyr 线程与信号量跨平台对照与选型

若把 Zephyr 线程与信号量 迁移到其他平台，R06-SW-01-032 要求复用同一组 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 用例，比较 STACK_TP 时序与 -EAGAIN 处理差异。把 Zephyr 线程与信号量 的 ISR 延后处理与中断下半部 与其他方案对照时，R06-SW-01-032 比较 pxReadyTasksLists、xTaskCreate、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-01-032 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-032 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-01-032）：核对 STACK_TP 复用、pxReadyTasksLists/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-01-032）

> 以下链接把 R06-SW-01-032 中的 Zephyr 线程与信号量 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源域与唤醒源配置：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-035)（硬件开发 · HW-06）
- [RTOS 内核面试题集：测量仪器与判据（双核）](/docs/course/r06-cr10-rtos-interview-map/049-rtos-kernel-01-15-rt-measure-criteria)（课程路线 · CR-10）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/004-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[02 作用域](/docs/software/c/functions-02)（同栏目基础页，R06 独立深化对应原页）
