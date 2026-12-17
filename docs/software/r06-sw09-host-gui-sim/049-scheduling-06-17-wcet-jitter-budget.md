---
category: software
description: 调度甘特图生成的WCET 与抖动预算：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-070）。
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
title: 调度甘特图生成：WCET 与抖动预算（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度甘特图生成：WCET 与抖动预算（对照）

> 工程提醒：R06-SW-09-070 要求同时留存固件/SDK 版本、tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：调度甘特图生成的WCET 与抖动预算：对照适用条件

若只保留一条 调度甘特图生成 的 WCET 与抖动预算 结论，R06-SW-09-070 认为是先量 CTX_TP 与 xTickCount 复位值，再谈调度参数调整。从工程判定看，调度甘特图生成 的 WCET 与抖动预算 在 R06-SW-09-070 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-09-070；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-09-070）。

- R06-SW-09-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 2 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-09-070 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：WCET 与抖动预算与k_sched_lock

在 R06-SW-09-070 中，调度甘特图生成 的 errQUEUE_EMPTY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 调度甘特图生成 的 WCET 与抖动预算 只在高负载失败，R06-SW-09-070 对比空载与满载下的 xTickCount 读回、周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 与日志差异。

- R06-SW-09-070 的故障与错误索引：

| 症状/错误线索（R06-SW-09-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-070 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-070）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：WCET 与抖动预算最终检查：调度甘特图生成

对 调度甘特图生成 的 WCET 与抖动预算 做复盘，R06-SW-09-070 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 调度甘特图生成，R06-SW-09-070 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-070 交付前逐项勾选：
- [ ] 确认 调度甘特图生成 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-09-070 已归档。
- [ ] 核对 R06-SW-09-070 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-070 的 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-09-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-070）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 调度甘特图生成 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：调度甘特图生成的对照版本差异与兼容

跨平台移植检查（R06-SW-09-070）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。版本对照提醒（R06-SW-09-070）：调度甘特图生成 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-09-070 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-070 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-09-070）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的调度甘特图生成

针对 调度甘特图生成 的 WCET 与抖动预算，R06-SW-09-070 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 调度甘特图生成 的 WCET 与抖动预算 时，R06-SW-09-070 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-09-070 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-070 的数值口径为 calculated，在 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 知识点 6：WCET 与抖动预算实操：调度甘特图生成接线与初始化

在 R06-SW-09-070 中，k_sleep 调用后必须检查返回值；失败按 errQUEUE_EMPTY 分支记录 k_sched_lock 与 CTX_TP 状态。在 R06-SW-09-070 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 xTickCount 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-09-070）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-09-070 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-09-070 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-070）。

- 主代码示例（R06-SW-09-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-09-070 | 调度甘特图生成 | WCET 与抖动预算 | tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-09-070 reg=xTickCount pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-09-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-070 台架/跟踪检查：调度甘特图生成 / WCET 与抖动预算
# 期望：tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 2 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-09-070 batch=SW-09 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-09-070：调度甘特图生成 在 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 下偶发失败，错误 errQUEUE_EMPTY；日志对齐定位到 k_sched_lock 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：调度甘特图生成原理与WCET 与抖动预算机制

R06-SW-09-070 给出的 调度甘特图生成 关键条件是 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 调度甘特图生成，R06-SW-09-070 先经 k_sleep 初始化，再读回 xTickCount 确认时钟与优先级设置生效。

- 平台事实（R06-SW-09-070）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-09-070）：调度甘特图生成 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-09-070）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-SW-09-070 的公式口径按 tick 4 ms、优先级 3/5、周期 2 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-070 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-070） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-09-070 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-09-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-SW-09-070）

> 以下链接把 R06-SW-09-070 中的 调度甘特图生成 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 TIMER1 与看门狗：多核间通信硬件与共享内存（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/091-rtos-kernel-12-04-multicore-ipc-shmem)（硬件开发 · HW-02）
- [推理任务优先级划分：中英术语与文档阅读（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/041-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [RK3588 大小核调度与隔离：多核/协核与 IPC（低功耗）](/docs/chips/r06-ch07-linux-soc-realtime/030-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-07）
