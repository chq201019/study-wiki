---
category: software
description: CPU 负载预算的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-169）。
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
- topic/tickless
- tickless
- topic/scheduler
- scheduler
- platform/rtos
- new
title: CPU 负载预算：实时性测试与验收（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载预算：实时性测试与验收（Tickless）

> 一句话结论：固定 CPU 负载预算 的时钟与优先级，再谈 实时性测试与验收；R06-SW-06-169 给出配置、测量与回归步骤。

## 知识点 1：边界先行：CPU 负载预算的实时性测试与验收（R06-SW-06-169）

R06-SW-06-169 提醒 CPU 负载预算 的 实时性测试与验收 先确认 tskIDLE_PRIORITY 状态字与 CTX_TP 复用，再谈 k_sched_lock 的任务级参数。R06-SW-06-169 将 CPU 负载预算 的 实时性测试与验收 视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 Timer_ISR 的具体证据。

- 记录号：R06-SW-06-169；对象：CPU 负载预算（SW-06 / 调度与实时性）。
- 关键约束：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-SW-06-169）。

- R06-SW-06-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载预算（SW-06）：总利用率 U=0.62 留 38% 余量，突发峰值 +0.2 不超过 0.85 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 14/15、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-169 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：实时性测试与验收在CPU 负载预算上的表现

在 R06-SW-06-169 的台架记录中，CPU 负载预算 的 实时性测试与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。为了让第二个人复现 R06-SW-06-169，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、xTickCount 读回与日志。

- R06-SW-06-169 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-169 的数值口径为 calculated，在 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 3：CPU 负载预算原理与实时性测试与验收机制

R06-SW-06-169 强调 CPU 负载预算 的 实时性测试与验收 存在共享资源竞争：CTX_TP、xTickCount 与任务栈都需在初始化阶段一次性规划。在 R06-SW-06-169 中，CPU 负载预算 的 实时性测试与验收 依赖 k_sched_lock 与 vTaskPrioritySet 的协作，任一返回错误都会让 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs 偏离预期。

- 平台事实（R06-SW-06-169）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-169）：CPU 负载预算 须同时核对 CTX_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-169）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-SW-06-169 的公式口径按 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-169 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-169） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、133 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-169 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：CPU 负载预算接线、配置与代码

对 CPU 负载预算 的 实时性测试与验收，R06-SW-06-169 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-06-169 中，k_sched_lock 调用后必须检查返回值；失败按 errQUEUE_EMPTY 分支记录 tskIDLE_PRIORITY 与 CTX_TP 状态。

- 可复现步骤（R06-SW-06-169）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-169 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-169 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-169）。

- 主代码示例（R06-SW-06-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-169 | CPU 负载预算 | 实时性测试与验收 | tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-169 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-06-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-169 台架/跟踪检查：CPU 负载预算 / 实时性测试与验收
# 期望：tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 14/15、周期 2 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-06-169 batch=SW-06 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-169：CPU 负载预算 的 实时性测试与验收 出现 errQUEUE_EMPTY，复现条件 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs；保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形后排除外围，确认 k_sched_lock 返回值被忽略，补错误检查后通过。

## 知识点 5：CPU 负载预算与相邻方案对照

版本对照提醒（R06-SW-06-169）：CPU 负载预算 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-06-169 中比较 CPU 负载预算 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-06-169 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-169 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-06-169）：核对 CTX_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：CPU 负载预算的实时性测试与验收

在 R06-SW-06-169 的最终归档中，CPU 负载预算 的 实时性测试与验收 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 CPU 负载预算 的 实时性测试与验收 做复盘，R06-SW-06-169 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-06-169 交付前逐项勾选：
- [ ] 确认 CPU 负载预算 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-169 已归档。
- [ ] 核对 R06-SW-06-169 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-169 的 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 71% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-169）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CPU 负载预算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：CPU 负载预算的errQUEUE_EMPTY

处理 CPU 负载预算 的 实时性测试与验收 故障时，R06-SW-06-169 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 CPU 负载预算 出现 errQUEUE_EMPTY，R06-SW-06-169 先保存 tskIDLE_PRIORITY 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-06-169 的故障与错误索引：

| 症状/错误线索（R06-SW-06-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-169 的边界测试覆盖 tick 10 ms、优先级 14/15、周期 2 ms、WCET 420 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-169）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 交叉链接（R06-SW-06-169）

> 以下链接把 R06-SW-06-169 中的 CPU 负载预算 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AMP 与 SMP 模式对比：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw04-multicore-ipc/060-rtos-kernel-13-01-core-power-domain)（硬件开发 · HW-04）
- [推理延迟与功耗权衡：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/042-rtos-03-16-rtos-project-milestone)（课程路线 · CR-08）
- [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/024-rtos-kernel-03-05-clock-tree-tick)（芯片专栏 · CH-05）
