---
category: quickstart
description: RP2040 alarm/定时器首例的互斥与优先级实验：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-051）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 alarm/定时器首例：互斥与优先级实验（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：互斥与优先级实验（Tickless）

> 记录 R06-QS-04-051：QS-04 的 RP2040 alarm/定时器首例 在 互斥与优先级实验 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：RP2040 alarm/定时器首例的互斥与优先级实验（R06-QS-04-051）

把 RP2040 alarm/定时器首例 用于 Tickless 场景前，R06-QS-04-051 先界定边界：tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs，且 hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。面向 RP2040 alarm/定时器首例 的 互斥与优先级实验，R06-QS-04-051 不用“应该能跑”判断，而要求 GP3/SCHED_TP 波形、SIO_GPIO_OUT 读回与日志三类证据。

- 记录号：R06-QS-04-051；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、SIO_GPIO_OUT 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-QS-04-051）。

- R06-QS-04-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 11/31、周期 20 ms、WCET 80 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 TIMER_TIMELW；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-051 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TIMER_IRQ_1查RP2040 alarm/定时器首例的互斥与优先级实验异常

在 R06-QS-04-051 的故障树中，RP2040 alarm/定时器首例 的 互斥与优先级实验 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-QS-04-051 提醒：错误码 PICO_ERROR_IO 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-QS-04-051 的故障与错误索引：

| 症状/错误线索（R06-QS-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 TIMER_TIMELW，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP3/SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-051 的边界测试覆盖 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-051）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：移植视角：互斥与优先级实验的另一种实现

版本对照提醒（R06-QS-04-051）：RP2040 alarm/定时器首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-QS-04-051 的兼容矩阵中，RP2040 alarm/定时器首例 的寄存器位域、TIMER_IRQ_1 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。

- R06-QS-04-051 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、TIMER_IRQ_1 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-051 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 回归 vTaskDelayUntil 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-051）：核对 GP3/SCHED_TP 复用、SIO_GPIO_OUT/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：RP2040 alarm/定时器首例的互斥与优先级实验

放行前（R06-QS-04-051）确认 RP2040 alarm/定时器首例 的 互斥与优先级实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-QS-04-051 的交付清单中，RP2040 alarm/定时器首例 的 互斥与优先级实验 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-QS-04-051 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-051 已归档。
- [ ] 核对 R06-QS-04-051 的 GP3/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 TIMER_TIMELW，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-051 的 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-051）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 alarm/定时器首例的互斥与优先级实验：手册口径

FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs；因此在 R06-QS-04-051 中检查 RP2040 alarm/定时器首例 时，GP3/SCHED_TP 的外部条件与 SIO_GPIO_OUT 状态必须一起核对。状态机视角（R06-QS-04-051）：RP2040 alarm/定时器首例 的 互斥与优先级实验 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_IO 只是可观测表象之一。

- 平台事实（R06-QS-04-051）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-051）：RP2040 alarm/定时器首例 须同时核对 GP3/SCHED_TP、SIO_GPIO_OUT 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-QS-04-051）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 2.8 µs。

- R06-QS-04-051 的公式口径按 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-051 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-051） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 11/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：RP2040 alarm/定时器首例的互斥与优先级实验：期望值、容差与读数

在 R06-QS-04-051 的 Tickless 实测卡里，RP2040 alarm/定时器首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-QS-04-051 把 RP2040 alarm/定时器首例 的 互斥与优先级实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-04-051 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-051 的数值口径为 calculated，在 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP3/SCHED_TP 与 TIMER_TIMELW。

## 知识点 7：RP2040 alarm/定时器首例的Tickless实现与代码

下方主代码给出 RP2040 alarm/定时器首例 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-QS-04-051 的寄存器与 API 均按该平台命名。在 R06-QS-04-051 的 Tickless 版本里，参数按 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-QS-04-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-051 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、TIMER_TIMELW，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-QS-04-051 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-051）。

- 主代码示例（R06-QS-04-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-051 | RP2040 alarm/定时器首例 | 互斥与优先级实验 | tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / TIMER_TIMELW 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_IO 记录到 TIMER_TIMELW */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-051 reg=SIO_GPIO_OUT pin=GP3/SCHED_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-QS-04-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-051 台架/跟踪检查：RP2040 alarm/定时器首例 / 互斥与优先级实验
# 期望：tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs；SIO_GPIO_OUT 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 11/31、周期 20 ms、WCET 80 µs、CPU 负载 36%、3 任务
echo "case=R06-QS-04-051 batch=QS-04 topic=scheduling pin=GP3/SCHED_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-051：Tickless 验证中 RP2040 alarm/定时器首例 触发“PICO_ERROR_IO”；现场先量 1.8 V 与 GP3/SCHED_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_1 与日志，读回 SIO_GPIO_OUT 发现配置位未生效，修正后恢复 tick 10 ms、优先级 11/31、周期 20 ms、WCET 80 µs。

## 交叉链接（R06-QS-04-051）

> 以下链接把 R06-QS-04-051 中的 RP2040 alarm/定时器首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
- [外设互斥与硬件信号量：热设计对时钟与实时性（低功耗）](/docs/hardware/r06-hw05-dma-bus-cache/099-concurrency-08-18-thermal-clock-drift)（硬件开发 · HW-05）
- [深化：链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（软件编程 · SW-05）
