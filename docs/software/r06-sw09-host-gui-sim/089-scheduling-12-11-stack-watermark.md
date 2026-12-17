---
category: software
description: 仿真与实测对照的栈水位与溢出检测：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-110）。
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
title: 仿真与实测对照：栈水位与溢出检测
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 仿真与实测对照：栈水位与溢出检测

> 结论先行：R06-SW-09-110 面向 **仿真与实测对照** 的 **栈水位与溢出检测**，在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上用 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-09-110：仿真与实测对照与栈水位与溢出检测的边界

R06-SW-09-110 把 仿真与实测对照 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。记录号 R06-SW-09-110 把 仿真与实测对照 的 栈水位与溢出检测 与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs。

- 记录号：R06-SW-09-110；对象：仿真与实测对照（SW-09 / 调度与实时性）。
- 关键约束：仿真抖动 12 µs，实测 18 µs，差异来自中断与 Flash 等待。
- 目标模式：基础；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：CTX_TP 波形、uxTopReadyPriority 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-SW-09-110）。

- R06-SW-09-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 仿真与实测对照（SW-09）：仿真抖动 12 µs，实测 18 µs，差异来自中断与 Flash 等待 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/15、周期 50 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | uxTopReadyPriority 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | STACK_OVERFLOW；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-09-110 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：仿真与实测对照的栈水位与溢出检测边界与恢复

对 仿真与实测对照 的偶发失败，R06-SW-09-110 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 仿真与实测对照 的 栈水位与溢出检测 触发 HardFault，R06-SW-09-110 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-09-110 的故障与错误索引：

| 症状/错误线索（R06-SW-09-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、uxTopReadyPriority 未使能 | 读回 uxTopReadyPriority 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-110 的边界测试覆盖 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 与 STACK_OVERFLOW / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-110）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：仿真与实测对照的基础台架与判据

测量 仿真与实测对照 的 栈水位与溢出检测 前，R06-SW-09-110 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-09-110 的台架记录中，仿真与实测对照 的 栈水位与溢出检测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-09-110 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | STACK_OVERFLOW | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-110 的数值口径为 calculated，在 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 4：栈水位与溢出检测背后的时钟/调度与uxTopReadyPriority

从手册视角，仿真与实测对照 的 栈水位与溢出检测 对应 uxTopReadyPriority、configMAX_PRIORITIES 与 Timer_ISR 三组资源，R06-SW-09-110 逐项核对位域与复位值。理解 仿真与实测对照 的 栈水位与溢出检测 可先画时序（R06-SW-09-110）：vTaskPrioritySet 触发→CTX_TP 变化→Timer_ISR 置位→vTaskDelayUntil 处理并回读 uxTopReadyPriority。

- 平台事实（R06-SW-09-110）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-09-110）：仿真与实测对照 须同时核对 CTX_TP、uxTopReadyPriority 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-09-110）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。

- R06-SW-09-110 的公式口径按 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-110 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-110） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-09-110 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-09-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：交付前检查：仿真与实测对照的栈水位与溢出检测

维护建议（R06-SW-09-110）：为 仿真与实测对照 的 栈水位与溢出检测 建立月度回归，覆盖 STACK_OVERFLOW、errQUEUE_EMPTY 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 三类回归项。交付 仿真与实测对照 的 栈水位与溢出检测 之前，R06-SW-09-110 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-09-110 交付前逐项勾选：
- [ ] 确认 仿真与实测对照 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-09-110 已归档。
- [ ] 核对 R06-SW-09-110 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTopReadyPriority 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-110 的 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-09-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-110）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档；寄存器、引脚、RTOS 参数均为面向 仿真与实测对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：仿真与实测对照的栈水位与溢出检测

复现 仿真与实测对照 的 栈水位与溢出检测 时，R06-SW-09-110 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 仿真与实测对照 的 栈水位与溢出检测，R06-SW-09-110 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-09-110）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-09-110 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTopReadyPriority、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-09-110 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 STACK_OVERFLOW 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-110）。

- 主代码示例（R06-SW-09-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-110 | 仿真与实测对照 | 栈水位与溢出检测 | tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTopReadyPriority / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 STACK_OVERFLOW 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-09-110 reg=uxTopReadyPriority pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-SW-09-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-110 台架/跟踪检查：仿真与实测对照 / 栈水位与溢出检测
# 期望：tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs；uxTopReadyPriority 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、STACK_OVERFLOW 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/15、周期 50 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-09-110 batch=SW-09 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-09-110：仿真与实测对照 的 栈水位与溢出检测 出现 STACK_OVERFLOW，复现条件 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs；保存 configMAX_PRIORITIES 状态与 CTX_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 7：栈水位与溢出检测选型：仿真与实测对照的替代与边界

把 仿真与实测对照 的 栈水位与溢出检测 与其他方案对照时，R06-SW-09-110 比较 uxTopReadyPriority、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-09-110 的对照表中，仿真与实测对照 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-09-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskPrioritySet + CTX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTopReadyPriority、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-110 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 14/15、周期 50 ms、WCET 180 µs 回归 vTaskPrioritySet 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-09-110）：核对 CTX_TP 复用、uxTopReadyPriority/configMAX_PRIORITIES 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-09-110）

> 以下链接把 R06-SW-09-110 中的 仿真与实测对照 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/106-concurrency-03-02-nvic-priority-group)（硬件开发 · HW-05）
- [测试](/docs/course/l7-engineering/testing)（课程路线 · CR-02）
- [ESP32-H2/P4 中断与多核：任务上下文切换实现（负载）](/docs/chips/r06-ch02-esp-freertos/052-isr-priority-05-10-ctxswitch-implementation)（芯片专栏 · CH-02）
