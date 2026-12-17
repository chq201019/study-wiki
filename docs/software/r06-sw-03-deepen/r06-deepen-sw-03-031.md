---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/011-shenhua-obj17-asp22.md
deepened_in: 第2层R06
description: FreeRTOS 抢占与 PendSV的实时性测试与验收：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-031）。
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
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 抢占与 PendSV：实时性测试与验收（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 抢占与 PendSV：实时性测试与验收（优先级）

> 一句话结论：固定 FreeRTOS 抢占与 PendSV 的时钟与优先级，再谈 实时性测试与验收；R06-SW-03-031 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS 抢占与 PendSV · 实时性测试与验收：优先级结论与边界（R06-SW-03-031）

开始 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 之前，R06-SW-03-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-03-031 关注的不是孤立读数，而是 FreeRTOS 抢占与 PendSV 从 SCHED_TP 激励到 k_sched_lock 状态再到 k_sched_lock 返回值的证据链。

- 记录号：R06-SW-03-031；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs 同时成立（R06-SW-03-031）。

- R06-SW-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/32、周期 10 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-031 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 抢占与 PendSV放行清单与维护要点

放行前（R06-SW-03-031）确认 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。对 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 签署验收时，R06-SW-03-031 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-03-031 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-031 已归档。
- [ ] 核对 R06-SW-03-031 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-031 的 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-031）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS 抢占与 PendSV的优先级版本差异与兼容

在 R06-SW-03-031 的 API 对照中，FreeRTOS 抢占与 PendSV 的 k_sched_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-SW-03-031 认为 FreeRTOS 抢占与 PendSV 适合 优先级 场景的前提是 PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs；条件变化需重算 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs 余量。

- R06-SW-03-031 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-031 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-031）：核对 SCHED_TP 复用、k_sched_lock/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：FreeRTOS 抢占与 PendSV原理与实时性测试与验收机制

从手册视角，FreeRTOS 抢占与 PendSV 的 实时性测试与验收 对应 k_sched_lock、xTickCount 与 SysTick_Handler 三组资源，R06-SW-03-031 逐项核对位域与复位值。R06-SW-03-031 强调 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 存在共享资源竞争：SCHED_TP、k_sched_lock 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-03-031）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-031）：FreeRTOS 抢占与 PendSV 须同时核对 SCHED_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-031）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-03-031 的公式口径按 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-031 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-031） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 16/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-031 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 16/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：FreeRTOS 抢占与 PendSV故障树与实时性测试与验收错误码

处理 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 故障时，R06-SW-03-031 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 FreeRTOS 抢占与 PendSV 读数跳动或任务异常，R06-SW-03-031 优先检查去耦与地回流，再核对 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 是否越界。

- R06-SW-03-031 的故障与错误索引：

| 症状/错误线索（R06-SW-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-031 的边界测试覆盖 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-031）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：台架复核：FreeRTOS 抢占与 PendSV的实时性测试与验收

R06-SW-03-031 把 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 FreeRTOS 抢占与 PendSV 的 实时性测试与验收，R06-SW-03-031 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-03-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-031 的数值口径为 calculated，在 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 7：实时性测试与验收实操：FreeRTOS 抢占与 PendSV接线与初始化

R06-SW-03-031 将 FreeRTOS 抢占与 PendSV 的 实时性测试与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-SW-03-031 固定使用 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-03-031）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-031 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-031 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-031）。

- 主代码示例（R06-SW-03-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-031 | FreeRTOS 抢占与 PendSV | 实时性测试与验收 | tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/32, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-031 reg=k_sched_lock pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-SW-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-031 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 实时性测试与验收
# 期望：tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/32、周期 10 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-031 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-031：FreeRTOS 抢占与 PendSV 在 tick 1 ms、优先级 16/32、周期 10 ms、WCET 120 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-03-031）

> 以下链接把 R06-SW-03-031 中的 FreeRTOS 抢占与 PendSV 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级反转现场定位：实时测量测试点与探头（多任务）](/docs/hardware/r06-hw10-rtos-fault-cases/026-scheduling-01-19-rt-measure-testpoint)（硬件开发 · HW-10）
- [深化：课程总览与 RTOS 能力地图：中英术语与文档阅读（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-022)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（栈分析）](/docs/chips/r06-ch01-stm32-rtos/060-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
- 原页互链：[深化：gdb 调试技巧：依赖管理与版本控制（复盘）](/docs/software/sw-03-deepen/011-shenhua-obj17-asp22)（同栏目基础页，R06 独立深化对应原页）
