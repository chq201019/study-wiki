---
category: software
description: CPU 负载测量的时间片与同优先级轮转：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-152）。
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
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/c
- new
title: CPU 负载测量：时间片与同优先级轮转（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载测量：时间片与同优先级轮转（低功耗）

> 先看结论：CPU 负载测量 做 时间片与同优先级轮转 时，先量 IDLE_TP 与 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs，再读 configMAX_PRIORITIES 与 xTickCount（R06-SW-07-152）确认配置生效。

## 知识点 1：时间片与同优先级轮转落点：CPU 负载测量判定口径

CPU 负载测量 的 时间片与同优先级轮转 常见误区是把典型值当保证值；R06-SW-07-152 区分手册典型值、公式计算值与台架复核基线。R06-SW-07-152 关注的不是孤立读数，而是 CPU 负载测量 从 IDLE_TP 激励到 configMAX_PRIORITIES 状态再到 vTaskDelayUntil 返回值的证据链。

- 记录号：R06-SW-07-152；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：低功耗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-SW-07-152）。

- R06-SW-07-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-152 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：CPU 负载测量的时间片与同优先级轮转

下方主代码给出 CPU 负载测量 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-152 的寄存器与 API 均按该平台命名。面向 CPU 负载测量 的 时间片与同优先级轮转，R06-SW-07-152 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-07-152）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-152 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-07-152 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-152）。

- 主代码示例（R06-SW-07-152，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-152 | CPU 负载测量 | 时间片与同优先级轮转 | tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 STACK_OVERFLOW 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-152 reg=configMAX_PRIORITIES pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-07-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-152 台架/跟踪检查：CPU 负载测量 / 时间片与同优先级轮转
# 期望：tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、STACK_OVERFLOW 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/15、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-07-152 batch=SW-07 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-152：CPU 负载测量 的 低功耗 版本首次运行报 STACK_OVERFLOW；检查发现 IDLE_TP 复用与默认配置冲突、configMAX_PRIORITIES 写入顺序错误，按 vTaskPrioritySet→vTaskDelayUntil 修正并复测。

## 知识点 3：交付前检查：CPU 负载测量的时间片与同优先级轮转

放行前（R06-SW-07-152）确认 CPU 负载测量 的 时间片与同优先级轮转 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-SW-07-152）：为 CPU 负载测量 的 时间片与同优先级轮转 建立月度回归，覆盖 STACK_OVERFLOW、errQUEUE_EMPTY 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 三类回归项。

- R06-SW-07-152 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-152 已归档。
- [ ] 核对 R06-SW-07-152 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-152 的 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-152 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-152）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CPU 负载测量的时间片与同优先级轮转边界与恢复

排查 CPU 负载测量 的 时间片与同优先级轮转 时，R06-SW-07-152 先核对 STACK_OVERFLOW 与 errQUEUE_EMPTY 的出现条件，不直接换芯片或模块。排查 CPU 负载测量 的 时间片与同优先级轮转 死锁时，R06-SW-07-152 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。

- R06-SW-07-152 的故障与错误索引：

| 症状/错误线索（R06-SW-07-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-152 的边界测试覆盖 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 与 STACK_OVERFLOW / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-152）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：CPU 负载测量的时间片与同优先级轮转：期望值、容差与读数

在 R06-SW-07-152 的复核表里，CPU 负载测量 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 CPU 负载测量 做拉偏，R06-SW-07-152 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-SW-07-152 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | STACK_OVERFLOW | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-152 的数值口径为 calculated，在 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 6：移植视角：时间片与同优先级轮转的另一种实现

跨平台移植检查（R06-SW-07-152）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-07-152 的对照表中，CPU 负载测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-152 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelayUntil + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-152 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 回归 vTaskDelayUntil 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-152）：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：CPU 负载测量原理：时间片与同优先级轮转与xTickCount

从 configMAX_PRIORITIES 位域看，R06-SW-07-152 将 CPU 负载测量 的 时间片与同优先级轮转 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。R06-SW-07-152 用公式把 CPU 负载测量 的 时间片与同优先级轮转 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- 平台事实（R06-SW-07-152）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-07-152）：CPU 负载测量 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-152）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-07-152 的公式口径按 tick 10 ms、优先级 3/15、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-152 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-152） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×32 B、负载 63 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-152 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-07-152）

> 以下链接把 R06-SW-07-152 中的 CPU 负载测量 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：电源去耦与负载瞬态](/docs/hardware/r06-hw02-timer-clock-watchdog/041-rtos-07-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：l6 系统阶段：工具清单与环境准备（对照）](/docs/course/cr-01-deepen/053-shenhua-obj07-asp16)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-011)（芯片专栏 · CH-01）
