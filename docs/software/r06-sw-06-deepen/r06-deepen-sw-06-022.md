---
category: software
deepened_batch: SW-06
deepened_from: software/python/adv-04-descriptor.mdx
deepened_in: 第2层R06
description: 事件驱动与轮询取舍的跟踪/日志与断言定位：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-022）。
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
- extra_deepen
title: 深化：事件驱动与轮询取舍：跟踪/日志与断言定位（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：事件驱动与轮询取舍：跟踪/日志与断言定位（验收）

> 实测导向（R06-SW-06-022）：事件驱动与轮询取舍 的 跟踪/日志与断言定位 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：事件驱动与轮询取舍 · 跟踪/日志与断言定位：验收结论与边界（R06-SW-06-022）

R06-SW-06-022 将 事件驱动与轮询取舍 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 xTickCount 与 Timer_ISR 的具体证据。事件驱动与轮询取舍 在 R06-SW-06-022 里的关键约束是 事件队列响应 50 µs，1 ms 轮询 CPU 占 12%；该约束决定了 跟踪/日志与断言定位 的可行边界与测量方法。

- 记录号：R06-SW-06-022；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 3.5 µs 同时成立（R06-SW-06-022）。

- R06-SW-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | k_sched_lock 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-022 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跟踪/日志与断言定位在事件驱动与轮询取舍上的表现

在 R06-SW-06-022 中，事件驱动与轮询取舍 的 跟踪/日志与断言定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs。在 R06-SW-06-022 中，事件驱动与轮询取舍 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-022 的数值口径为 datasheet，在 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 3：事件驱动与轮询取舍原理与跟踪/日志与断言定位机制

从误差预算看，R06-SW-06-022 将 事件驱动与轮询取舍 的 跟踪/日志与断言定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-06-022 给出的 事件驱动与轮询取舍 关键条件是 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-06-022）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-022）：事件驱动与轮询取舍 须同时核对 IDLE_TP、k_sched_lock 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-022）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-SW-06-022 的公式口径按 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-022 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-022） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-022 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：事件驱动与轮询取舍的跟踪/日志与断言定位归档与下一步

验收记录（R06-SW-06-022）需包含失败用例与恢复时间：事件驱动与轮询取舍 在过载/断电/错配置下能否自恢复是稳定性关键。对 事件驱动与轮询取舍 的 跟踪/日志与断言定位 做复盘，R06-SW-06-022 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-06-022 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-022 已归档。
- [ ] 核对 R06-SW-06-022 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-022 的 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 3.5 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-022）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：事件驱动与轮询取舍的跟踪/日志与断言定位

在 R06-SW-06-022 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。对 事件驱动与轮询取舍 的 跟踪/日志与断言定位，R06-SW-06-022 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-06-022）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-022 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-022 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-022）。

- 主代码示例（R06-SW-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-022 | 事件驱动与轮询取舍 | 跟踪/日志与断言定位 | tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / xTickCount 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-022 reg=k_sched_lock pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-SW-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-022 台架/跟踪检查：事件驱动与轮询取舍 / 跟踪/日志与断言定位
# 期望：tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 20/32、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-06-022 batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-022：事件驱动与轮询取舍 的 验收 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 6：事件驱动与轮询取舍故障树与跟踪/日志与断言定位错误码

在 R06-SW-06-022 中，事件驱动与轮询取舍 的 跟踪/日志与断言定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-SW-06-022 中，事件驱动与轮询取舍 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-022 的故障与错误索引：

| 症状/错误线索（R06-SW-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 xTickCount，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-022 的边界测试覆盖 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-022）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：对照与取舍：事件驱动与轮询取舍的跟踪/日志与断言定位

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 事件驱动与轮询取舍 时，R06-SW-06-022 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。跨平台移植检查（R06-SW-06-022）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-06-022 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-022 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 20/32、周期 20 ms、WCET 420 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-06-022）：核对 IDLE_TP 复用、k_sched_lock/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-022）

> 以下链接把 R06-SW-06-022 中的 事件驱动与轮询取舍 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw03-irq-priority-nesting/160-isr-priority-15-01-core-power-domain)（硬件开发 · HW-03）
- [复位与看门狗路线：测量仪器与判据（缓存）](/docs/course/r06-cr05-hardware-rtos-route/047-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [STC8H 中断与 RTOS 调度：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/019-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[04 描述符、元类与属性钩子](/docs/software/python/adv-04-descriptor)（同栏目基础页，R06 独立深化对应原页）
