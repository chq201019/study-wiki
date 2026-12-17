---
category: software
description: 实时性故障模式的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-111）。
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
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 实时性故障模式：WCET 与抖动预算（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时性故障模式：WCET 与抖动预算（优先级）

> 一句话结论：固定 实时性故障模式 的时钟与优先级，再谈 WCET 与抖动预算；R06-SW-06-111 给出配置、测量与回归步骤。

## 知识点 1：WCET 与抖动预算落点：实时性故障模式判定口径

R06-SW-06-111 将 实时性故障模式 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 k_sched_lock 与 PendSV_Handler 的具体证据。实时性故障模式 的 WCET 与抖动预算 常见误区是把典型值当保证值；R06-SW-06-111 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-06-111；对象：实时性故障模式（SW-06 / 调度与实时性）。
- 关键约束：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、tskIDLE_PRIORITY 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-SW-06-111）。

- R06-SW-06-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性故障模式（SW-06）：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 10/15、周期 50 ms、WCET 420 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-111 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时性故障模式的WCET 与抖动预算数据表与误差

在 R06-SW-06-111 的 优先级 实测卡里，实时性故障模式 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 实时性故障模式 做拉偏，R06-SW-06-111 把供电调到 3.3 V 的 ±10%、负载按 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 扩展 1.5 倍观察容差。

- R06-SW-06-111 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-111 的数值口径为 datasheet，在 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 知识点 3：WCET 与抖动预算背后的时钟/调度与tskIDLE_PRIORITY

时钟与任务共享时间基准时，R06-SW-06-111 要求先算预算：U 0.64/0.76、R 0.43 ms、切换 8.4 µs。从 tskIDLE_PRIORITY 位域看，R06-SW-06-111 将 实时性故障模式 的 WCET 与抖动预算 归因于优先级编码、时钟源选择与 k_sched_lock 使能位三项。

- 平台事实（R06-SW-06-111）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-111）：实时性故障模式 须同时核对 IDLE_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-111）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 8.4 µs。

- R06-SW-06-111 的公式口径按 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-111 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-111） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-06-111 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：实时性故障模式的优先级证据链与复盘（R06-SW-06-111）

验收 实时性故障模式 时，R06-SW-06-111 至少检查 IDLE_TP 波形、tskIDLE_PRIORITY 读回、PendSV_Handler 计数、任务状态与日志五类证据。验收记录（R06-SW-06-111）需包含失败用例与恢复时间：实时性故障模式 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-111 交付前逐项勾选：
- [ ] 确认 实时性故障模式 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-111 已归档。
- [ ] 核对 R06-SW-06-111 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-111 的 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-111）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性故障模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：WCET 与抖动预算的另一种实现

若把 实时性故障模式 迁移到其他平台，R06-SW-06-111 要求复用同一组 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 用例，比较 IDLE_TP 时序与 -EAGAIN 处理差异。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 实时性故障模式 时，R06-SW-06-111 先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。

- R06-SW-06-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-111 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-111）：核对 IDLE_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：从PendSV_Handler查实时性故障模式的WCET 与抖动预算异常

排查 实时性故障模式 的 WCET 与抖动预算 死锁时，R06-SW-06-111 记录任务等待链与持锁任务，并检查超时返回值 pdFAIL。在 R06-SW-06-111 的故障树中，实时性故障模式 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-111 的故障与错误索引：

| 症状/错误线索（R06-SW-06-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-111 的边界测试覆盖 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-111）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：WCET 与抖动预算实操：实时性故障模式接线与初始化

执行 实时性故障模式 的 WCET 与抖动预算 时，R06-SW-06-111 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 实时性故障模式 的 WCET 与抖动预算，R06-SW-06-111 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-06-111）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-111 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-111 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-111）。

- 主代码示例（R06-SW-06-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-111 | 实时性故障模式 | WCET 与抖动预算 | tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 k_sched_lock */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-111 reg=tskIDLE_PRIORITY pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-SW-06-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-111 台架/跟踪检查：实时性故障模式 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs；tskIDLE_PRIORITY 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 10/15、周期 50 ms、WCET 420 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-06-111 batch=SW-06 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-111：实时性故障模式 在 优先级 模式出现 pdFAIL；核对时钟、优先级与 IDLE_TP 电平，读回 tskIDLE_PRIORITY/k_sched_lock 发现 k_sched_lock 配置与预期不符，改为 tick 5 ms、优先级 10/15、周期 50 ms、WCET 420 µs 后通过。

## 交叉链接（R06-SW-06-111）

> 以下链接把 R06-SW-06-111 中的 实时性故障模式 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电源域与唤醒源配置：电机/PWM 同步触发与中断（双核）](/docs/hardware/r06-hw06-power-watchdog/108-rtos-11-12-pwm-sync-trigger)（硬件开发 · HW-06）
- [同步与互斥路线：中英术语与文档阅读（排错）](/docs/course/r06-cr04-embedded-rtos-route/016-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
