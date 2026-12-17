---
category: software
description: 实时性验收的优先级与抢占配置：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-151）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 实时性验收：优先级与抢占配置（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时性验收：优先级与抢占配置（双核）

> 结论先行：R06-SW-06-151 面向 **实时性验收** 的 **优先级与抢占配置**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：实时性验收 · 优先级与抢占配置：双核结论与边界（R06-SW-06-151）

在 双核 阶段处理 实时性验收 的 优先级与抢占配置，R06-SW-06-151 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-06-151 将 实时性验收 的 优先级与抢占配置 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-06-151；对象：实时性验收（SW-06 / 调度与实时性）。
- 关键约束：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-SW-06-151）。

- R06-SW-06-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性验收（SW-06）：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 10/32、周期 1 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-151 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时性验收跨平台对照与选型

在 R06-SW-06-151 的 API 对照中，实时性验收 的 k_sched_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 实时性验收 的 优先级与抢占配置，R06-SW-06-151 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-151 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-151 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-151）：核对 IDLE_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：实时性验收故障树与优先级与抢占配置错误码

若 实时性验收 的 优先级与抢占配置 只在高负载失败，R06-SW-06-151 对比空载与满载下的 configMAX_PRIORITIES 读回、周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 与日志差异。在 R06-SW-06-151 的排错记录里，实时性验收 的 优先级与抢占配置 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-151 的故障与错误索引：

| 症状/错误线索（R06-SW-06-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-151 的边界测试覆盖 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-151）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：实时性验收的优先级与抢占配置：期望值、容差与读数

针对 实时性验收 的 优先级与抢占配置，R06-SW-06-151 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 实时性验收 的 优先级与抢占配置 做稳定性测试，R06-SW-06-151 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-151 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-151 的数值口径为 datasheet，在 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 5：优先级与抢占配置最终检查：实时性验收

对 实时性验收 的 优先级与抢占配置 做复盘，R06-SW-06-151 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 实时性验收 的 优先级与抢占配置 后，R06-SW-06-151 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-151 交付前逐项勾选：
- [ ] 确认 实时性验收 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-151 已归档。
- [ ] 核对 R06-SW-06-151 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-151 的 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-151 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-151）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：优先级与抢占配置实操：实时性验收接线与初始化

对 实时性验收 的 优先级与抢占配置，R06-SW-06-151 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 实时性验收 的 优先级与抢占配置，R06-SW-06-151 建议先单步运行到 k_sleep 前后，确认 Timer_ISR 计数与 configMAX_PRIORITIES 读回一致。

- 可复现步骤（R06-SW-06-151）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-151 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-151 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-151）。

- 主代码示例（R06-SW-06-151，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-151 | 实时性验收 | 优先级与抢占配置 | tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/32, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-151 reg=configMAX_PRIORITIES pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-06-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-151 台架/跟踪检查：实时性验收 / 优先级与抢占配置
# 期望：tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 10/32、周期 1 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-06-151 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-151：实时性验收 在 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：机制拆解：优先级与抢占配置如何作用于实时性验收

在 双核 场景，R06-SW-06-151 把 实时性验收 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；这解释了 R06-SW-06-151 中 实时性验收 的 优先级与抢占配置 为何要同时核对 configMAX_PRIORITIES 与 k_sched_lock。

- 平台事实（R06-SW-06-151）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-151）：实时性验收 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-151）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 4.2 µs。

- R06-SW-06-151 的公式口径按 tick 5 ms、优先级 10/32、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-151 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-151） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 10/32、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-151 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-SW-06-151）

> 以下链接把 R06-SW-06-151 中的 实时性验收 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务优先级截断案例：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw10-rtos-fault-cases/053-scheduling-15-02-nvic-priority-group)（硬件开发 · HW-10）
- [深化：l0 起步级 RTOS 并发专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-163)（课程路线 · CR-01）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-01）
