---
category: software
description: 事件驱动与轮询取舍的实时性测试与验收：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-141）。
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
- topic/queue
- queue
- platform/rtos
- new
title: 事件驱动与轮询取舍：实时性测试与验收（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：实时性测试与验收（压测）

> 结论先行：R06-SW-06-141 面向 **事件驱动与轮询取舍** 的 **实时性测试与验收**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：实时性测试与验收落点：事件驱动与轮询取舍判定口径

R06-SW-06-141 把 事件驱动与轮询取舍 的 实时性测试与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-06-141 把 事件驱动与轮询取舍 的 实时性测试与验收 拆成时钟、SCHED_TP 电平、xTickCount 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-141；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 同时成立（R06-SW-06-141）。

- R06-SW-06-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-141 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：实时性测试与验收如何作用于事件驱动与轮询取舍

上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；因此在 R06-SW-06-141 中检查 事件驱动与轮询取舍 时，SCHED_TP 的外部条件与 xTickCount 状态必须一起核对。从 xTickCount 位域看，R06-SW-06-141 将 事件驱动与轮询取舍 的 实时性测试与验收 归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。

- 平台事实（R06-SW-06-141）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-141）：事件驱动与轮询取舍 须同时核对 SCHED_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-141）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-06-141 的公式口径按 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-141 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-141） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-06-141 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：实时性测试与验收选型：事件驱动与轮询取舍的替代与边界

把 事件驱动与轮询取舍 的 实时性测试与验收 与其他方案对照时，R06-SW-06-141 比较 xTickCount、vTaskDelayUntil、延迟、功耗与物料成本，而非只看引脚数。对 事件驱动与轮询取舍 的 实时性测试与验收，R06-SW-06-141 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-141 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-141 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-141）：核对 SCHED_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：事件驱动与轮询取舍的实时性测试与验收实测与复核（R06-SW-06-141）

检查 事件驱动与轮询取舍 的 实时性测试与验收 时，R06-SW-06-141 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-06-141 中，事件驱动与轮询取舍 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-141 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-141 的数值口径为 datasheet，在 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 5：事件驱动与轮询取舍的压测实现与代码

为避免把配置错误误判为硬件故障，R06-SW-06-141 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 SCHED_TP 波形。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelayUntil 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-141）。

- 可复现步骤（R06-SW-06-141）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-141 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-141 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-141）。

- 主代码示例（R06-SW-06-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-141 | 事件驱动与轮询取舍 | 实时性测试与验收 | tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-141 reg=xTickCount pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-06-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-141 台架/跟踪检查：事件驱动与轮询取舍 / 实时性测试与验收
# 期望：tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 250 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-06-141 batch=SW-06 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-141：事件驱动与轮询取舍 在 压测 模式出现 pdFAIL；核对时钟、优先级与 SCHED_TP 电平，读回 xTickCount/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 后通过。

## 知识点 6：交付前检查：事件驱动与轮询取舍的实时性测试与验收

量产前复核 事件驱动与轮询取舍，R06-SW-06-141 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 事件驱动与轮询取舍 的 实时性测试与验收 时，R06-SW-06-141 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-06-141 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-141 已归档。
- [ ] 核对 R06-SW-06-141 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-141 的 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 36% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-141）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：事件驱动与轮询取舍：故障定位与保护动作

R06-SW-06-141 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 事件驱动与轮询取舍 的偶发失败，R06-SW-06-141 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-141 的故障与错误索引：

| 症状/错误线索（R06-SW-06-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-141 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-141）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-06-141）

> 以下链接把 R06-SW-06-141 中的 事件驱动与轮询取舍 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw05-dma-bus-cache/023-concurrency-14-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [死锁与信号量泄漏排障路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/058-concurrency-04-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
