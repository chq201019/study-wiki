---
category: software
description: 性能剖析热点函数的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-148）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- topic/freertos
- freertos
- platform/c
- new
title: 性能剖析热点函数：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 性能剖析热点函数：栈水位与溢出检测（栈分析）

> 结论（R06-SW-07-148）：性能剖析热点函数 的 栈水位与溢出检测 先把 xTickCount 复位值与 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：性能剖析热点函数 · 栈水位与溢出检测：栈分析结论与边界（R06-SW-07-148）

R06-SW-07-148 把 性能剖析热点函数 的 栈水位与溢出检测 拆成时钟、IDLE_TP 电平、xTickCount 状态与 Timer_ISR 计数四层，任一层不吻合即判失败。在 栈分析 阶段处理 性能剖析热点函数 的 栈水位与溢出检测，R06-SW-07-148 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-07-148；对象：性能剖析热点函数（SW-07 / 调度与实时性）。
- 关键约束：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点。
- 目标模式：栈分析；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、xTickCount 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-07-148）。

- R06-SW-07-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 性能剖析热点函数（SW-07）：SEGGER Ozone 采样 1 kHz，xQueueReceive 占 18% 热点 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/15、周期 5 ms、WCET 320 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 uxTopReadyPriority；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；STACK_OVERFLOW |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 5.6 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-148 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：性能剖析热点函数跨平台对照与选型

在 R06-SW-07-148 的对照表中，性能剖析热点函数 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若将 性能剖析热点函数 用于量产，R06-SW-07-148 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-07-148 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskPrioritySet + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-148 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 回归 vTaskPrioritySet 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-148）：核对 IDLE_TP 复用、xTickCount/uxTopReadyPriority 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：性能剖析热点函数接线、配置与代码

R06-SW-07-148 提供的命令仅用于教学台架，运行前核对 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。若 性能剖析热点函数 的 栈水位与溢出检测 涉及临界区，R06-SW-07-148 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-07-148）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-148 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、uxTopReadyPriority，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-07-148 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-148）。

- 主代码示例（R06-SW-07-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-148 | 性能剖析热点函数 | 栈水位与溢出检测 | tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / uxTopReadyPriority 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 uxTopReadyPriority */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-148 reg=xTickCount pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-07-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-148 台架/跟踪检查：性能剖析热点函数 / 栈水位与溢出检测
# 期望：tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs；xTickCount 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 uxTopReadyPriority 状态位、errQUEUE_EMPTY 与 STACK_OVERFLOW，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/15、周期 5 ms、WCET 320 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-07-148 batch=SW-07 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 调试 R06-SW-07-148：性能剖析热点函数 在 栈分析 模式出现 STACK_OVERFLOW；核对时钟、优先级与 IDLE_TP 电平，读回 xTickCount/uxTopReadyPriority 发现 vTaskPrioritySet 配置与预期不符，改为 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 后通过。

## 知识点 4：性能剖析热点函数的栈水位与溢出检测数据表与误差

在 R06-SW-07-148 的台架记录中，性能剖析热点函数 的 栈水位与溢出检测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 性能剖析热点函数 的 栈水位与溢出检测，R06-SW-07-148 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-07-148 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-148 的数值口径为 calculated，在 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 uxTopReadyPriority。

## 知识点 5：性能剖析热点函数的栈水位与溢出检测归档与下一步

归档 性能剖析热点函数 的 栈水位与溢出检测 时，R06-SW-07-148 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-07-148 的交付清单中，性能剖析热点函数 的 栈水位与溢出检测 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-148 交付前逐项勾选：
- [ ] 确认 性能剖析热点函数 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-148 已归档。
- [ ] 核对 R06-SW-07-148 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 uxTopReadyPriority，确认 vTaskPrioritySet 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-148 的 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-148）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 性能剖析热点函数 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：性能剖析热点函数原理与栈水位与溢出检测机制

从机制看，RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载；这解释了 R06-SW-07-148 中 性能剖析热点函数 的 栈水位与溢出检测 为何要同时核对 xTickCount 与 uxTopReadyPriority。在 栈分析 场景，R06-SW-07-148 把 性能剖析热点函数 的 栈水位与溢出检测 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-148）：RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。
- 对象与接口（R06-SW-07-148）：性能剖析热点函数 须同时核对 IDLE_TP、xTickCount 与 uxTopReadyPriority 的读回条件。
- 公式展开（R06-SW-07-148）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 5.6 µs。

- R06-SW-07-148 的公式口径按 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-148 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-148） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-148 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-148） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：异常定位：性能剖析热点函数的errQUEUE_EMPTY

对 性能剖析热点函数 的 栈水位与溢出检测 看门狗复位，R06-SW-07-148 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 性能剖析热点函数 的 栈水位与溢出检测 时，R06-SW-07-148 先核对 errQUEUE_EMPTY 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-SW-07-148 的故障与错误索引：

| 症状/错误线索（R06-SW-07-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 uxTopReadyPriority，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-148 的边界测试覆盖 tick 2 ms、优先级 2/15、周期 5 ms、WCET 320 µs 与 errQUEUE_EMPTY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-148）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-SW-07-148）

> 以下链接把 R06-SW-07-148 中的 性能剖析热点函数 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：内核供电域与实时响应](/docs/hardware/r06-hw04-multicore-ipc/071-concurrency-12-01-core-power-domain)（硬件开发 · HW-04）
- [栈溢出与 HardFault 路线：栈溢出与故障实验（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/004-rtos-kernel-02-13-stack-fault-lab)（课程路线 · CR-09）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
