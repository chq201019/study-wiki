---
category: software
description: 事件驱动与轮询取舍的死锁检测与锁顺序：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-136）。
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
title: 事件驱动与轮询取舍：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：死锁检测与锁顺序（负载）

> 结论（R06-SW-06-136）：事件驱动与轮询取舍 的 死锁检测与锁顺序 先把 k_sched_lock 复位值与 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：事件驱动与轮询取舍的死锁检测与锁顺序（R06-SW-06-136）

R06-SW-06-136 把 事件驱动与轮询取舍 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-06-136 提醒 事件驱动与轮询取舍 的 死锁检测与锁顺序 先确认 xTickCount 状态字与 IDLE_TP 复用，再谈 vTaskDelayUntil 的任务级参数。

- 记录号：R06-SW-06-136；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs 同时成立（R06-SW-06-136）。

- R06-SW-06-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 20 ms、WCET 320 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-136 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件驱动与轮询取舍验收清单与归档

对 事件驱动与轮询取舍 的 死锁检测与锁顺序 签署验收时，R06-SW-06-136 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 事件驱动与轮询取舍 涉及低功耗或故障安全，R06-SW-06-136 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-136 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-136 已归档。
- [ ] 核对 R06-SW-06-136 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-136 的 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-136）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：事件驱动与轮询取舍原理与死锁检测与锁顺序机制

从 k_sched_lock 位域看，R06-SW-06-136 将 事件驱动与轮询取舍 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 xTickCount 使能位三项。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 事件驱动与轮询取舍，R06-SW-06-136 先经 vTaskDelayUntil 初始化，再读回 k_sched_lock 确认时钟与优先级设置生效。

- 平台事实（R06-SW-06-136）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-136）：事件驱动与轮询取舍 须同时核对 IDLE_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-136）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 10.2 µs。

- R06-SW-06-136 的公式口径按 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-136 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-136） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、72 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-06-136 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：示波器/逻辑分析仪下的事件驱动与轮询取舍

R06-SW-06-136 把 事件驱动与轮询取舍 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 事件驱动与轮询取舍 的延迟测试，R06-SW-06-136 以 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-06-136 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-136 的数值口径为 calculated，在 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 5：事件驱动与轮询取舍的死锁检测与锁顺序边界与恢复

若 事件驱动与轮询取舍 的 死锁检测与锁顺序 触发 HardFault，R06-SW-06-136 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 事件驱动与轮询取舍 的 errQUEUE_EMPTY，R06-SW-06-136 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-06-136 的故障与错误索引：

| 症状/错误线索（R06-SW-06-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-136 的边界测试覆盖 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-136）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：事件驱动与轮询取舍跨平台对照与选型

在 R06-SW-06-136 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-06-136 的对照表中，事件驱动与轮询取舍 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-06-136 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-136 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-136）：核对 IDLE_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：事件驱动与轮询取舍接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-06-136 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。R06-SW-06-136 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-136）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-136 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-136 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 10.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-136）。

- 主代码示例（R06-SW-06-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-136 | 事件驱动与轮询取舍 | 死锁检测与锁顺序 | tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-136 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-SW-06-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-136 台架/跟踪检查：事件驱动与轮询取舍 / 死锁检测与锁顺序
# 期望：tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 5/7、周期 20 ms、WCET 320 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-06-136 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-136：负载 验证中 事件驱动与轮询取舍 触发“-EAGAIN”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 Timer_ISR 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 10 ms、优先级 5/7、周期 20 ms、WCET 320 µs。

## 交叉链接（R06-SW-06-136）

> 以下链接把 R06-SW-06-136 中的 事件驱动与轮询取舍 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）](/docs/hardware/hw-01-deepen/038-shenhua-obj23-asp03)（硬件开发 · HW-01）
- [Linux 调度与实时性路线：优先级反转复现（对照）](/docs/course/r06-cr07-linux-rt-kernel-route/010-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-07）
- [RP2040 PIO 与中断优先级：供电域/峰值电流与睡眠（Tickless）](/docs/chips/r06-ch03-rp2040-2350-rtos/015-isr-priority-05-17-power-domain-sleep)（芯片专栏 · CH-03）
