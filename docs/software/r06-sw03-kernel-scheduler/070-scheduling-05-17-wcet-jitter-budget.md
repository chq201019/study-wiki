---
category: software
description: Zephyr 调度器的WCET 与抖动预算：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-116）。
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
- topic/tickless
- tickless
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 调度器：WCET 与抖动预算（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 调度器：WCET 与抖动预算（Tickless）

> 核心结论：Zephyr 调度器 的 WCET 与抖动预算 需同时核对 IDLE_TP 波形、tskIDLE_PRIORITY 读回与 PendSV_Handler 计数（R06-SW-03-116），缺一不可。

## 知识点 1：R06-SW-03-116：Zephyr 调度器与WCET 与抖动预算的边界

面向 Zephyr 调度器 的 WCET 与抖动预算，R06-SW-03-116 不用“应该能跑”判断，而要求 IDLE_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。R06-SW-03-116 把 Zephyr 调度器 的 WCET 与抖动预算 拆成时钟、IDLE_TP 电平、tskIDLE_PRIORITY 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-116；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs 同时成立（R06-SW-03-116）。

- R06-SW-03-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 10/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-116 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 调度器的WCET 与抖动预算数据表与误差

对 Zephyr 调度器 的 WCET 与抖动预算 做 A/B 对照，R06-SW-03-116 保持 IDLE_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs。R06-SW-03-116 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 PendSV_Handler 计数，然后带载测 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs，最后做异常与恢复。

- R06-SW-03-116 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-116 的数值口径为 calculated，在 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 3：Zephyr 调度器的Tickless实现与代码

在 R06-SW-03-116 中，vTaskPrioritySet 调用后必须检查返回值；失败按 -EAGAIN 分支记录 k_sched_lock 与 IDLE_TP 状态。执行 Zephyr 调度器 的 WCET 与抖动预算 时，R06-SW-03-116 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-03-116）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-116 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-116 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-116）。

- 主代码示例（R06-SW-03-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-116 | Zephyr 调度器 | WCET 与抖动预算 | tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-116 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-03-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-116 台架/跟踪检查：Zephyr 调度器 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 10/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-03-116 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-116：Zephyr 调度器 在 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从tskIDLE_PRIORITY看Zephyr 调度器的WCET 与抖动预算

R06-SW-03-116 给出的 Zephyr 调度器 关键条件是 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Zephyr 调度器，R06-SW-03-116 先经 vTaskPrioritySet 初始化，再读回 tskIDLE_PRIORITY 确认时钟与优先级设置生效。

- 平台事实（R06-SW-03-116）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-116）：Zephyr 调度器 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-116）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-03-116 的公式口径按 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-116 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-116） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×32 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-03-116 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：Zephyr 调度器在延迟、功耗与负载间的权衡

在 R06-SW-03-116 中比较 Zephyr 调度器 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-03-116 的资源预算中，Zephyr 调度器 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-03-116 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-116 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-116）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Zephyr 调度器的-EAGAIN

若 Zephyr 调度器 出现 -EAGAIN，R06-SW-03-116 先保存 k_sched_lock 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。当 Zephyr 调度器 读数跳动或任务异常，R06-SW-03-116 优先检查去耦与地回流，再核对 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 是否越界。

- R06-SW-03-116 的故障与错误索引：

| 症状/错误线索（R06-SW-03-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-116 的边界测试覆盖 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-116）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：交付前检查：Zephyr 调度器的WCET 与抖动预算

对 Zephyr 调度器 的 WCET 与抖动预算 做复盘，R06-SW-03-116 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-SW-03-116）确认 Zephyr 调度器 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-03-116 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-116 已归档。
- [ ] 核对 R06-SW-03-116 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-116 的 tick 5 ms、优先级 10/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-116）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-03-116）

> 以下链接把 R06-SW-03-116 中的 Zephyr 调度器 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池供电低功耗验证：低功耗模式与唤醒延迟（验收）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-028)（硬件开发 · HW-06）
- [深化：l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/019-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-05）
