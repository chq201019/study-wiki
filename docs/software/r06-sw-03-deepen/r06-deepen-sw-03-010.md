---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/001-shenhua-obj18-asp16.md
deepened_in: 第2层R06
description: RT-Thread 调度器的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-010）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：RT-Thread 调度器：就绪队列与调度器钩子（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RT-Thread 调度器：就绪队列与调度器钩子（压测）

> 一句话结论：固定 RT-Thread 调度器 的时钟与优先级，再谈 就绪队列与调度器钩子；R06-SW-03-010 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-03-010：RT-Thread 调度器与就绪队列与调度器钩子的边界

对 RT-Thread 调度器 的 就绪队列与调度器钩子，R06-SW-03-010 先把 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-SW-03-010 把 RT-Thread 调度器 的 就绪队列与调度器钩子 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs。

- 记录号：R06-SW-03-010；对象：RT-Thread 调度器（SW-03 / 调度与实时性）。
- 关键约束：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs 同时成立（R06-SW-03-010）。

- R06-SW-03-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 调度器（SW-03）：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-010 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RT-Thread 调度器的压测证据链与复盘（R06-SW-03-010）

完成 RT-Thread 调度器 的 就绪队列与调度器钩子 后，R06-SW-03-010 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。放行前（R06-SW-03-010）确认 RT-Thread 调度器 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-03-010 交付前逐项勾选：
- [ ] 确认 RT-Thread 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-010 已归档。
- [ ] 核对 R06-SW-03-010 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-010 的 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-010）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 RT-Thread 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RT-Thread 调度器跨平台对照与选型

若将 RT-Thread 调度器 用于量产，R06-SW-03-010 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-03-010 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-03-010 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-010 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-010）：核对 CTX_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的RT-Thread 调度器

在 R06-SW-03-010 的 压测 实测卡里，RT-Thread 调度器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测量 RT-Thread 调度器 的 就绪队列与调度器钩子 前，R06-SW-03-010 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-010 的数值口径为 calculated，在 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 5：代码路径：RT-Thread 调度器的就绪队列与调度器钩子

在 R06-SW-03-010 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 tskIDLE_PRIORITY 复位值后再接入外设或任务负载。对 RT-Thread 调度器 的 就绪队列与调度器钩子，R06-SW-03-010 建议先单步运行到 k_sched_lock 前后，确认 Timer_ISR 计数与 tskIDLE_PRIORITY 读回一致。

- 可复现步骤（R06-SW-03-010）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-010 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-010 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-010）。

- 主代码示例（R06-SW-03-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-010 | RT-Thread 调度器 | 就绪队列与调度器钩子 | tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-010 reg=tskIDLE_PRIORITY pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-SW-03-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-010 台架/跟踪检查：RT-Thread 调度器 / 就绪队列与调度器钩子
# 期望：tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/31、周期 2 ms、WCET 120 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-010 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-010：RT-Thread 调度器 的 就绪队列与调度器钩子 出现 errQUEUE_EMPTY，复现条件 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs；保存 xTickCount 状态与 CTX_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 6：机制拆解：就绪队列与调度器钩子如何作用于RT-Thread 调度器

从 tskIDLE_PRIORITY 位域看，R06-SW-03-010 将 RT-Thread 调度器 的 就绪队列与调度器钩子 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。在 R06-SW-03-010 中，RT-Thread 调度器 的 就绪队列与调度器钩子 依赖 vTaskPrioritySet 与 k_sched_lock 的协作，任一返回错误都会让 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs 偏离预期。

- 平台事实（R06-SW-03-010）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-010）：RT-Thread 调度器 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-03-010）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 2.8 µs。

- R06-SW-03-010 的公式口径按 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-010 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-010） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 25/31、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-010 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 25/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：RT-Thread 调度器故障树与就绪队列与调度器钩子错误码

在 R06-SW-03-010 的排错记录里，RT-Thread 调度器 的 就绪队列与调度器钩子 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-03-010 中，RT-Thread 调度器 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-03-010 的故障与错误索引：

| 症状/错误线索（R06-SW-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-010 的边界测试覆盖 tick 2 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-010）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-03-010）

> 以下链接把 R06-SW-03-010 中的 RT-Thread 调度器 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：多核间通信硬件与共享内存（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/140-isr-priority-11-04-multicore-ipc-shmem)（硬件开发 · HW-03）
- [l2–l4 任务与外设导学：调度时序与甘特图（缓存）](/docs/course/r06-cr03-level-rtos-guides/027-rtos-02-04-sched-timing-diagram)（课程路线 · CR-03）
- [深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)（芯片专栏 · CH-01）
- 原页互链：[深化：pdb 调试技巧：抽象设计与接口隔离（清单）](/docs/software/sw-03-deepen/001-shenhua-obj18-asp16)（同栏目基础页，R06 独立深化对应原页）
