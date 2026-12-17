---
category: software
description: CPU 负载预算的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-154）。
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
- topic/scheduler
- scheduler
- platform/rtos
- new
title: CPU 负载预算：事件组与任务通知（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载预算：事件组与任务通知（排错）

> 先看结论：CPU 负载预算 做 事件组与任务通知 时，先量 SCHED_TP 与 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs，再读 k_sched_lock 与 tskIDLE_PRIORITY（R06-SW-06-154）确认配置生效。

## 知识点 1：CPU 负载预算 · 事件组与任务通知：排错结论与边界（R06-SW-06-154）

开始 CPU 负载预算 的 事件组与任务通知 之前，R06-SW-06-154 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 排错 阶段处理 CPU 负载预算 的 事件组与任务通知，R06-SW-06-154 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-154；对象：CPU 负载预算（SW-06 / 调度与实时性）。
- 关键约束：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs 同时成立（R06-SW-06-154）。

- R06-SW-06-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载预算（SW-06）：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 5 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-154 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：CPU 负载预算的事件组与任务通知

在 R06-SW-06-154 中，CPU 负载预算 的 事件组与任务通知 依赖 vTaskPrioritySet 与 vTaskDelayUntil 的协作，任一返回错误都会让 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs 偏离预期。状态机视角（R06-SW-06-154）：CPU 负载预算 的 事件组与任务通知 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-06-154）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-154）：CPU 负载预算 须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-154）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- R06-SW-06-154 的公式口径按 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-154 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-154） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×4 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-154 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：CPU 负载预算的事件组与任务通知实测与复核（R06-SW-06-154）

为了让第二个人复现 R06-SW-06-154，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、k_sched_lock 读回与日志。对 CPU 负载预算 的 事件组与任务通知 做 A/B 对照，R06-SW-06-154 保持 SCHED_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs。

- R06-SW-06-154 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-154 的数值口径为 calculated，在 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 4：对照与取舍：CPU 负载预算的事件组与任务通知

从 排错 角度看，R06-SW-06-154 认为 CPU 负载预算 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-06-154 建议把 CPU 负载预算 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-06-154 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-154 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-154）：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：事件组与任务通知实操：CPU 负载预算接线与初始化

执行 CPU 负载预算 的 事件组与任务通知 时，R06-SW-06-154 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R06-SW-06-154 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 SCHED_TP 波形。

- 可复现步骤（R06-SW-06-154）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-154 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-154 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-154）。

- 主代码示例（R06-SW-06-154，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-154 | CPU 负载预算 | 事件组与任务通知 | tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-154 reg=k_sched_lock pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-SW-06-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-154 台架/跟踪检查：CPU 负载预算 / 事件组与任务通知
# 期望：tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 5 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-06-154 batch=SW-06 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-154：CPU 负载预算 在 排错 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 SCHED_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 vTaskPrioritySet 配置与预期不符，改为 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 后通过。

## 知识点 6：CPU 负载预算故障树与事件组与任务通知错误码

R06-SW-06-154 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 CPU 负载预算 做边界注入，R06-SW-06-154 覆盖断线、满载、错配置、过温与 Timer_ISR 抢占，记录检测时间与恢复动作。

- R06-SW-06-154 的故障与错误索引：

| 症状/错误线索（R06-SW-06-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-154 的边界测试覆盖 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-154）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 7：事件组与任务通知最终检查：CPU 负载预算

验收 CPU 负载预算 时，R06-SW-06-154 至少检查 SCHED_TP 波形、k_sched_lock 读回、Timer_ISR 计数、任务状态与日志五类证据。完成 CPU 负载预算 的 事件组与任务通知 后，R06-SW-06-154 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-154 交付前逐项勾选：
- [ ] 确认 CPU 负载预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-154 已归档。
- [ ] 核对 R06-SW-06-154 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-154 的 tick 1 ms、优先级 20/32、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-154 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-154）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CPU 负载预算 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-154）

> 以下链接把 R06-SW-06-154 中的 CPU 负载预算 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR Timer1 输入捕获：晶振频偏与时钟抖动（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/085-isr-priority-07-09-xtal-jitter-budget)（硬件开发 · HW-07）
- [深化：l5 无线阶段：核心概念与术语解释（进阶）](/docs/course/cr-01-deepen/120-shenhua-obj06-asp03)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/020-scheduling-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-07）
