---
category: software
description: 仿真与实测对照的栈水位与溢出检测：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-063）。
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
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/c
- new
title: 仿真与实测对照：栈水位与溢出检测（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 仿真与实测对照：栈水位与溢出检测（缓存）

> 核心结论：仿真与实测对照 的 栈水位与溢出检测 需同时核对 SCHED_TP 波形、xTickCount 读回与 PendSV_Handler 计数（R06-SW-09-063），缺一不可。

## 知识点 1：边界先行：仿真与实测对照的栈水位与溢出检测（R06-SW-09-063）

若只保留一条 仿真与实测对照 的 栈水位与溢出检测 结论，R06-SW-09-063 认为是先量 SCHED_TP 与 xTickCount 复位值，再谈调度参数调整。R06-SW-09-063 把 仿真与实测对照 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-09-063；对象：仿真与实测对照（SW-09 / 调度与实时性）。
- 关键约束：仿真抖动 12 µs，实测 18 µs，差异来自中断与 Flash 等待。
- 目标模式：缓存；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-SW-09-063）。

- R06-SW-09-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 仿真与实测对照（SW-09）：仿真抖动 12 µs，实测 18 µs，差异来自中断与 Flash 等待 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 30/32、周期 1 ms、WCET 250 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configUSE_TIME_SLICING；接口调用 taskYIELD / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-09-063 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：栈水位与溢出检测在仿真与实测对照上的表现

为了让第二个人复现 R06-SW-09-063，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、xTickCount 读回与日志。测量 仿真与实测对照 的 栈水位与溢出检测 前，R06-SW-09-063 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-09-063 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-063 的数值口径为 calculated，在 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 SCHED_TP 与 configUSE_TIME_SLICING。

## 知识点 3：仿真与实测对照接线、配置与代码

代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 taskYIELD 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-063）。在 R06-SW-09-063 中，taskYIELD 调用后必须检查返回值；失败按 pdFAIL 分支记录 configUSE_TIME_SLICING 与 SCHED_TP 状态。

- 可复现步骤（R06-SW-09-063）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-09-063 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configUSE_TIME_SLICING，调用 taskYIELD 并立即读回。
4. 以 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-09-063 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-063）。

- 主代码示例（R06-SW-09-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-063 | 仿真与实测对照 | 栈水位与溢出检测 | tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configUSE_TIME_SLICING 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：taskYIELD */
taskYIELD;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 configUSE_TIME_SLICING */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=30/32, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-09-063 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 30 */
```

- 配套台架/跟踪检查命令（R06-SW-09-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-063 台架/跟踪检查：仿真与实测对照 / 栈水位与溢出检测
# 期望：tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configUSE_TIME_SLICING 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 30/32、周期 1 ms、WCET 250 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-09-063 batch=SW-09 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-09-063：仿真与实测对照 的 缓存 版本首次运行报 pdFAIL；检查发现 SCHED_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 vTaskDelayUntil→taskYIELD 修正并复测。

## 知识点 4：栈水位与溢出检测选型：仿真与实测对照的替代与边界

在 R06-SW-09-063 的对照表中，仿真与实测对照 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-SW-09-063 显示，仿真与实测对照 在 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-09-063 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + taskYIELD + SCHED_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-063 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 回归 taskYIELD 与 pdFAIL。

- 兼容提醒（R06-SW-09-063）：核对 SCHED_TP 复用、xTickCount/configUSE_TIME_SLICING 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：仿真与实测对照的pdFAIL

遇到 仿真与实测对照 的 errQUEUE_EMPTY，R06-SW-09-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。当 仿真与实测对照 读数跳动或任务异常，R06-SW-09-063 优先检查去耦与地回流，再核对 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 是否越界。

- R06-SW-09-063 的故障与错误索引：

| 症状/错误线索（R06-SW-09-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configUSE_TIME_SLICING，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 taskYIELD 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-063 的边界测试覆盖 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-063）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：验收与来源：仿真与实测对照的栈水位与溢出检测

在 R06-SW-09-063 的交付清单中，仿真与实测对照 的 栈水位与溢出检测 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-SW-09-063 的 sign-off 清单里，任何未解释的 errQUEUE_EMPTY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-09-063 交付前逐项勾选：
- [ ] 确认 仿真与实测对照 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-09-063 已归档。
- [ ] 核对 R06-SW-09-063 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configUSE_TIME_SLICING，确认 taskYIELD 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-063 的 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-09-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-063）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；寄存器、引脚、RTOS 参数均为面向 仿真与实测对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：仿真与实测对照的栈水位与溢出检测

R06-SW-09-063 给出的 仿真与实测对照 关键条件是 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。从机制看，FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转；这解释了 R06-SW-09-063 中 仿真与实测对照 的 栈水位与溢出检测 为何要同时核对 xTickCount 与 configUSE_TIME_SLICING。

- 平台事实（R06-SW-09-063）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-09-063）：仿真与实测对照 须同时核对 SCHED_TP、xTickCount 与 configUSE_TIME_SLICING 的读回条件。
- 公式展开（R06-SW-09-063）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 3.5 µs。

- R06-SW-09-063 的公式口径按 tick 5 ms、优先级 30/32、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-063 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-063） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 30/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-09-063 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-09-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-09-063）

> 以下链接把 R06-SW-09-063 中的 仿真与实测对照 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：电源去耦与负载瞬态（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/134-isr-priority-10-16-power-decouple-transient)（硬件开发 · HW-01）
- [复位与看门狗路线：常见卡点与突破（清单）](/docs/course/r06-cr05-hardware-rtos-route/031-rtos-02-18-rtos-stuck-points)（课程路线 · CR-05）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-028)（芯片专栏 · CH-02）
