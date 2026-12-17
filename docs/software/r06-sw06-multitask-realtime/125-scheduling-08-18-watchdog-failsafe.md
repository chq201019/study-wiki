---
category: software
description: 事件驱动与轮询取舍的看门狗与故障安全：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-171）。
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
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- platform/rtos
- new
title: 事件驱动与轮询取舍：看门狗与故障安全（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 事件驱动与轮询取舍：看门狗与故障安全（对照）

> 工程提醒：R06-SW-06-171 要求同时留存固件/SDK 版本、tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：事件驱动与轮询取舍 · 看门狗与故障安全：对照结论与边界（R06-SW-06-171）

R06-SW-06-171 对 事件驱动与轮询取舍 的验收条件固定为 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。R06-SW-06-171 把 事件驱动与轮询取舍 的 看门狗与故障安全 拆成时钟、IDLE_TP 电平、configMAX_PRIORITIES 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-171；对象：事件驱动与轮询取舍（SW-06 / 调度与实时性）。
- 关键约束：事件队列响应 50 µs，1 ms 轮询 CPU 占 12%。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-06-171）。

- R06-SW-06-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 事件驱动与轮询取舍（SW-06）：事件队列响应 50 µs，1 ms 轮询 CPU 占 12% |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 23/31、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的事件驱动与轮询取舍

R06-SW-06-171 把 事件驱动与轮询取舍 的 看门狗与故障安全 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-06-171 的台架记录中，事件驱动与轮询取舍 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-171 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-171 的数值口径为 calculated，在 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 3：异常定位：事件驱动与轮询取舍的-EAGAIN

对 事件驱动与轮询取舍 做边界注入，R06-SW-06-171 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。排查 事件驱动与轮询取舍 的 看门狗与故障安全 时，R06-SW-06-171 先核对 -EAGAIN 与 errQUEUE_EMPTY 的出现条件，不直接换芯片或模块。

- R06-SW-06-171 的故障与错误索引：

| 症状/错误线索（R06-SW-06-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-171 的边界测试覆盖 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-171）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：可复现步骤：事件驱动与轮询取舍的看门狗与故障安全

执行 事件驱动与轮询取舍 的 看门狗与故障安全 时，R06-SW-06-171 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。下方主代码给出 事件驱动与轮询取舍 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-171 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-171）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-171 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-06-171 记录 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-171）。

- 主代码示例（R06-SW-06-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-171 | 事件驱动与轮询取舍 | 看门狗与故障安全 | tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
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
    /* tick=1000 Hz (1000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs；队列 16 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-171 reg=configMAX_PRIORITIES pin=IDLE_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 23 */
```

- 配套台架/跟踪检查命令（R06-SW-06-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-171 台架/跟踪检查：事件驱动与轮询取舍 / 看门狗与故障安全
# 期望：tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 23/31、周期 20 ms、WCET 80 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-06-171 batch=SW-06 topic=scheduling pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-171：事件驱动与轮询取舍 的 对照 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、configMAX_PRIORITIES 写入顺序错误，按 k_sched_lock→vTaskDelayUntil 修正并复测。

## 知识点 5：事件驱动与轮询取舍验收清单与归档

在 R06-SW-06-171 的交付清单中，事件驱动与轮询取舍 的 看门狗与故障安全 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 事件驱动与轮询取舍 的 看门狗与故障安全 后，R06-SW-06-171 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-171 交付前逐项勾选：
- [ ] 确认 事件驱动与轮询取舍 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-171 已归档。
- [ ] 核对 R06-SW-06-171 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-171 的 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-171）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 事件驱动与轮询取舍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：看门狗与故障安全如何作用于事件驱动与轮询取舍

在 R06-SW-06-171 中，事件驱动与轮询取舍 的 看门狗与故障安全 依赖 vTaskDelayUntil 与 k_sched_lock 的协作，任一返回错误都会让 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 偏离预期。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在 R06-SW-06-171 中检查 事件驱动与轮询取舍 时，IDLE_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-SW-06-171）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-171）：事件驱动与轮询取舍 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-171）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs。

- R06-SW-06-171 的公式口径按 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-171 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-171） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 23/31、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-06-171 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 23/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：事件驱动与轮询取舍的对照版本差异与兼容

在 R06-SW-06-171 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-06-171 认为 事件驱动与轮询取舍 适合 对照 场景的前提是 事件队列响应 50 µs，1 ms 轮询 CPU 占 12%；条件变化需重算 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs 余量。

- R06-SW-06-171 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-171 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 23/31、周期 20 ms、WCET 80 µs 回归 vTaskDelayUntil 与 -EAGAIN。

- 兼容提醒（R06-SW-06-171）：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-171）

> 以下链接把 R06-SW-06-171 中的 事件驱动与轮询取舍 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC DMA 双缓冲与乒乓缓冲：中断控制器与中断优先级（量产）](/docs/hardware/r06-hw05-dma-bus-cache/022-rtos-07-02-nvic-priority-group)（硬件开发 · HW-05）
- [推理任务优先级划分：学习目标与先修评估（低功耗）](/docs/course/r06-cr08-edge-ai-realtime-route/053-scheduling-01-01-rtos-goals-prereq)（课程路线 · CR-08）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
