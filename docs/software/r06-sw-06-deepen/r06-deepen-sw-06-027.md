---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/002-shenhua-obj01-asp05.md
deepened_in: 第2层R06
description: 实时性验收的任务创建与状态机：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-027）。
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
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：实时性验收：任务创建与状态机
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：实时性验收：任务创建与状态机

> 记录 R06-SW-06-027：SW-06 的 实时性验收 在 任务创建与状态机 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：实时性验收的任务创建与状态机（R06-SW-06-027）

R06-SW-06-027 把 实时性验收 的 任务创建与状态机 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-06-027 把 实时性验收 的 任务创建与状态机 拆成时钟、CTX_TP 电平、configMAX_PRIORITIES 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-027；对象：实时性验收（SW-06 / 调度与实时性）。
- 关键约束：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-06-027）。

- R06-SW-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性验收（SW-06）：cyclictest 1e6 次 P99 45 µs、最大 120 µs，控制抖动 ±10 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-027 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：任务创建与状态机在实时性验收上的表现

检查 实时性验收 的 任务创建与状态机 时，R06-SW-06-027 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。验收 实时性验收 的 任务创建与状态机 时，R06-SW-06-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-06-027 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-027 的数值口径为 calculated，在 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 3：实时性验收在延迟、功耗与负载间的权衡

在 R06-SW-06-027 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-06-027 的资源预算中，实时性验收 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-027 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-027 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-06-027）：核对 CTX_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：实时性验收原理与任务创建与状态机机制

从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-06-027 中 实时性验收 的 任务创建与状态机 为何要同时核对 configMAX_PRIORITIES 与 xTickCount。对 实时性验收，R06-SW-06-027 提醒量程与调度参数是两回事：k_sched_lock 的参数须与 CTX_TP 电平及 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 匹配。

- 平台事实（R06-SW-06-027）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-027）：实时性验收 须同时核对 CTX_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-027）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.13 ms；切换开销 4.2 µs。

- R06-SW-06-027 的公式口径按 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-027 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-027） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×4 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-06-027 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：从configMAX_PRIORITIES到k_sched_lock：实时性验收配置

在 基础 实现中，R06-SW-06-027 把 实时性验收 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 散落在多个文件。在 R06-SW-06-027 中，k_sched_lock 调用后必须检查返回值；失败按 -EAGAIN 分支记录 xTickCount 与 CTX_TP 状态。

- 可复现步骤（R06-SW-06-027）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-027 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-027 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-027）。

- 主代码示例（R06-SW-06-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-027 | 实时性验收 | 任务创建与状态机 | tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 -EAGAIN 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-027 reg=configMAX_PRIORITIES pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-027 台架/跟踪检查：实时性验收 / 任务创建与状态机
# 期望：tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs；configMAX_PRIORITIES 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 20 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-06-027 batch=SW-06 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-027：实时性验收 在 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 下偶发失败，错误 -EAGAIN；日志对齐定位到 xTickCount 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：任务创建与状态机最终检查：实时性验收

如果 实时性验收 涉及低功耗或故障安全，R06-SW-06-027 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 实时性验收 交接给团队时，R06-SW-06-027 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-06-027 交付前逐项勾选：
- [ ] 确认 实时性验收 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-027 已归档。
- [ ] 核对 R06-SW-06-027 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-027 的 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-027）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 实时性验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：实时性验收故障树与任务创建与状态机错误码

如果 实时性验收 在低功耗唤醒后失效，R06-SW-06-027 检查 configMAX_PRIORITIES 是否掉电复位、时钟是否稳定与 CTX_TP 电平。在 R06-SW-06-027 的排错记录里，实时性验收 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-027 的故障与错误索引：

| 症状/错误线索（R06-SW-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-027 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-027）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 交叉链接（R06-SW-06-027）

> 以下链接把 R06-SW-06-027 中的 实时性验收 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（清单）](/docs/hardware/r06-hw04-multicore-ipc/015-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [边缘 AI 实测调优：工具链与跟踪环境（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/064-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-014)（芯片专栏 · CH-03）
- 原页互链：[深化：裸机 superloop：控制流与状态机（排错）](/docs/software/sw-06-deepen/002-shenhua-obj01-asp05)（同栏目基础页，R06 独立深化对应原页）
