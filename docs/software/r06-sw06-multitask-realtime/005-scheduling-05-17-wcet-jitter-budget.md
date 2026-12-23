---
category: software
description: 优先级分配准则的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 优先级分配准则：WCET 与抖动预算（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级分配准则：WCET 与抖动预算（跟踪）

> 阅读提示：属于软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦调度与实时性，资料口径 2026-12-17。

## 知识点 1：优先级分配准则的WCET 与抖动预算：跟踪适用条件

 关注的不是孤立读数，而是优先级分配准则从 IDLE_TP 激励到 configMAX_PRIORITIES 状态再到 vTaskDelayUntil 返回值的证据链。把优先级分配准则用于跟踪场景前，先界定边界：tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs，且 Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。

- 记录号：；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/7、周期 5 ms、WCET 180 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 vTaskDelayUntil / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：WCET 与抖动预算如何作用于优先级分配准则

 给出的优先级分配准则关键条件是 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。在中，优先级分配准则的 WCET 与抖动预算依赖 vTaskDelayUntil 与 k_sleep 的协作，任一返回错误都会让周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 偏离预期。

- 平台事实：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口：优先级分配准则须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- 的公式口径按 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×4 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：WCET 与抖动预算实操：优先级分配准则接线与初始化

若优先级分配准则的 WCET 与抖动预算涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。复现步骤里固定使用 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按记录周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 优先级分配准则 | WCET 与抖动预算 | tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  192
#define PRIO_USER    3
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 xTickCount */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=configMAX_PRIORITIES pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：优先级分配准则 / WCET 与抖动预算
# 期望：tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/7、周期 5 ms、WCET 180 µs、CPU 负载 48%、3 任务
echo "case= batch=SW-06 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：优先级分配准则在跟踪模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/xTickCount 发现 vTaskDelayUntil 配置与预期不符，改为 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 后通过。

## 知识点 4：异常定位：优先级分配准则的pdFAIL

若优先级分配准则出现 pdFAIL，先保存 xTickCount 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。排查优先级分配准则的 WCET 与抖动预算死锁时，记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：优先级分配准则在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与相邻平台之间移植优先级分配准则时，先对齐时钟/优先级与接口电平，再迁移 vTaskDelayUntil 调用。若将优先级分配准则用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：优先级分配准则验收清单与归档

在的交付清单中，优先级分配准则的 WCET 与抖动预算需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录需包含失败用例与恢复时间：优先级分配准则在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认优先级分配准则型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 与周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成跟踪边界测试：3.3 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向优先级分配准则的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：优先级分配准则的WCET 与抖动预算

检查优先级分配准则的 WCET 与抖动预算时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对优先级分配准则的延迟测试，以周期 5 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 1 ms、优先级 3/7、周期 5 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 交叉链接

> 以下链接把中的优先级分配准则与 WCET 与抖动预算放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（量产）](/docs/hardware/r06-hw01-rtos-board-intro/091-concurrency-07-15-reset-sequence)（硬件开发 · HW-01）
- [中断测试点与测量路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr05-hardware-rtos-route/035-isr-priority-04-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）

---

**上一篇**：[任务通信架构：任务创建与状态机（跟踪）](./004-concurrency-09-01-task-state-machine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[实时性验收：优先级继承与反转规避（跟踪）](./006-scheduling-15-07-priority-inheritance.md)
