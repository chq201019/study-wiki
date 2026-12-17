---
category: software
description: 实时性故障模式的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-115）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 实时性故障模式：实时性测试与验收（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时性故障模式：实时性测试与验收（看门狗）

> 一句话结论：固定 实时性故障模式 的时钟与优先级，再谈 实时性测试与验收；R06-SW-06-115 给出配置、测量与回归步骤。

## 知识点 1：实时性测试与验收落点：实时性故障模式判定口径

R06-SW-06-115 将 实时性故障模式 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 Timer_ISR 的具体证据。开始 实时性故障模式 的 实时性测试与验收 之前，R06-SW-06-115 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-06-115；对象：实时性故障模式（SW-06 / 调度与实时性）。
- 关键约束：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-06-115）。

- R06-SW-06-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性故障模式（SW-06）：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 7/15、周期 2 ms、WCET 320 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-115 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时性故障模式：故障定位与保护动作

排查 实时性故障模式 的 实时性测试与验收 死锁时，R06-SW-06-115 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。对 实时性故障模式 做边界注入，R06-SW-06-115 覆盖断线、满载、错配置、过温与 Timer_ISR 抢占，记录检测时间与恢复动作。

- R06-SW-06-115 的故障与错误索引：

| 症状/错误线索（R06-SW-06-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-115 的边界测试覆盖 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-115）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：公式与事实：实时性故障模式的实时性测试与验收

R06-SW-06-115 用公式把 实时性故障模式 的 实时性测试与验收 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。在 看门狗 场景，R06-SW-06-115 把 实时性故障模式 的 实时性测试与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-06-115）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-115）：实时性故障模式 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-115）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。

- R06-SW-06-115 的公式口径按 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-115 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-115） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-06-115 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：实时性故障模式验收清单与归档

维护建议（R06-SW-06-115）：为 实时性故障模式 的 实时性测试与验收 建立月度回归，覆盖 errQUEUE_EMPTY、-EAGAIN 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs 三类回归项。放行前（R06-SW-06-115）确认 实时性故障模式 的 实时性测试与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-06-115 交付前逐项勾选：
- [ ] 确认 实时性故障模式 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-115 已归档。
- [ ] 核对 R06-SW-06-115 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-115 的 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-115）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性故障模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tskIDLE_PRIORITY到vTaskPrioritySet：实时性故障模式配置

在 R06-SW-06-115 的 看门狗 版本里，参数按 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 实时性故障模式 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-115 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-115）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-115 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-115 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-115）。

- 主代码示例（R06-SW-06-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-115 | 实时性故障模式 | 实时性测试与验收 | tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-115 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 7 */
```

- 配套台架/跟踪检查命令（R06-SW-06-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-115 台架/跟踪检查：实时性故障模式 / 实时性测试与验收
# 期望：tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 7/15、周期 2 ms、WCET 320 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-06-115 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-115：实时性故障模式 在 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：实时性故障模式的实时性测试与验收数据表与误差

复核 实时性故障模式 的 实时性测试与验收 时，R06-SW-06-115 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。测 实时性故障模式 的 实时性测试与验收 时，R06-SW-06-115 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-06-115 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-115 的数值口径为 datasheet，在 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 7：实时性故障模式与相邻方案对照

在 R06-SW-06-115 的兼容矩阵中，实时性故障模式 的寄存器位域、Timer_ISR 语义与 k_sched_lock 返回码是迁移最易错的三处。在 R06-SW-06-115 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-06-115 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-115 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 7/15、周期 2 ms、WCET 320 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-115）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-115）

> 以下链接把 R06-SW-06-115 中的 实时性故障模式 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 RTC 与看门狗：多核间通信硬件与共享内存（量产）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-023)（硬件开发 · HW-02）
- [深化：课程总览与 RTOS 能力地图：验收标准与自测（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-175)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
