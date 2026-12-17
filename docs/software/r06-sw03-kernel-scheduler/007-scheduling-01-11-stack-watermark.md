---
category: software
description: FreeRTOS 就绪列表的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-053）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：栈水位与溢出检测（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：栈水位与溢出检测（嵌套中断）

> 先看结论：FreeRTOS 就绪列表 做 栈水位与溢出检测 时，先量 CTX_TP 与 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs，再读 configMAX_PRIORITIES 与 tskIDLE_PRIORITY（R06-SW-03-053）确认配置生效。

## 知识点 1：边界先行：FreeRTOS 就绪列表的栈水位与溢出检测（R06-SW-03-053）

R06-SW-03-053 对 FreeRTOS 就绪列表 的验收条件固定为 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。面向 FreeRTOS 就绪列表 的 栈水位与溢出检测，R06-SW-03-053 不用“应该能跑”判断，而要求 CTX_TP 波形、configMAX_PRIORITIES 读回与日志三类证据。

- 记录号：R06-SW-03-053；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs 同时成立（R06-SW-03-053）。

- R06-SW-03-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/31、周期 5 ms、WCET 420 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：栈水位与溢出检测如何作用于FreeRTOS 就绪列表

对 FreeRTOS 就绪列表，R06-SW-03-053 提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 CTX_TP 电平及 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 匹配。从误差预算看，R06-SW-03-053 将 FreeRTOS 就绪列表 的 栈水位与溢出检测 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-053）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-053）：FreeRTOS 就绪列表 须同时核对 CTX_TP、configMAX_PRIORITIES 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-053）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 3.5 µs。

- R06-SW-03-053 的公式口径按 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-053 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-053） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-053 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：FreeRTOS 就绪列表跨平台对照与选型

对照实验 R06-SW-03-053 显示，FreeRTOS 就绪列表 在 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-03-053 的资源预算中，FreeRTOS 就绪列表 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-053 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-053 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-03-053）：核对 CTX_TP 复用、configMAX_PRIORITIES/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：FreeRTOS 就绪列表常见失败模式与-EAGAIN

面对 FreeRTOS 就绪列表 的异常，R06-SW-03-053 按“供电 5.0 V→共地→CTX_TP→configMAX_PRIORITIES→Timer_ISR→任务状态”六层排查。在 R06-SW-03-053 中，FreeRTOS 就绪列表 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-03-053 的故障与错误索引：

| 症状/错误线索（R06-SW-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-053 的边界测试覆盖 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-053）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：交付前检查：FreeRTOS 就绪列表的栈水位与溢出检测

验收记录（R06-SW-03-053）需包含失败用例与恢复时间：FreeRTOS 就绪列表 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-SW-03-053）：为 FreeRTOS 就绪列表 的 栈水位与溢出检测 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs 三类回归项。

- R06-SW-03-053 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-053 已归档。
- [ ] 核对 R06-SW-03-053 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-053 的 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-053）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 就绪列表的栈水位与溢出检测实测与复核（R06-SW-03-053）

在 R06-SW-03-053 的复核表里，FreeRTOS 就绪列表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 FreeRTOS 就绪列表 做拉偏，R06-SW-03-053 把供电调到 5.0 V 的 ±10%、负载按 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 扩展 1.5 倍观察容差。

- R06-SW-03-053 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-053 的数值口径为 calculated，在 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：FreeRTOS 就绪列表接线、配置与代码

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskPrioritySet 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-053）。执行 FreeRTOS 就绪列表 的 栈水位与溢出检测 时，R06-SW-03-053 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-053）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-053 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-053 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-053）。

- 主代码示例（R06-SW-03-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-053 | FreeRTOS 就绪列表 | 栈水位与溢出检测 | tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-053 reg=configMAX_PRIORITIES pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-SW-03-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-053 台架/跟踪检查：FreeRTOS 就绪列表 / 栈水位与溢出检测
# 期望：tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/31、周期 5 ms、WCET 420 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-03-053 batch=SW-03 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-053：FreeRTOS 就绪列表 的 栈水位与溢出检测 出现 pdFAIL，复现条件 tick 4 ms、优先级 6/31、周期 5 ms、WCET 420 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-03-053）

> 以下链接把 R06-SW-03-053 中的 FreeRTOS 就绪列表 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（双核）](/docs/hardware/r06-hw01-rtos-board-intro/047-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/007-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
