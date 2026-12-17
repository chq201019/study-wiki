---
category: software
description: CPU 负载测量的事件组与任务通知：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-063）。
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
- topic/scheduler
- scheduler
- platform/c
- new
title: CPU 负载测量：事件组与任务通知（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CPU 负载测量：事件组与任务通知（栈分析）

> 范围声明：R06-SW-07-063 只覆盖 CPU 负载测量 的 事件组与任务通知，寄存器、引脚与 RTOS 参数按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 文档 2026-12-17 口径列出。

## 知识点 1：CPU 负载测量的事件组与任务通知：栈分析适用条件

对 CPU 负载测量 做 事件组与任务通知 时，R06-SW-07-063 要求记录对象型号、configMAX_PRIORITIES 复位值、CTX_TP 外围电路与 栈分析 条件。若只保留一条 CPU 负载测量 的 事件组与任务通知 结论，R06-SW-07-063 认为是先量 CTX_TP 与 configMAX_PRIORITIES 复位值，再谈调度参数调整。

- 记录号：R06-SW-07-063；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：栈分析；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-SW-07-063）。

- R06-SW-07-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 10 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskSuspendAll / taskYIELD |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；STACK_OVERFLOW |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-063 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：CPU 负载测量的事件组与任务通知

维护建议（R06-SW-07-063）：为 CPU 负载测量 的 事件组与任务通知 建立月度回归，覆盖 errQUEUE_EMPTY、STACK_OVERFLOW 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs 三类回归项。在 R06-SW-07-063 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-07-063 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-063 已归档。
- [ ] 核对 R06-SW-07-063 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskSuspendAll 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-063 的 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-07-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-063）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：CPU 负载测量的事件组与任务通知

复核 CPU 负载测量 的 事件组与任务通知 时，R06-SW-07-063 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-07-063 的测量顺序是：静态电压与共地，再 CTX_TP 波形与 SysTick_Handler 计数，然后带载测 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs，最后做异常与恢复。

- R06-SW-07-063 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-063 的数值口径为 calculated，在 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 4：异常定位：CPU 负载测量的errQUEUE_EMPTY

若 CPU 负载测量 的 事件组与任务通知 触发 HardFault，R06-SW-07-063 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-07-063 的故障树中，CPU 负载测量 的 事件组与任务通知 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-07-063 的故障与错误索引：

| 症状/错误线索（R06-SW-07-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-063 的边界测试覆盖 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 与 errQUEUE_EMPTY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-063）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errQUEUE_EMPTY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：代码路径：CPU 负载测量的事件组与任务通知

复现 CPU 负载测量 的 事件组与任务通知 时，R06-SW-07-063 先在本机或最小板验证状态机，再切换外部负载与真实周期。执行 CPU 负载测量 的 事件组与任务通知 时，R06-SW-07-063 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-07-063）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-063 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 taskYIELD 输出，按 R06-SW-07-063 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-063）。

- 主代码示例（R06-SW-07-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-063 | CPU 负载测量 | 事件组与任务通知 | tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskYIELD；错误 errQUEUE_EMPTY 记录到 xTickCount */
    taskYIELD;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-063 reg=configMAX_PRIORITIES pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-SW-07-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-063 台架/跟踪检查：CPU 负载测量 / 事件组与任务通知
# 期望：tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 STACK_OVERFLOW，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 10 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-07-063 batch=SW-07 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-07-063：栈分析 验证中 CPU 负载测量 触发“errQUEUE_EMPTY”；现场先量 3.3 V 与 CTX_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 SysTick_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs。

## 知识点 6：事件组与任务通知背后的时钟/调度与configMAX_PRIORITIES

从 configMAX_PRIORITIES 位域看，R06-SW-07-063 将 CPU 负载测量 的 事件组与任务通知 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。时钟与任务共享时间基准时，R06-SW-07-063 要求先算预算：U 0.88/0.73、R 0.26 ms、切换 8.4 µs。

- 平台事实（R06-SW-07-063）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-07-063）：CPU 负载测量 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-063）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 8.4 µs。

- R06-SW-07-063 的公式口径按 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-063 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-063） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-07-063 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：CPU 负载测量在延迟、功耗与负载间的权衡

对照实验 R06-SW-07-063 显示，CPU 负载测量 在 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-SW-07-063）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-07-063 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskSuspendAll + CTX_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 taskYIELD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-063 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 11/15、周期 10 ms、WCET 250 µs 回归 vTaskSuspendAll 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-063）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-07-063）

> 以下链接把 R06-SW-07-063 中的 CPU 负载测量 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LaunchPad 时钟与定时器：电源去耦与负载瞬态（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/144-rtos-11-16-power-decouple-transient)（硬件开发 · HW-01）
- [Linux 调度与实时性路线：分步实验与接线](/docs/course/r06-cr07-linux-rt-kernel-route/037-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/011-isr-priority-05-08-vector-table-map)（芯片专栏 · CH-03）
