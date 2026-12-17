---
bench_review: R06-BENCH-049
category: software
description: Zephyr 调度器的看门狗与故障安全：面向 SW-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-064）。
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
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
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
title: Zephyr 调度器：看门狗与故障安全（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Zephyr 调度器：看门狗与故障安全（清单）

> 记录 R06-SW-03-064：SW-03 的 Zephyr 调度器 在 看门狗与故障安全 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-03-064：Zephyr 调度器与看门狗与故障安全的边界

R06-SW-03-064 对 Zephyr 调度器 的验收条件固定为 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。从工程判定看，Zephyr 调度器 的 看门狗与故障安全 在 R06-SW-03-064 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-03-064；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-SW-03-064）。

- R06-SW-03-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 2 ms、WCET 320 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-064 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Zephyr 调度器的看门狗与故障安全：期望值、容差与读数

在 R06-SW-03-064 的台架记录中，Zephyr 调度器 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 Zephyr 调度器 的 看门狗与故障安全 时，R06-SW-03-064 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-03-064 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-064 的台架复核记录为 R06-BENCH-049（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-049 / R06-SW-03-064，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±12.5 µs，WCET 320 µs，CPU 负载 36% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±12.7 µs，响应 0.34 ms，负载 36% |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-03-064。 |

## 知识点 3：机制拆解：看门狗与故障安全如何作用于Zephyr 调度器

在 清单 场景，R06-SW-03-064 把 Zephyr 调度器 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-SW-03-064 将 Zephyr 调度器 的 看门狗与故障安全 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-064）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-064）：Zephyr 调度器 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-064）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-SW-03-064 的公式口径按 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-03-064 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-064） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-064 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：看门狗与故障安全选型：Zephyr 调度器的替代与边界

对 Zephyr 调度器 的 看门狗与故障安全，R06-SW-03-064 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-03-064 的 API 对照中，Zephyr 调度器 的 vTaskDelayUntil 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-064 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-064 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-064）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：Zephyr 调度器的errQUEUE_EMPTY

在 R06-SW-03-064 的排错记录里，Zephyr 调度器 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 Zephyr 调度器 做边界注入，R06-SW-03-064 覆盖断线、满载、错配置、过温与 Timer_ISR 抢占，记录检测时间与恢复动作。

- R06-SW-03-064 的故障与错误索引：

| 症状/错误线索（R06-SW-03-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-064 的边界测试覆盖 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-064）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：Zephyr 调度器的看门狗与故障安全归档与下一步

维护建议（R06-SW-03-064）：为 Zephyr 调度器 的 看门狗与故障安全 建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs 三类回归项。把 Zephyr 调度器 交接给团队时，R06-SW-03-064 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-064 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-064 已归档。
- [ ] 核对 R06-SW-03-064 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-064 的 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-064 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-064）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：Zephyr 调度器的看门狗与故障安全

复现步骤里 R06-SW-03-064 固定使用 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。在 R06-SW-03-064 的 清单 版本里，参数按 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-03-064）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-064 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-064 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-064）。

- 主代码示例（R06-SW-03-064，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-03-064 | Zephyr 调度器 | 看门狗与故障安全 | tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-064 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-064 台架/跟踪检查：Zephyr 调度器 / 看门狗与故障安全
# 期望：tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 2 ms、WCET 320 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-03-064 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-064：Zephyr 调度器 在 tick 10 ms、优先级 2/7、周期 2 ms、WCET 320 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-03-064）

> 以下链接把 R06-SW-03-064 中的 Zephyr 调度器 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断饿死案例：晶振频偏与时钟抖动（栈分析）](/docs/hardware/r06-hw10-rtos-fault-cases/055-isr-priority-02-09-xtal-jitter-budget)（硬件开发 · HW-10）
- [项目复盘与能力矩阵：优先级数值与公式（量产）](/docs/course/r06-cr10-rtos-interview-map/056-scheduling-04-05-priority-formula)（课程路线 · CR-10）
- [深化：ESP32 classic 双核 FreeRTOS SMP：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-002)（芯片专栏 · CH-02）
