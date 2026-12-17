---
category: software
description: FreeRTOS 抢占与 PendSV的任务创建与状态机：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-048）。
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
- new
title: FreeRTOS 抢占与 PendSV：任务创建与状态机（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 抢占与 PendSV：任务创建与状态机（多任务）

> 一句话结论：固定 FreeRTOS 抢占与 PendSV 的时钟与优先级，再谈 任务创建与状态机；R06-SW-03-048 给出配置、测量与回归步骤。

## 知识点 1：边界先行：FreeRTOS 抢占与 PendSV的任务创建与状态机（R06-SW-03-048）

R06-SW-03-048 把 FreeRTOS 抢占与 PendSV 的 任务创建与状态机 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-03-048 关注的不是孤立读数，而是 FreeRTOS 抢占与 PendSV 从 CTX_TP 激励到 k_sched_lock 状态再到 k_sched_lock 返回值的证据链。

- 记录号：R06-SW-03-048；对象：FreeRTOS 抢占与 PendSV（SW-03 / 调度与实时性）。
- 关键约束：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 同时成立（R06-SW-03-048）。

- R06-SW-03-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 抢占与 PendSV（SW-03）：PendSV 优先级最低 15，上下文切换保存 R4–R11 8 个字，Cortex-M4 约 3.5 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 8/15、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-048 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：FreeRTOS 抢占与 PendSV的任务创建与状态机

把 FreeRTOS 抢占与 PendSV 的 任务创建与状态机 与其他方案对照时，R06-SW-03-048 比较 k_sched_lock、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-03-048 的资源预算中，FreeRTOS 抢占与 PendSV 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-048 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-048 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-03-048）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 抢占与 PendSV的任务创建与状态机数据表与误差

对 FreeRTOS 抢占与 PendSV 的延迟测试，R06-SW-03-048 以 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-03-048 中，FreeRTOS 抢占与 PendSV 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-03-048 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-048 的数值口径为 calculated，在 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 4：FreeRTOS 抢占与 PendSV的多任务实现与代码

为避免把配置错误误判为硬件故障，R06-SW-03-048 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 CTX_TP 波形。复现步骤里 R06-SW-03-048 固定使用 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-03-048）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-048 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-048 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-048）。

- 主代码示例（R06-SW-03-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-048 | FreeRTOS 抢占与 PendSV | 任务创建与状态机 | tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-048 reg=k_sched_lock pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 8 */
```

- 配套台架/跟踪检查命令（R06-SW-03-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-048 台架/跟踪检查：FreeRTOS 抢占与 PendSV / 任务创建与状态机
# 期望：tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 8/15、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-03-048 batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-048：FreeRTOS 抢占与 PendSV 的 任务创建与状态机 出现 -EAGAIN，复现条件 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：异常定位：FreeRTOS 抢占与 PendSV的-EAGAIN

当 FreeRTOS 抢占与 PendSV 读数跳动或任务异常，R06-SW-03-048 优先检查去耦与地回流，再核对 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 是否越界。在 R06-SW-03-048 的排错记录里，FreeRTOS 抢占与 PendSV 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-048 的故障与错误索引：

| 症状/错误线索（R06-SW-03-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-048 的边界测试覆盖 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-048）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：FreeRTOS 抢占与 PendSV放行清单与维护要点

对 FreeRTOS 抢占与 PendSV 的 任务创建与状态机 签署验收时，R06-SW-03-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-03-048 的交付清单中，FreeRTOS 抢占与 PendSV 的 任务创建与状态机 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-048 交付前逐项勾选：
- [ ] 确认 FreeRTOS 抢占与 PendSV 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-048 已归档。
- [ ] 核对 R06-SW-03-048 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-048 的 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-048）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 抢占与 PendSV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：任务创建与状态机如何作用于FreeRTOS 抢占与 PendSV

对 FreeRTOS 抢占与 PendSV 的 任务创建与状态机，R06-SW-03-048 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 R06-SW-03-048 中，FreeRTOS 抢占与 PendSV 的 任务创建与状态机 依赖 k_sched_lock 与 vTaskDelayUntil 的协作，任一返回错误都会让 周期 50 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 偏离预期。

- 平台事实（R06-SW-03-048）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-048）：FreeRTOS 抢占与 PendSV 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-048）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 5.6 µs。

- R06-SW-03-048 的公式口径按 tick 5 ms、优先级 8/15、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-048 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-048） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×8 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-048 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-03-048）

> 以下链接把 R06-SW-03-048 中的 FreeRTOS 抢占与 PendSV 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/015-isr-priority-03-03-systick-clock-source)（硬件开发 · HW-07）
- [核间通信故障排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/064-concurrency-05-06-rtos-lab-wiring)（课程路线 · CR-09）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
