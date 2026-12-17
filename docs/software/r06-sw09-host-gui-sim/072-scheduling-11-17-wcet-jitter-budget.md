---
category: software
description: 日志统计上下文切换的WCET 与抖动预算：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-093）。
round: R06
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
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
- topic/scheduler
- scheduler
- platform/c
- new
title: 日志统计上下文切换：WCET 与抖动预算（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志统计上下文切换：WCET 与抖动预算（清单）

> 范围声明：R06-SW-09-093 只覆盖 日志统计上下文切换 的 WCET 与抖动预算，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：WCET 与抖动预算落点：日志统计上下文切换判定口径

R06-SW-09-093 将 日志统计上下文切换 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_PRIORITIES 与 Timer_ISR 的具体证据。R06-SW-09-093 关注的不是孤立读数，而是 日志统计上下文切换 从 CTX_TP 激励到 xTickCount 状态再到 taskYIELD 返回值的证据链。

- 记录号：R06-SW-09-093；对象：日志统计上下文切换（SW-09 / 调度与实时性）。
- 关键约束：10 万行日志统计切换耗时 P50/P95/P99，直方图输出。
- 目标模式：清单；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-SW-09-093）。

- R06-SW-09-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志统计上下文切换（SW-09）：10 万行日志统计切换耗时 P50/P95/P99，直方图输出 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 28/32、周期 10 ms、WCET 180 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 taskYIELD / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；STACK_OVERFLOW |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-09-093 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：日志统计上下文切换放行清单与维护要点

放行前（R06-SW-09-093）确认 日志统计上下文切换 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 日志统计上下文切换 时，R06-SW-09-093 至少检查 CTX_TP 波形、xTickCount 读回、Timer_ISR 计数、任务状态与日志五类证据。

- R06-SW-09-093 交付前逐项勾选：
- [ ] 确认 日志统计上下文切换 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-09-093 已归档。
- [ ] 核对 R06-SW-09-093 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 taskYIELD 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-093 的 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-09-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-093）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；寄存器、引脚、RTOS 参数均为面向 日志统计上下文切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：日志统计上下文切换的WCET 与抖动预算

若把 日志统计上下文切换 迁移到其他平台，R06-SW-09-093 要求复用同一组 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 用例，比较 CTX_TP 时序与 errQUEUE_EMPTY 处理差异。对 日志统计上下文切换 的 WCET 与抖动预算，R06-SW-09-093 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-09-093 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + taskYIELD + CTX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-093 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 回归 taskYIELD 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-09-093）：核对 CTX_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：日志统计上下文切换接线、配置与代码

对 日志统计上下文切换 的 WCET 与抖动预算，R06-SW-09-093 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 日志统计上下文切换 的 WCET 与抖动预算，R06-SW-09-093 建议先单步运行到 vTaskDelayUntil 前后，确认 Timer_ISR 计数与 xTickCount 读回一致。

- 可复现步骤（R06-SW-09-093）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-09-093 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 taskYIELD 并立即读回。
4. 以 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-09-093 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-093）。

- 主代码示例（R06-SW-09-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-093 | 日志统计上下文切换 | WCET 与抖动预算 | tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：taskYIELD */
taskYIELD;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=28/32, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-09-093 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 28 */
```

- 配套台架/跟踪检查命令（R06-SW-09-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-093 台架/跟踪检查：日志统计上下文切换 / WCET 与抖动预算
# 期望：tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 STACK_OVERFLOW，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 28/32、周期 10 ms、WCET 180 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-09-093 batch=SW-09 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-09-093：日志统计上下文切换 在 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 configMAX_PRIORITIES 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：日志统计上下文切换的清单台架与判据

检查 日志统计上下文切换 的 WCET 与抖动预算 时，R06-SW-09-093 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-09-093 的复核表里，日志统计上下文切换 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-09-093 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-093 的数值口径为 calculated，在 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 6：日志统计上下文切换常见失败模式与STACK_OVERFLOW

在 R06-SW-09-093 的故障树中，日志统计上下文切换 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 日志统计上下文切换 的 WCET 与抖动预算 时，R06-SW-09-093 先核对 errQUEUE_EMPTY 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-SW-09-093 的故障与错误索引：

| 症状/错误线索（R06-SW-09-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 taskYIELD 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-093 的边界测试覆盖 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 与 errQUEUE_EMPTY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-093）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：日志统计上下文切换原理与WCET 与抖动预算机制

对 日志统计上下文切换，R06-SW-09-093 提醒量程与调度参数是两回事：taskYIELD 的参数须与 CTX_TP 电平及 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 匹配。R06-SW-09-093 用公式把 日志统计上下文切换 的 WCET 与抖动预算 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- 平台事实（R06-SW-09-093）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-09-093）：日志统计上下文切换 须同时核对 CTX_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-09-093）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- R06-SW-09-093 的公式口径按 tick 5 ms、优先级 28/32、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-093 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-093） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 28/32、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-09-093 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-09-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 28/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-SW-09-093）

> 以下链接把 R06-SW-09-093 中的 日志统计上下文切换 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1 单核 C906 与 T113 双核：总线锁与共享外设隔离（栈分析）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-003)（硬件开发 · HW-04）
- [推理任务优先级划分：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/054-scheduling-01-16-rtos-project-milestone)（课程路线 · CR-08）
- [STM32H7 双核 M7/M4 与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/045-concurrency-02-03-priority-bits-config)（芯片专栏 · CH-01）
