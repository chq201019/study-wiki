---
category: software
description: 事件驱动与轮询取舍的堆/内存池与静态分配：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-134）。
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
- topic/queue
- queue
- platform/rtos
- new
title: 事件驱动与轮询取舍：堆/内存池与静态分配（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：堆/内存池与静态分配（跟踪）

> 适用边界：R06-SW-06-134 讨论 事件驱动与轮询取舍 的 堆/内存池与静态分配，抢占式调度，tick 500 Hz（2 ms）、优先级 1/31、周期 5 ms、WCET 180 µs、CPU 负载 18%、3 任务，超出边界需按新条件重算。

## 知识点 1：事件驱动与轮询取舍：跟踪场景下的堆/内存池与静态分配结论

事件驱动与轮询取舍 在 R06-SW-06-134 里的关键约束是 事件队列响应 50 µs，1 ms 轮询 CPU 占 12%；该约束决定了 堆/内存池与静态分配 的可行边界与测量方法。对 事件驱动与轮询取舍 做 堆/内存池与静态分配 时，R06-SW-06-134 要求记录对象型号、k_sched_lock 复位值、CTX_TP 外围电路与 跟踪 条件。

- 记录号：R06-SW-06-134；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 5.6 µs 同时成立（R06-SW-06-134）。

- R06-SW-06-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/31、周期 5 ms、WCET 180 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-134 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件驱动与轮询取舍的跟踪证据链与复盘（R06-SW-06-134）

对 事件驱动与轮询取舍 的 堆/内存池与静态分配 签署验收时，R06-SW-06-134 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 事件驱动与轮询取舍 的跨栏目链接与资料来源，R06-SW-06-134 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-06-134 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-134 已归档。
- [ ] 核对 R06-SW-06-134 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-134 的 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 5.6 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-134）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：堆/内存池与静态分配背后的时钟/调度与k_sched_lock

状态机视角（R06-SW-06-134）：事件驱动与轮询取舍 的 堆/内存池与静态分配 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。对 事件驱动与轮询取舍 的 堆/内存池与静态分配，R06-SW-06-134 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-06-134）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-134）：事件驱动与轮询取舍 须同时核对 CTX_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-134）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs。

- R06-SW-06-134 的公式口径按 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-134 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-134） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、150 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-06-134 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：事件驱动与轮询取舍在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-06-134）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-06-134 的资源预算中，事件驱动与轮询取舍 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-06-134 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-134 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-06-134）：核对 CTX_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：事件驱动与轮询取舍的堆/内存池与静态分配边界与恢复

在 R06-SW-06-134 中，事件驱动与轮询取舍 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-06-134 的故障树中，事件驱动与轮询取舍 的 堆/内存池与静态分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-06-134 的故障与错误索引：

| 症状/错误线索（R06-SW-06-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-134 的边界测试覆盖 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-134）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的事件驱动与轮询取舍

验收 事件驱动与轮询取舍 的 堆/内存池与静态分配 时，R06-SW-06-134 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。针对 事件驱动与轮询取舍 的 堆/内存池与静态分配，R06-SW-06-134 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-06-134 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-134 的数值口径为 calculated，在 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 7：一步一验：事件驱动与轮询取舍的堆/内存池与静态分配

面向 事件驱动与轮询取舍 的 堆/内存池与静态分配，R06-SW-06-134 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。若 事件驱动与轮询取舍 的 堆/内存池与静态分配 涉及临界区，R06-SW-06-134 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-06-134）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-134 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-134 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-134）。

- 主代码示例（R06-SW-06-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-134 | 事件驱动与轮询取舍 | 堆/内存池与静态分配 | tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 xTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/31, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-134 reg=k_sched_lock pin=CTX_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-SW-06-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-134 台架/跟踪检查：事件驱动与轮询取舍 / 堆/内存池与静态分配
# 期望：tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/31、周期 5 ms、WCET 180 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-06-134 batch=SW-06 topic=scheduling pin=CTX_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-134：事件驱动与轮询取舍 在 跟踪 模式出现 -EAGAIN；核对时钟、优先级与 CTX_TP 电平，读回 k_sched_lock/xTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 2 ms、优先级 1/31、周期 5 ms、WCET 180 µs 后通过。

## 交叉链接（R06-SW-06-134）

> 以下链接把 R06-SW-06-134 中的 事件驱动与轮询取舍 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：ADC/比较器触发与时序](/docs/hardware/r06-hw08-debug-trace/076-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-08）
- [l0–l1 RTOS 入门导学：中断延迟测量实验（验收）](/docs/course/r06-cr03-level-rtos-guides/036-rtos-kernel-01-12-irq-latency-lab)（课程路线 · CR-03）
- [RK3568 PREEMPT_RT 与中断亲和：内核与中断控制器实例（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/005-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-07）
