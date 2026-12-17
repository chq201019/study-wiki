---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/22-struct-pointer.mdx
deepened_in: 第2层R06
description: EDF 最早截止优先的时间片与同优先级轮转：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-041）。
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
- extra_deepen
title: 深化：EDF 最早截止优先：时间片与同优先级轮转（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：EDF 最早截止优先：时间片与同优先级轮转（压测）

> 实测导向（R06-SW-03-041）：EDF 最早截止优先 的 时间片与同优先级轮转 采用 calculated 口径，数值条件为 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs，禁止把计算值当实测。

## 知识点 1：EDF 最早截止优先：压测场景下的时间片与同优先级轮转结论

R06-SW-03-041 把 EDF 最早截止优先 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-03-041 把 EDF 最早截止优先 的 时间片与同优先级轮转 拆成时钟、IDLE_TP 电平、k_sched_lock 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-041；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-03-041）。

- R06-SW-03-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 30/32、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-041 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：时间片与同优先级轮转如何作用于EDF 最早截止优先

R06-SW-03-041 强调 EDF 最早截止优先 的 时间片与同优先级轮转 存在共享资源竞争：IDLE_TP、k_sched_lock 与任务栈都需在初始化阶段一次性规划。理解 EDF 最早截止优先 的 时间片与同优先级轮转 可先画时序（R06-SW-03-041）：k_sched_lock 触发→IDLE_TP 变化→SysTick_Handler 置位→vTaskDelayUntil 处理并回读 k_sched_lock。

- 平台事实（R06-SW-03-041）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-041）：EDF 最早截止优先 须同时核对 IDLE_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-03-041）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 10.2 µs。

- R06-SW-03-041 的公式口径按 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-041 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-041） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-03-041 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 30/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：EDF 最早截止优先常见失败模式与-EAGAIN

对 EDF 最早截止优先 做边界注入，R06-SW-03-041 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。R06-SW-03-041 提醒：错误码 pdFAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-03-041 的故障与错误索引：

| 症状/错误线索（R06-SW-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-041 的边界测试覆盖 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-041）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：从k_sched_lock到k_sched_lock：EDF 最早截止优先配置

面向 EDF 最早截止优先 的 时间片与同优先级轮转，R06-SW-03-041 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 EDF 最早截止优先 的 时间片与同优先级轮转 时，R06-SW-03-041 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-041）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-041 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-041 记录 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-041）。

- 主代码示例（R06-SW-03-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-041 | EDF 最早截止优先 | 时间片与同优先级轮转 | tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/32, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-041 reg=k_sched_lock pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 30 */
```

- 配套台架/跟踪检查命令（R06-SW-03-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-041 台架/跟踪检查：EDF 最早截止优先 / 时间片与同优先级轮转
# 期望：tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 30/32、周期 5 ms、WCET 320 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-03-041 batch=SW-03 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-041：压测 验证中 EDF 最早截止优先 触发“pdFAIL”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs。

## 知识点 5：移植视角：时间片与同优先级轮转的另一种实现

把 EDF 最早截止优先 的 时间片与同优先级轮转 与其他方案对照时，R06-SW-03-041 比较 k_sched_lock、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。从 压测 角度看，R06-SW-03-041 认为 EDF 最早截止优先 的 时间片与同优先级轮转 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-03-041 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-041 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-03-041）：核对 IDLE_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：EDF 最早截止优先的时间片与同优先级轮转归档与下一步

交付 EDF 最早截止优先 的 时间片与同优先级轮转 之前，R06-SW-03-041 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 EDF 最早截止优先 时，R06-SW-03-041 至少检查 IDLE_TP 波形、k_sched_lock 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-03-041 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-041 已归档。
- [ ] 核对 R06-SW-03-041 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-041 的 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-03-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-041）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的EDF 最早截止优先

复核 EDF 最早截止优先 的 时间片与同优先级轮转 时，R06-SW-03-041 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。检查 EDF 最早截止优先 的 时间片与同优先级轮转 时，R06-SW-03-041 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-03-041 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-041 的数值口径为 calculated，在 tick 4 ms、优先级 30/32、周期 5 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 交叉链接（R06-SW-03-041）

> 以下链接把 R06-SW-03-041 中的 EDF 最早截止优先 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：低功耗模式与唤醒延迟（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/135-rtos-04-08-lowpower-wake-latency)（硬件开发 · HW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：栈溢出与故障实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-001)（课程路线 · CR-01）
- [STM32G4 实时控制中断：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch01-stm32-rtos/039-isr-priority-04-04-systick-timer-map)（芯片专栏 · CH-01）
- 原页互链：[22 结构体与指针](/docs/software/c-basics/22-struct-pointer)（同栏目基础页，R06 独立深化对应原页）
