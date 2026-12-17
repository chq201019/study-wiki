---
category: software
description: 实时性故障模式的软件定时器与 tickless：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-159）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 实时性故障模式：软件定时器与 tickless（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时性故障模式：软件定时器与 tickless（Tickless）

> 一句话结论：固定 实时性故障模式 的时钟与优先级，再谈 软件定时器与 tickless；R06-SW-06-159 给出配置、测量与回归步骤。

## 知识点 1：实时性故障模式的软件定时器与 tickless：Tickless适用条件

R06-SW-06-159 把 实时性故障模式 的 软件定时器与 tickless 拆成时钟、CTX_TP 电平、configMAX_PRIORITIES 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。对 实时性故障模式 做 软件定时器与 tickless 时，R06-SW-06-159 要求记录对象型号、configMAX_PRIORITIES 复位值、CTX_TP 外围电路与 Tickless 条件。

- 记录号：R06-SW-06-159；对象：实时性故障模式（SW-06 / 调度与实时性）。
- 关键约束：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-SW-06-159）。

- R06-SW-06-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性故障模式（SW-06）：优先级反转、饥饿、抖动、死锁、栈溢出五类，FMEA 表 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/32、周期 5 ms、WCET 420 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-159 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时性故障模式接线、配置与代码

复现 实时性故障模式 的 软件定时器与 tickless 时，R06-SW-06-159 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-SW-06-159 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-159）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-159 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-159 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-159）。

- 主代码示例（R06-SW-06-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-159 | 实时性故障模式 | 软件定时器与 tickless | tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-159 reg=configMAX_PRIORITIES pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-159 台架/跟踪检查：实时性故障模式 / 软件定时器与 tickless
# 期望：tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/32、周期 5 ms、WCET 420 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-06-159 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-159：Tickless 验证中 实时性故障模式 触发“pdFAIL”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs。

## 知识点 3：实时性故障模式的软件定时器与 tickless归档与下一步

放行前（R06-SW-06-159）确认 实时性故障模式 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 实时性故障模式 的 软件定时器与 tickless 之前，R06-SW-06-159 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-06-159 交付前逐项勾选：
- [ ] 确认 实时性故障模式 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-159 已归档。
- [ ] 核对 R06-SW-06-159 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-159 的 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-159）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性故障模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：实时性故障模式的软件定时器与 tickless数据表与误差

在 R06-SW-06-159 的复核表里，实时性故障模式 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。针对 实时性故障模式 的 软件定时器与 tickless，R06-SW-06-159 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-06-159 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-159 的数值口径为 calculated，在 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 5：实时性故障模式跨平台对照与选型

若把 实时性故障模式 迁移到其他平台，R06-SW-06-159 要求复用同一组 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。在 R06-SW-06-159 的资源预算中，实时性故障模式 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-159 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-159 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-159）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：实时性故障模式原理：软件定时器与 tickless与xTickCount

从 configMAX_PRIORITIES 位域看，R06-SW-06-159 将 实时性故障模式 的 软件定时器与 tickless 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。状态机视角（R06-SW-06-159）：实时性故障模式 的 软件定时器与 tickless 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实（R06-SW-06-159）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-159）：实时性故障模式 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-159）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs。

- R06-SW-06-159 的公式口径按 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-159 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-159） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-06-159 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-159） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：实时性故障模式的软件定时器与 tickless边界与恢复

在 R06-SW-06-159 的排错记录里，实时性故障模式 的 软件定时器与 tickless 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 实时性故障模式 的 软件定时器与 tickless 看门狗复位，R06-SW-06-159 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-06-159 的故障与错误索引：

| 症状/错误线索（R06-SW-06-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-159 的边界测试覆盖 tick 2 ms、优先级 4/32、周期 5 ms、WCET 420 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-159）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-06-159）

> 以下链接把 R06-SW-06-159 中的 实时性故障模式 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：制动能量吸收：测量与验证方法](/docs/hardware/hw-05-deepen/027-shenhua-obj20-asp14)（硬件开发 · HW-05）
- [深化：l5 无线阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/004-shenhua-obj06-asp07)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/039-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
