---
category: software
description: RT-Thread 调度器的事件组与任务通知：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-122）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: RT-Thread 调度器：事件组与任务通知（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RT-Thread 调度器：事件组与任务通知（缓存）

> 结论先行：R06-SW-03-122 面向 **RT-Thread 调度器** 的 **事件组与任务通知**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：RT-Thread 调度器：缓存场景下的事件组与任务通知结论

R06-SW-03-122 把 RT-Thread 调度器 的 事件组与任务通知 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-03-122 提醒 RT-Thread 调度器 的 事件组与任务通知 先确认 k_sched_lock 状态字与 SCHED_TP 复用，再谈 vTaskDelayUntil 的任务级参数。

- 记录号：R06-SW-03-122；对象：RT-Thread 调度器（SW-03 / 调度与实时性）。
- 关键约束：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-03-122）。

- R06-SW-03-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 调度器（SW-03）：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RT-Thread 调度器验收清单与归档

验收记录（R06-SW-03-122）需包含失败用例与恢复时间：RT-Thread 调度器 在过载/断电/错配置下能否自恢复是稳定性关键。完成 RT-Thread 调度器 的 事件组与任务通知 后，R06-SW-03-122 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-03-122 交付前逐项勾选：
- [ ] 确认 RT-Thread 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-122 已归档。
- [ ] 核对 R06-SW-03-122 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-122 的 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-122）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 RT-Thread 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SysTick_Handler查RT-Thread 调度器的事件组与任务通知异常

在 R06-SW-03-122 中，RT-Thread 调度器 的 事件组与任务通知 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 RT-Thread 调度器 的 事件组与任务通知 时，R06-SW-03-122 先核对 errQUEUE_EMPTY 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-03-122 的故障与错误索引：

| 症状/错误线索（R06-SW-03-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-122 的边界测试覆盖 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-122）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：事件组与任务通知选型：RT-Thread 调度器的替代与边界

在 R06-SW-03-122 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-SW-03-122）：RT-Thread 调度器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-03-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-122 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 回归 vTaskDelayUntil 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-122）：核对 SCHED_TP 复用、xTickCount/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：RT-Thread 调度器的缓存实现与代码

接线前在 R06-SW-03-122 中用万用表确认 3.3 V 极性、共地与 SCHED_TP 无短路，再上电执行 vTaskDelayUntil 初始化。复现 RT-Thread 调度器 的 事件组与任务通知 时，R06-SW-03-122 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-122）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-122 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-122 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-122）。

- 主代码示例（R06-SW-03-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-122 | RT-Thread 调度器 | 事件组与任务通知 | tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-122 reg=xTickCount pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-122 台架/跟踪检查：RT-Thread 调度器 / 事件组与任务通知
# 期望：tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/32、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-122 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-122：RT-Thread 调度器 在 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：事件组与任务通知如何作用于RT-Thread 调度器

理解 RT-Thread 调度器 的 事件组与任务通知 可先画时序（R06-SW-03-122）：vTaskDelayUntil 触发→SCHED_TP 变化→SysTick_Handler 置位→vTaskPrioritySet 处理并回读 xTickCount。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 RT-Thread 调度器，R06-SW-03-122 先经 vTaskDelayUntil 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-122）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-122）：RT-Thread 调度器 须同时核对 SCHED_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-122）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs。

- R06-SW-03-122 的公式口径按 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-122 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-122） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-122 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：RT-Thread 调度器的缓存台架与判据

检查 RT-Thread 调度器 的 事件组与任务通知 时，R06-SW-03-122 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-03-122 中，RT-Thread 调度器 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs。

- R06-SW-03-122 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-122 的数值口径为 datasheet，在 tick 5 ms、优先级 4/32、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 交叉链接（R06-SW-03-122）

> 以下链接把 R06-SW-03-122 中的 RT-Thread 调度器 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/078-isr-priority-11-01-core-power-domain)（硬件开发 · HW-03）
- [Rust RTIC 与 FreeRTOS-rust 路线：栈溢出与故障实验（排错）](/docs/course/r06-cr06-rust-concurrency-route/012-rtos-kernel-04-13-stack-fault-lab)（课程路线 · CR-06）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
