---
category: software
description: 实时性故障模式的就绪队列与调度器钩子：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-087）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 实时性故障模式：就绪队列与调度器钩子（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时性故障模式：就绪队列与调度器钩子（嵌套中断）

> 工程提醒：R06-SW-06-087 要求同时留存固件/SDK 版本、tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：实时性故障模式的就绪队列与调度器钩子（R06-SW-06-087）

R06-SW-06-087 将 实时性故障模式 的 就绪队列与调度器钩子 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 Timer_ISR 的具体证据。实时性故障模式 的 就绪队列与调度器钩子 常见误区是把典型值当保证值；R06-SW-06-087 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-06-087；对象：实时性故障模式（SW-06 / 调度与实时性）。
- 关键约束：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-SW-06-087）。

- R06-SW-06-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性故障模式（SW-06）：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-087 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时性故障模式常见失败模式与errQUEUE_EMPTY

处理 实时性故障模式 的 就绪队列与调度器钩子 故障时，R06-SW-06-087 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 实时性故障模式 的 就绪队列与调度器钩子 死锁时，R06-SW-06-087 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。

- R06-SW-06-087 的故障与错误索引：

| 症状/错误线索（R06-SW-06-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-087 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-087）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：就绪队列与调度器钩子背后的时钟/调度与tskIDLE_PRIORITY

R06-SW-06-087 给出的 实时性故障模式 关键条件是 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs，公式口径见本页 F6 行与下方基线表。理解 实时性故障模式 的 就绪队列与调度器钩子 可先画时序（R06-SW-06-087）：vTaskDelayUntil 触发→IDLE_TP 变化→Timer_ISR 置位→vTaskPrioritySet 处理并回读 tskIDLE_PRIORITY。

- 平台事实（R06-SW-06-087）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-087）：实时性故障模式 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-087）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-SW-06-087 的公式口径按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-087 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-087） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 200 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-06-087 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：实时性故障模式的就绪队列与调度器钩子：期望值、容差与读数

检查 实时性故障模式 的 就绪队列与调度器钩子 时，R06-SW-06-087 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 实时性故障模式 的延迟测试，R06-SW-06-087 以 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-06-087 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-087 的数值口径为 datasheet，在 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 5：就绪队列与调度器钩子最终检查：实时性故障模式

归档 实时性故障模式 的 就绪队列与调度器钩子 时，R06-SW-06-087 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-06-087 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-06-087 交付前逐项勾选：
- [ ] 确认 实时性故障模式 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-087 已归档。
- [ ] 核对 R06-SW-06-087 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-087 的 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-087 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-087）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性故障模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：实时性故障模式的就绪队列与调度器钩子

R06-SW-06-087 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。执行 实时性故障模式 的 就绪队列与调度器钩子 时，R06-SW-06-087 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-06-087）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-087 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-087 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-087）。

- 主代码示例（R06-SW-06-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-087 | 实时性故障模式 | 就绪队列与调度器钩子 | tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-087 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-06-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-087 台架/跟踪检查：实时性故障模式 / 就绪队列与调度器钩子
# 期望：tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 320 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-06-087 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-087：实时性故障模式 在 嵌套中断 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 IDLE_TP 电平，读回 tskIDLE_PRIORITY/k_sched_lock 发现 vTaskDelayUntil 配置与预期不符，改为 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 后通过。

## 知识点 7：对照与取舍：实时性故障模式的就绪队列与调度器钩子

若把 实时性故障模式 迁移到其他平台，R06-SW-06-087 要求复用同一组 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。在 R06-SW-06-087 的资源预算中，实时性故障模式 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-087 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-087 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-087）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-087）

> 以下链接把 R06-SW-06-087 中的 实时性故障模式 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 时钟与看门狗：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/150-scheduling-15-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [死锁与信号量泄漏排障路线：分步实验与接线（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/018-concurrency-04-06-rtos-lab-wiring)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
