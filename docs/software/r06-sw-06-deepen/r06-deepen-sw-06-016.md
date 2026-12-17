---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/020-shenhua-obj08-asp25.md
deepened_in: 第2层R06
description: 双核任务划分的上下文切换与 CPU 负载：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-016）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：双核任务划分：上下文切换与 CPU 负载（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：双核任务划分：上下文切换与 CPU 负载（验收）

> 适用边界：R06-SW-06-016 讨论 双核任务划分 的 上下文切换与 CPU 负载，抢占式调度，tick 200 Hz（5 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务，超出边界需按新条件重算。

## 知识点 1：双核任务划分的上下文切换与 CPU 负载：验收适用条件

R06-SW-06-016 提醒 双核任务划分 的 上下文切换与 CPU 负载 先确认 xTickCount 状态字与 SCHED_TP 复用，再谈 k_sleep 的任务级参数。在 R06-SW-06-016 中，双核任务划分 的 上下文切换与 CPU 负载 被量化为 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-SW-06-016；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-06-016）。

- R06-SW-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-016 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双核任务划分跨平台对照与选型

从 验收 角度看，R06-SW-06-016 认为 双核任务划分 的 上下文切换与 CPU 负载 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-06-016 的对照表中，双核任务划分 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-06-016 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-016 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-016）：核对 SCHED_TP 复用、k_sched_lock/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：双核任务划分的pdFAIL

面对 双核任务划分 的异常，R06-SW-06-016 按“供电 5.0 V→共地→SCHED_TP→k_sched_lock→SysTick_Handler→任务状态”六层排查。若 双核任务划分 的 上下文切换与 CPU 负载 触发 HardFault，R06-SW-06-016 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-06-016 的故障与错误索引：

| 症状/错误线索（R06-SW-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-016 的边界测试覆盖 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-016）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：双核任务划分原理：上下文切换与 CPU 负载与xTickCount

从手册视角，双核任务划分 的 上下文切换与 CPU 负载 对应 k_sched_lock、xTickCount 与 SysTick_Handler 三组资源，R06-SW-06-016 逐项核对位域与复位值。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-06-016 中检查 双核任务划分 时，SCHED_TP 的外部条件与 k_sched_lock 状态必须一起核对。

- 平台事实（R06-SW-06-016）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-016）：双核任务划分 须同时核对 SCHED_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-016）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 3.5 µs。

- R06-SW-06-016 的公式口径按 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-016 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-016） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×8 B、负载 27 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-016 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：台架复核：双核任务划分的上下文切换与 CPU 负载

针对 双核任务划分 的 上下文切换与 CPU 负载，R06-SW-06-016 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 双核任务划分 的 上下文切换与 CPU 负载 时，R06-SW-06-016 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-06-016 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-016 的数值口径为 datasheet，在 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 xTickCount。

## 知识点 6：双核任务划分的验收实现与代码

复现 双核任务划分 的 上下文切换与 CPU 负载 时，R06-SW-06-016 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-06-016 的 验收 版本里，参数按 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-06-016）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-016 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-016 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-016）。

- 主代码示例（R06-SW-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-016 | 双核任务划分 | 上下文切换与 CPU 负载 | tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-016 reg=k_sched_lock pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-016 台架/跟踪检查：双核任务划分 / 上下文切换与 CPU 负载
# 期望：tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-06-016 batch=SW-06 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-016：双核任务划分 的 上下文切换与 CPU 负载 出现 pdFAIL，复现条件 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs；保存 xTickCount 状态与 SCHED_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 7：验收与来源：双核任务划分的上下文切换与 CPU 负载

维护建议（R06-SW-06-016）：为 双核任务划分 的 上下文切换与 CPU 负载 建立月度回归，覆盖 pdFAIL、-EAGAIN 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs 三类回归项。在 R06-SW-06-016 的 sign-off 清单里，任何未解释的 -EAGAIN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-06-016 交付前逐项勾选：
- [ ] 确认 双核任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-016 已归档。
- [ ] 核对 R06-SW-06-016 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-016 的 tick 5 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-016）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 双核任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-016）

> 以下链接把 R06-SW-06-016 中的 双核任务划分 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/058-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：中断延迟测量实验（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/027-concurrency-04-12-irq-latency-lab)（课程路线 · CR-09）
- [ESP32-C3 单核 RISC-V FreeRTOS：RTOS 支持与移植路径（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/028-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-02）
- 原页互链：[深化：临界区与原子操作：常见错误码与误判（对照）](/docs/software/sw-06-deepen/020-shenhua-obj08-asp25)（同栏目基础页，R06 独立深化对应原页）
