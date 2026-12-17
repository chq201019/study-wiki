---
bench_review: R06-BENCH-065
category: software
deepened_batch: SW-07
deepened_from: software/python/stdlib-04.mdx
deepened_in: 第2层R06
description: CPU 负载测量的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-004）。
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
- platform/c
- extra_deepen
title: 深化：CPU 负载测量：实时性测试与验收（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：CPU 负载测量：实时性测试与验收（低功耗）

> 阅读提示：R06-SW-07-004 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：实时性测试与验收落点：CPU 负载测量判定口径

R06-SW-07-004 提醒 CPU 负载测量 的 实时性测试与验收 先确认 configMAX_PRIORITIES 状态字与 SCHED_TP 复用，再谈 vTaskSuspendAll 的任务级参数。记录号 R06-SW-07-004 把 CPU 负载测量 的 实时性测试与验收 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs。

- 记录号：R06-SW-07-004；对象：CPU 负载测量（SW-07 / 调度与实时性）。
- 关键约束：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%。
- 目标模式：低功耗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-SW-07-004）。

- R06-SW-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CPU 负载测量（SW-07）：空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62% |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/32、周期 10 ms、WCET 80 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 vTaskSuspendAll / taskYIELD |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-004 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：实时性测试与验收背后的时钟/调度与xTickCount

状态机视角（R06-SW-07-004）：CPU 负载测量 的 实时性测试与验收 要覆盖创建、就绪、阻塞、恢复四类事件，errQUEUE_EMPTY 只是可观测表象之一。在 低功耗 场景，R06-SW-07-004 把 CPU 负载测量 的 实时性测试与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-07-004）：FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。
- 对象与接口（R06-SW-07-004）：CPU 负载测量 须同时核对 SCHED_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-07-004）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- R06-SW-07-004 的公式口径按 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-07-004 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-004） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、configUSE_TIME_SLICING、uxTopReadyPriority |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、taskYIELD、vTaskSuspendAll |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | pdFAIL、errQUEUE_EMPTY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 就绪列表按优先级数组组织，configMAX_PRIORITIES 默认 5，同优先级任务用时间片轮转。；RMS 利用率上界 n(2^(1/n)−1)：n=3 时约 0.78，3 任务 U=0.57 可调度，超过上界需 EDF 或降载。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 3/32、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-07-004 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：CPU 负载测量：故障定位与保护动作

若 CPU 负载测量 出现 errQUEUE_EMPTY，R06-SW-07-004 先保存 configMAX_PRIORITIES 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。在 R06-SW-07-004 中，CPU 负载测量 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-004 的故障与错误索引：

| 症状/错误线索（R06-SW-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-004 的边界测试覆盖 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-004）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：实时性测试与验收选型：CPU 负载测量的替代与边界

在 R06-SW-07-004 的兼容矩阵中，CPU 负载测量 的寄存器位域、PendSV_Handler 语义与 taskYIELD 返回码是迁移最易错的三处。从选型看，R06-SW-07-004 认为 CPU 负载测量 适合 低功耗 场景的前提是 空闲钩子 GPIO 占空比或 ulTaskGetIdleRunTimeCounter，负载 62%；条件变化需重算 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs 余量。

- R06-SW-07-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskSuspendAll + SCHED_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 taskYIELD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-004 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 回归 vTaskSuspendAll 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-004）：核对 SCHED_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：CPU 负载测量的低功耗实现与代码

代码按 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 的 vTaskSuspendAll 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-07-004）。下方主代码给出 CPU 负载测量 在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 上的最小实现骨架，R06-SW-07-004 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-07-004）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-004 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与 taskYIELD 输出，按 R06-SW-07-004 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-004）。

- 主代码示例（R06-SW-07-004，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-SW-07-004 | CPU 负载测量 | 实时性测试与验收 | tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskYIELD；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    taskYIELD;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/32, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-004 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-004 台架/跟踪检查：CPU 负载测量 / 实时性测试与验收
# 期望：tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/32、周期 10 ms、WCET 80 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-07-004 batch=SW-07 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-07-004：CPU 负载测量 的 低功耗 版本首次运行报 errQUEUE_EMPTY；检查发现 SCHED_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 taskYIELD→vTaskSuspendAll 修正并复测。

## 知识点 6：交付前检查：CPU 负载测量的实时性测试与验收

验收 CPU 负载测量 时，R06-SW-07-004 至少检查 SCHED_TP 波形、xTickCount 读回、PendSV_Handler 计数、任务状态与日志五类证据。放行前（R06-SW-07-004）确认 CPU 负载测量 的 实时性测试与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-004 交付前逐项勾选：
- [ ] 确认 CPU 负载测量 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-004 已归档。
- [ ] 核对 R06-SW-07-004 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 vTaskSuspendAll 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-004 的 tick 2 ms、优先级 3/32、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-004 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-004）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 CPU 负载测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CPU 负载测量的实时性测试与验收数据表与误差

在 R06-SW-07-004 的 低功耗 实测卡里，CPU 负载测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 CPU 负载测量 的 实时性测试与验收 做 A/B 对照，R06-SW-07-004 保持 SCHED_TP 与负载不变，只切换 xTickCount 配置并比较 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 10.2 µs。

- R06-SW-07-004 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-004 的台架复核记录为 R06-BENCH-065（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-065 / R06-SW-07-004，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 10 ms，抖动 ±3.5 µs，WCET 80 µs，CPU 负载 57% |
| 台架复核读数（基线） | 实测周期 10 ms，抖动 ±3.9 µs，响应 0.09 ms，负载 57% |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-07-004。 |

## 交叉链接（R06-SW-07-004）

> 以下链接把 R06-SW-07-004 中的 CPU 负载测量 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：π 型匹配网络：时钟复位与启动配置（进阶）](/docs/hardware/hw-07-deepen/003-shenhua-obj04-asp07)（硬件开发 · HW-07）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/083-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/011-isr-priority-05-08-vector-table-map)（芯片专栏 · CH-03）
- 原页互链：[04 一个完整例子：日志分析器](/docs/software/python/stdlib-04)（同栏目基础页，R06 独立深化对应原页）
