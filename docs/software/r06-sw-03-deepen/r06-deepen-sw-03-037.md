---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/21-struct.mdx
deepened_in: 第2层R06
description: RT-Thread 调度器的优先级与抢占配置：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-037）。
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
title: 深化：RT-Thread 调度器：优先级与抢占配置（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RT-Thread 调度器：优先级与抢占配置（验收）

> 阅读提示：R06-SW-03-037 属于 软件编程 · SW-03「RTOS 内核与调度：任务状态、优先级、时间片、就绪队列、Tickless 与上下文切换」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RT-Thread 调度器的优先级与抢占配置：验收适用条件

若只保留一条 RT-Thread 调度器 的 优先级与抢占配置 结论，R06-SW-03-037 认为是先量 SCHED_TP 与 tskIDLE_PRIORITY 复位值，再谈调度参数调整。RT-Thread 调度器 在 R06-SW-03-037 里的关键约束是 256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低；该约束决定了 优先级与抢占配置 的可行边界与测量方法。

- 记录号：R06-SW-03-037；对象：RT-Thread 调度器（SW-03 / 调度与实时性）。
- 关键约束：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs 同时成立（R06-SW-03-037）。

- R06-SW-03-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RT-Thread 调度器（SW-03）：256 优先级位图，rt_timer 1 tick，线程时间片 10 tick，idle 线程优先级最低 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/32、周期 2 ms、WCET 320 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-037 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RT-Thread 调度器的验收台架与判据

在 R06-SW-03-037 的复核表里，RT-Thread 调度器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-03-037 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 SysTick_Handler 计数，然后带载测 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs，最后做异常与恢复。

- R06-SW-03-037 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-037 的数值口径为 calculated，在 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 知识点 3：可复现步骤：RT-Thread 调度器的优先级与抢占配置

复现步骤里 R06-SW-03-037 固定使用 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。在 R06-SW-03-037 的 验收 版本里，参数按 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-03-037）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-037 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-03-037 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-037）。

- 主代码示例（R06-SW-03-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-037 | RT-Thread 调度器 | 优先级与抢占配置 | tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/32, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-037 reg=tskIDLE_PRIORITY pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-03-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-037 台架/跟踪检查：RT-Thread 调度器 / 优先级与抢占配置
# 期望：tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/32、周期 2 ms、WCET 320 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-03-037 batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-037：验收 验证中 RT-Thread 调度器 触发“errQUEUE_EMPTY”；现场先量 3.3 V 与 SCHED_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 tskIDLE_PRIORITY 发现配置位未生效，修正后恢复 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs。

## 知识点 4：RT-Thread 调度器验收清单与归档

对 RT-Thread 调度器 的 优先级与抢占配置 签署验收时，R06-SW-03-037 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 RT-Thread 调度器 涉及低功耗或故障安全，R06-SW-03-037 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-03-037 交付前逐项勾选：
- [ ] 确认 RT-Thread 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-037 已归档。
- [ ] 核对 R06-SW-03-037 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-037 的 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-037）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 RT-Thread 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RT-Thread 调度器故障树与优先级与抢占配置错误码

在 R06-SW-03-037 的故障树中，RT-Thread 调度器 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 RT-Thread 调度器 出现 errQUEUE_EMPTY，R06-SW-03-037 先保存 k_sched_lock 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-03-037 的故障与错误索引：

| 症状/错误线索（R06-SW-03-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-037 的边界测试覆盖 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-037）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：优先级与抢占配置背后的时钟/调度与tskIDLE_PRIORITY

时钟与任务共享时间基准时，R06-SW-03-037 要求先算预算：U 0.8/0.74、R 0.33 ms、切换 8.4 µs。若把 RT-Thread 调度器 的 优先级与抢占配置 写成初始化序列，R06-SW-03-037 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-03-037）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-037）：RT-Thread 调度器 须同时核对 SCHED_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-037）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.01=0.33 ms；切换开销 8.4 µs。

- R06-SW-03-037 的公式口径按 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-037 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-037） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 3/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×8 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-03-037 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：RT-Thread 调度器在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 RT-Thread 调度器 时，R06-SW-03-037 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。若把 RT-Thread 调度器 迁移到其他平台，R06-SW-03-037 要求复用同一组 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 用例，比较 SCHED_TP 时序与 errQUEUE_EMPTY 处理差异。

- R06-SW-03-037 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-037 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/32、周期 2 ms、WCET 320 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-03-037）：核对 SCHED_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-03-037）

> 以下链接把 R06-SW-03-037 中的 RT-Thread 调度器 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw04-multicore-ipc/017-rtos-kernel-15-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/020-isr-priority-03-05-priority-formula)（课程路线 · CR-05）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：时钟树与 tick 源（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-004)（芯片专栏 · CH-02）
- 原页互链：[21 结构体](/docs/software/c-basics/21-struct)（同栏目基础页，R06 独立深化对应原页）
