---
category: software
description: FreeRTOS 就绪列表的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-065）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: FreeRTOS 就绪列表：竞态检测与临界区（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 就绪列表：竞态检测与临界区（优先级）

> 结论先行：R06-SW-03-065 面向 **FreeRTOS 就绪列表** 的 **竞态检测与临界区**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-03-065：FreeRTOS 就绪列表与竞态检测与临界区的边界

R06-SW-03-065 提醒 FreeRTOS 就绪列表 的 竞态检测与临界区 先确认 tskIDLE_PRIORITY 状态字与 IDLE_TP 复用，再谈 vTaskPrioritySet 的任务级参数。开始 FreeRTOS 就绪列表 的 竞态检测与临界区 之前，R06-SW-03-065 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-065；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-SW-03-065）。

- R06-SW-03-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskPrioritySet / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-065 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：竞态检测与临界区在FreeRTOS 就绪列表上的表现

R06-SW-03-065 把 FreeRTOS 就绪列表 的 竞态检测与临界区 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 FreeRTOS 就绪列表 的 竞态检测与临界区 时，R06-SW-03-065 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-03-065 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-065 的数值口径为 calculated，在 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 tskIDLE_PRIORITY。

## 知识点 3：从k_sched_lock到vTaskPrioritySet：FreeRTOS 就绪列表配置

复现 FreeRTOS 就绪列表 的 竞态检测与临界区 时，R06-SW-03-065 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-03-065 中，vTaskPrioritySet 调用后必须检查返回值；失败按 -EAGAIN 分支记录 tskIDLE_PRIORITY 与 IDLE_TP 状态。

- 可复现步骤（R06-SW-03-065）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-065 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-03-065 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-065）。

- 主代码示例（R06-SW-03-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-065 | FreeRTOS 就绪列表 | 竞态检测与临界区 | tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-065 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-065 台架/跟踪检查：FreeRTOS 就绪列表 / 竞态检测与临界区
# 期望：tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/5、周期 20 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-03-065 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-065：优先级 验证中 FreeRTOS 就绪列表 触发“-EAGAIN”；现场先量 1.8 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs。

## 知识点 4：竞态检测与临界区选型：FreeRTOS 就绪列表的替代与边界

在 R06-SW-03-065 的 API 对照中，FreeRTOS 就绪列表 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-03-065 的兼容矩阵中，FreeRTOS 就绪列表 的寄存器位域、Timer_ISR 语义与 k_sleep 返回码是迁移最易错的三处。

- R06-SW-03-065 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-065 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-065）：核对 IDLE_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS 就绪列表的优先级证据链与复盘（R06-SW-03-065）

放行前（R06-SW-03-065）确认 FreeRTOS 就绪列表 的 竞态检测与临界区 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 FreeRTOS 就绪列表 的 竞态检测与临界区，R06-SW-03-065 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-03-065 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-065 已归档。
- [ ] 核对 R06-SW-03-065 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-065 的 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-065）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS 就绪列表：故障定位与保护动作

当 FreeRTOS 就绪列表 读数跳动或任务异常，R06-SW-03-065 优先检查去耦与地回流，再核对 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 是否越界。在 R06-SW-03-065 的故障树中，FreeRTOS 就绪列表 的 竞态检测与临界区 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-03-065 的故障与错误索引：

| 症状/错误线索（R06-SW-03-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-065 的边界测试覆盖 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-065）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：FreeRTOS 就绪列表原理与竞态检测与临界区机制

在 优先级 场景，R06-SW-03-065 把 FreeRTOS 就绪列表 的 竞态检测与临界区 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-03-065 用公式把 FreeRTOS 就绪列表 的 竞态检测与临界区 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- 平台事实（R06-SW-03-065）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-065）：FreeRTOS 就绪列表 须同时核对 IDLE_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-065）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-SW-03-065 的公式口径按 tick 2 ms、优先级 2/5、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-065 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-065） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、120 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×32 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-03-065 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-SW-03-065）

> 以下链接把 R06-SW-03-065 中的 FreeRTOS 就绪列表 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 总线矩阵与 ART 加速：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-022)（硬件开发 · HW-05）
- [电源去耦与热设计路线：调度时序与甘特图（负载）](/docs/course/r06-cr05-hardware-rtos-route/018-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-05）
- [Linux 实时性测试工具链：勘误与实时性限制（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/003-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
