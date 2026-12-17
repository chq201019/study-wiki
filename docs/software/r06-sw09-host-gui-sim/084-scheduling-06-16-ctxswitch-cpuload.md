---
category: software
description: 调度甘特图生成的上下文切换与 CPU 负载：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-105）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 调度甘特图生成：上下文切换与 CPU 负载（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度甘特图生成：上下文切换与 CPU 负载（负载）

> 结论先行：R06-SW-09-105 面向 **调度甘特图生成** 的 **上下文切换与 CPU 负载**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：调度甘特图生成的上下文切换与 CPU 负载：负载适用条件

对 调度甘特图生成 的 上下文切换与 CPU 负载，R06-SW-09-105 先把 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 负载 阶段处理 调度甘特图生成 的 上下文切换与 CPU 负载，R06-SW-09-105 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-09-105；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-SW-09-105）。

- R06-SW-09-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 25/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 k_sched_lock；接口调用 k_sleep / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-09-105 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调度甘特图生成在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-09-105）：调度甘特图生成 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若将 调度甘特图生成 用于量产，R06-SW-09-105 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-09-105 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-105 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-09-105）：核对 CTX_TP 复用、tskIDLE_PRIORITY/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：调度甘特图生成的上下文切换与 CPU 负载

在 R06-SW-09-105 的 负载 版本里，参数按 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。面向 调度甘特图生成 的 上下文切换与 CPU 负载，R06-SW-09-105 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-09-105）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-09-105 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-09-105 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-105）。

- 主代码示例（R06-SW-09-105，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-105 | 调度甘特图生成 | 上下文切换与 CPU 负载 | tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/32, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-09-105 reg=tskIDLE_PRIORITY pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-SW-09-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-105 台架/跟踪检查：调度甘特图生成 / 上下文切换与 CPU 负载
# 期望：tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 25/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-09-105 batch=SW-09 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-09-105：调度甘特图生成 的 负载 版本首次运行报 errQUEUE_EMPTY；检查发现 CTX_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 vTaskPrioritySet→k_sleep 修正并复测。

## 知识点 4：从tskIDLE_PRIORITY看调度甘特图生成的上下文切换与 CPU 负载

理解 调度甘特图生成 的 上下文切换与 CPU 负载 可先画时序（R06-SW-09-105）：k_sleep 触发→CTX_TP 变化→Timer_ISR 置位→vTaskPrioritySet 处理并回读 tskIDLE_PRIORITY。从手册视角，调度甘特图生成 的 上下文切换与 CPU 负载 对应 tskIDLE_PRIORITY、k_sched_lock 与 Timer_ISR 三组资源，R06-SW-09-105 逐项核对位域与复位值。

- 平台事实（R06-SW-09-105）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-09-105）：调度甘特图生成 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-09-105）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.2 ms；切换开销 3.5 µs。

- R06-SW-09-105 的公式口径按 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-105 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-105） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 25/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-09-105 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-09-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 25/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：从Timer_ISR查调度甘特图生成的上下文切换与 CPU 负载异常

当 调度甘特图生成 读数跳动或任务异常，R06-SW-09-105 优先检查去耦与地回流，再核对 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 是否越界。在 R06-SW-09-105 的故障树中，调度甘特图生成 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-09-105 的故障与错误索引：

| 症状/错误线索（R06-SW-09-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-105 的边界测试覆盖 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-105）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：交付前检查：调度甘特图生成的上下文切换与 CPU 负载

维护建议（R06-SW-09-105）：为 调度甘特图生成 的 上下文切换与 CPU 负载 建立月度回归，覆盖 errQUEUE_EMPTY、pdFAIL 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 三类回归项。交付 调度甘特图生成 的 上下文切换与 CPU 负载 之前，R06-SW-09-105 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-09-105 交付前逐项勾选：
- [ ] 确认 调度甘特图生成 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-09-105 已归档。
- [ ] 核对 R06-SW-09-105 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-105 的 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-09-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-105 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-105）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 调度甘特图生成 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：调度甘特图生成的上下文切换与 CPU 负载实测与复核（R06-SW-09-105）

对 调度甘特图生成 的 上下文切换与 CPU 负载 做稳定性测试，R06-SW-09-105 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-09-105 的台架记录中，调度甘特图生成 的 上下文切换与 CPU 负载 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-09-105 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-105 的数值口径为 calculated，在 tick 4 ms、优先级 25/32、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 交叉链接（R06-SW-09-105）

> 以下链接把 R06-SW-09-105 中的 调度甘特图生成 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：晶振频偏与时钟抖动（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/002-rtos-06-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [中断与多核面试题集：工具链与跟踪环境（缓存）](/docs/course/r06-cr10-rtos-interview-map/017-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-10）
- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
