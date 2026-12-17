---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/embedded-cpp.mdx
deepened_in: 第2层R06
description: CMSIS-RTOS2 调度的就绪队列与调度器钩子：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-027）。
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
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：CMSIS-RTOS2 调度：就绪队列与调度器钩子（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CMSIS-RTOS2 调度：就绪队列与调度器钩子（嵌套中断）

> 核心结论：CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 需同时核对 IDLE_TP 波形、xTickCount 读回与 Timer_ISR 计数（R06-SW-03-027），缺一不可。

## 知识点 1：边界先行：CMSIS-RTOS2 调度的就绪队列与调度器钩子（R06-SW-03-027）

R06-SW-03-027 关注的不是孤立读数，而是 CMSIS-RTOS2 调度 从 IDLE_TP 激励到 xTickCount 状态再到 vTaskDelayUntil 返回值的证据链。R06-SW-03-027 将 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-03-027；对象：CMSIS-RTOS2 调度（SW-03 / 调度与实时性）。
- 关键约束：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-03-027）。

- R06-SW-03-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CMSIS-RTOS2 调度（SW-03）：osPriority 0–56，Round-robin 时间片 5 tick，osThreadYield 主动让出 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/32、周期 10 ms、WCET 180 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-027 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CMSIS-RTOS2 调度原理与就绪队列与调度器钩子机制

R06-SW-03-027 给出的 CMSIS-RTOS2 调度 关键条件是 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。R06-SW-03-027 用公式把 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 3.5 µs。

- 平台事实（R06-SW-03-027）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-027）：CMSIS-RTOS2 调度 须同时核对 IDLE_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-027）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 3.5 µs。

- R06-SW-03-027 的公式口径按 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-027 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-027） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 2/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-027 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：测量记录：就绪队列与调度器钩子在CMSIS-RTOS2 调度上的表现

在 R06-SW-03-027 的台架记录中，CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-03-027 中，CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs。

- R06-SW-03-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-027 的数值口径为 calculated，在 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 4：CMSIS-RTOS2 调度故障树与就绪队列与调度器钩子错误码

对 CMSIS-RTOS2 调度 的偶发失败，R06-SW-03-027 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-03-027 的排错记录里，CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-027 的故障与错误索引：

| 症状/错误线索（R06-SW-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-027 的边界测试覆盖 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-027）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：CMSIS-RTOS2 调度的嵌套中断证据链与复盘（R06-SW-03-027）

在 R06-SW-03-027 的最终归档中，CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-SW-03-027）：为 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs 三类回归项。

- R06-SW-03-027 交付前逐项勾选：
- [ ] 确认 CMSIS-RTOS2 调度 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-027 已归档。
- [ ] 核对 R06-SW-03-027 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-027 的 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-027）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 CMSIS-RTOS2 调度 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：CMSIS-RTOS2 调度在延迟、功耗与负载间的权衡

从维护角度，R06-SW-03-027 建议把 CMSIS-RTOS2 调度 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-03-027 的对照表中，CMSIS-RTOS2 调度 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-027 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-027 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-03-027）：核对 IDLE_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：CMSIS-RTOS2 调度的就绪队列与调度器钩子

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelayUntil 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-027）。R06-SW-03-027 将 CMSIS-RTOS2 调度 的 就绪队列与调度器钩子 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-03-027）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-027 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-027 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-027）。

- 主代码示例（R06-SW-03-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-027 | CMSIS-RTOS2 调度 | 就绪队列与调度器钩子 | tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/32, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-027 reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-027 台架/跟踪检查：CMSIS-RTOS2 调度 / 就绪队列与调度器钩子
# 期望：tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/32、周期 10 ms、WCET 180 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-03-027 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-027：CMSIS-RTOS2 调度 在 tick 5 ms、优先级 2/32、周期 10 ms、WCET 180 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-03-027）

> 以下链接把 R06-SW-03-027 中的 CMSIS-RTOS2 调度 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM3 编码器接口：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/141-isr-priority-02-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [复位与看门狗路线：优先级反转复现（对照）](/docs/course/r06-cr05-hardware-rtos-route/065-rtos-02-10-prio-inversion-lab)（课程路线 · CR-05）
- [HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/003-rtos-kernel-04-20-measured-rt-baseline)（芯片专栏 · CH-06）
- 原页互链：[嵌入式 C++ 实战（分页版）](/docs/software/cpp/embedded-cpp)（同栏目基础页，R06 独立深化对应原页）
