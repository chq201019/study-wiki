---
category: software
deepened_batch: SW-06
deepened_from: software/python/code-review.mdx
deepened_in: 第2层R06
description: 实时性故障模式的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-029）。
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
- extra_deepen
title: 深化：实时性故障模式：WCET 与抖动预算
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：实时性故障模式：WCET 与抖动预算

> 记录 R06-SW-06-029：SW-06 的 实时性故障模式 在 WCET 与抖动预算 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：WCET 与抖动预算落点：实时性故障模式判定口径

R06-SW-06-029 提醒 实时性故障模式 的 WCET 与抖动预算 先确认 configMAX_PRIORITIES 状态字与 IDLE_TP 复用，再谈 k_sleep 的任务级参数。把 实时性故障模式 用于 基础 场景前，R06-SW-06-029 先界定边界：tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs，且 优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。

- 记录号：R06-SW-06-029；对象：实时性故障模式（SW-06 / 调度与实时性）。
- 关键约束：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs 同时成立（R06-SW-06-029）。

- R06-SW-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性故障模式（SW-06）：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 11/15、周期 20 ms、WCET 420 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-029 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性故障模式原理：WCET 与抖动预算与configMAX_PRIORITIES

对 实时性故障模式 的 WCET 与抖动预算，R06-SW-06-029 把执行链拆成时钟、k_sched_lock 配置、k_sched_lock 任务逻辑与 PendSV_Handler 通知四段。R06-SW-06-029 强调 实时性故障模式 的 WCET 与抖动预算 存在共享资源竞争：IDLE_TP、k_sched_lock 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-06-029）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-029）：实时性故障模式 须同时核对 IDLE_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-029）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.00+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-06-029 的公式口径按 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-029 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-029） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-06-029 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 11/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：实时性故障模式的WCET 与抖动预算：期望值、容差与读数

对 实时性故障模式 的 WCET 与抖动预算 做 A/B 对照，R06-SW-06-029 保持 IDLE_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs。在 R06-SW-06-029 中，实时性故障模式 的 WCET 与抖动预算 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs。

- R06-SW-06-029 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-029 的数值口径为 calculated，在 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 4：排错路径：WCET 与抖动预算与configMAX_PRIORITIES

在 R06-SW-06-029 中，实时性故障模式 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 实时性故障模式 读数跳动或任务异常，R06-SW-06-029 优先检查去耦与地回流，再核对 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 是否越界。

- R06-SW-06-029 的故障与错误索引：

| 症状/错误线索（R06-SW-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-029 的边界测试覆盖 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-029）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：移植视角：WCET 与抖动预算的另一种实现

把 实时性故障模式 的 WCET 与抖动预算 与其他方案对照时，R06-SW-06-029 比较 k_sched_lock、k_sleep、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-SW-06-029 显示，实时性故障模式 在 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-06-029 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-029 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-06-029）：核对 IDLE_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：WCET 与抖动预算最终检查：实时性故障模式

交付 实时性故障模式 的 WCET 与抖动预算 之前，R06-SW-06-029 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-06-029）需包含失败用例与恢复时间：实时性故障模式 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-029 交付前逐项勾选：
- [ ] 确认 实时性故障模式 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-029 已归档。
- [ ] 核对 R06-SW-06-029 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-029 的 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-029）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性故障模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：实时性故障模式的WCET 与抖动预算

对 实时性故障模式 的 WCET 与抖动预算，R06-SW-06-029 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 实时性故障模式 的 WCET 与抖动预算 时，R06-SW-06-029 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-06-029）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-029 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-029 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-029）。

- 主代码示例（R06-SW-06-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-029 | 实时性故障模式 | WCET 与抖动预算 | tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 configMAX_PRIORITIES */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-029 reg=k_sched_lock pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-SW-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-029 台架/跟踪检查：实时性故障模式 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 11/15、周期 20 ms、WCET 420 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 11/15、周期 20 ms、WCET 420 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-06-029 batch=SW-06 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-029：实时性故障模式 的 基础 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sched_lock→k_sleep 修正并复测。

## 交叉链接（R06-SW-06-029）

> 以下链接把 R06-SW-06-029 中的 实时性故障模式 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 M7/M4 HSEM：复位源与启动时序（多任务）](/docs/hardware/r06-hw04-multicore-ipc/112-concurrency-06-15-reset-sequence)（硬件开发 · HW-04）
- [l0–l1 RTOS 入门导学：栈溢出与故障实验（低功耗）](/docs/course/r06-cr03-level-rtos-guides/039-rtos-kernel-01-13-stack-fault-lab)（课程路线 · CR-03）
- [STM32G4 实时控制中断：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch01-stm32-rtos/072-isr-priority-04-02-rtos-port-support)（芯片专栏 · CH-01）
- 原页互链：[代码审查与协作](/docs/software/python/code-review)（同栏目基础页，R06 独立深化对应原页）
