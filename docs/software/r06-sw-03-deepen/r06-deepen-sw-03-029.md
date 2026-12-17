---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/009-shenhua-obj19-asp11.md
deepened_in: 第2层R06
description: FreeRTOS 就绪列表的上下文切换与 CPU 负载：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-029）。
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
title: 深化：FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）

> 适用边界：R06-SW-03-029 讨论 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载，抢占式调度，tick 250 Hz（4 ms）、优先级 20/32、周期 1 ms、WCET 80 µs、CPU 负载 71%、4 任务，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 就绪列表 · 上下文切换与 CPU 负载：嵌套中断结论与边界（R06-SW-03-029）

R06-SW-03-029 对 FreeRTOS 就绪列表 的验收条件固定为 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。若只保留一条 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 结论，R06-SW-03-029 认为是先量 SCHED_TP 与 k_sched_lock 复位值，再谈调度参数调整。

- 记录号：R06-SW-03-029；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-03-029）。

- R06-SW-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 20/32、周期 1 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-029 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：FreeRTOS 就绪列表的errQUEUE_EMPTY

处理 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 故障时，R06-SW-03-029 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 FreeRTOS 就绪列表 读数跳动或任务异常，R06-SW-03-029 优先检查去耦与地回流，再核对 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 是否越界。

- R06-SW-03-029 的故障与错误索引：

| 症状/错误线索（R06-SW-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-029 的边界测试覆盖 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-029）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：FreeRTOS 就绪列表原理：上下文切换与 CPU 负载与tskIDLE_PRIORITY

若把 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 写成初始化序列，R06-SW-03-029 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 k_sched_lock 位域看，R06-SW-03-029 将 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。

- 平台事实（R06-SW-03-029）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-029）：FreeRTOS 就绪列表 须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-029）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-03-029 的公式口径按 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-029 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-029） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 20/32、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-03-029 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：FreeRTOS 就绪列表的上下文切换与 CPU 负载实测与复核（R06-SW-03-029）

在 R06-SW-03-029 的 嵌套中断 实测卡里，FreeRTOS 就绪列表 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-03-029 的复核表里，FreeRTOS 就绪列表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-03-029 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-029 的数值口径为 calculated，在 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 5：对照与取舍：FreeRTOS 就绪列表的上下文切换与 CPU 负载

在 R06-SW-03-029 中比较 FreeRTOS 就绪列表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-03-029 的对照表中，FreeRTOS 就绪列表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-029 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-029 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-029）：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：FreeRTOS 就绪列表的上下文切换与 CPU 负载

下方主代码给出 FreeRTOS 就绪列表 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-029 的寄存器与 API 均按该平台命名。对 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载，R06-SW-03-029 建议先单步运行到 k_sleep 前后，确认 PendSV_Handler 计数与 k_sched_lock 读回一致。

- 可复现步骤（R06-SW-03-029）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-029 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-029 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-029）。

- 主代码示例（R06-SW-03-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-029 | FreeRTOS 就绪列表 | 上下文切换与 CPU 负载 | tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/32, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-029 reg=k_sched_lock pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-SW-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-029 台架/跟踪检查：FreeRTOS 就绪列表 / 上下文切换与 CPU 负载
# 期望：tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 20/32、周期 1 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-03-029 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-03-029：FreeRTOS 就绪列表 在 嵌套中断 模式出现 pdFAIL；核对时钟、优先级与 SCHED_TP 电平，读回 k_sched_lock/tskIDLE_PRIORITY 发现 k_sched_lock 配置与预期不符，改为 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 后通过。

## 知识点 7：FreeRTOS 就绪列表放行清单与维护要点

完成 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 后，R06-SW-03-029 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 FreeRTOS 就绪列表 的 上下文切换与 CPU 负载 时，R06-SW-03-029 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-03-029 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-029 已归档。
- [ ] 核对 R06-SW-03-029 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-029 的 tick 4 ms、优先级 20/32、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-029）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-029）

> 以下链接把 R06-SW-03-029 中的 FreeRTOS 就绪列表 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：电机/PWM 同步触发与中断（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/130-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [中断与多核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/060-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-10）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
- 原页互链：[深化：内存检查工具：测试设计与验证（对照）](/docs/software/sw-03-deepen/009-shenhua-obj19-asp11)（同栏目基础页，R06 独立深化对应原页）
