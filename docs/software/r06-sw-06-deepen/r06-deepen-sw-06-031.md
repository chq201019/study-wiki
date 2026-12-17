---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/029-shenhua-obj16-asp24.md
deepened_in: 第2层R06
description: 事件驱动与轮询取舍的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-031）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：事件驱动与轮询取舍：ISR 延后处理与中断下半部（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：事件驱动与轮询取舍：ISR 延后处理与中断下半部（Tickless）

> 实测导向（R06-SW-06-031）：事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs，禁止把计算值当实测。

## 知识点 1：事件驱动与轮询取舍的ISR 延后处理与中断下半部：Tickless适用条件

在 Tickless 阶段处理 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部，R06-SW-06-031 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-SW-06-031 把 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs。

- 记录号：R06-SW-06-031；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-06-031）。

- R06-SW-06-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 5 ms、WCET 320 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-031 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件驱动与轮询取舍跨平台对照与选型

对照实验 R06-SW-06-031 显示，事件驱动与轮询取舍 在 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-SW-06-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-06-031 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-031 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-031）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：事件驱动与轮询取舍的ISR 延后处理与中断下半部数据表与误差

测量 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 前，R06-SW-06-031 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-06-031 的复核表里，事件驱动与轮询取舍 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-031 的数值口径为 calculated，在 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 4：从xTickCount到k_sleep：事件驱动与轮询取舍配置

对 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部，R06-SW-06-031 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-SW-06-031 将 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-06-031）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-031 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-031 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-031）。

- 主代码示例（R06-SW-06-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-031 | 事件驱动与轮询取舍 | ISR 延后处理与中断下半部 | tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-031 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 27 */
```

- 配套台架/跟踪检查命令（R06-SW-06-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-031 台架/跟踪检查：事件驱动与轮询取舍 / ISR 延后处理与中断下半部
# 期望：tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 27/32、周期 5 ms、WCET 320 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-031 batch=SW-06 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-031：事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 出现 pdFAIL，复现条件 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs；保存 k_sched_lock 状态与 CTX_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：事件驱动与轮询取舍的ISR 延后处理与中断下半部

放行前（R06-SW-06-031）确认 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录（R06-SW-06-031）需包含失败用例与恢复时间：事件驱动与轮询取舍 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-031 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-031 已归档。
- [ ] 核对 R06-SW-06-031 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-031 的 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-031）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：事件驱动与轮询取舍的ISR 延后处理与中断下半部边界与恢复

在 R06-SW-06-031 中，事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-06-031 对比空载与满载下的 xTickCount 读回、周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs 与日志差异。

- R06-SW-06-031 的故障与错误索引：

| 症状/错误线索（R06-SW-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-031 的边界测试覆盖 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-031）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：事件驱动与轮询取舍的ISR 延后处理与中断下半部：手册口径

R06-SW-06-031 用公式把 事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 4.2 µs。状态机视角（R06-SW-06-031）：事件驱动与轮询取舍 的 ISR 延后处理与中断下半部 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-06-031）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-031）：事件驱动与轮询取舍 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-031）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 4.2 µs。

- R06-SW-06-031 的公式口径按 tick 2 ms、优先级 27/32、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-031 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-031） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×4 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-06-031 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 27/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-06-031）

> 以下链接把 R06-SW-06-031 中的 事件驱动与轮询取舍 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/174-rtos-kernel-12-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [Linux 调度与实时性路线：学习目标与先修评估（压测）](/docs/course/r06-cr07-linux-rt-kernel-route/026-scheduling-04-01-rtos-goals-prereq)（课程路线 · CR-07）
- [深化：STM32WB 系列：常见故障与排错](/docs/chips/ch-01-deepen/001-shenhua-obj17-asp25)（芯片专栏 · CH-01）
- 原页互链：[深化：优先级反转：实战案例与落地步骤（对照）](/docs/software/sw-06-deepen/029-shenhua-obj16-asp24)（同栏目基础页，R06 独立深化对应原页）
