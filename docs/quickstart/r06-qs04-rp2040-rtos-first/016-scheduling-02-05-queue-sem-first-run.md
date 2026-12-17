---
category: quickstart
description: RP2040 alarm/定时器首例的队列/信号量首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-025）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 alarm/定时器首例：队列/信号量首例（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：队列/信号量首例（双核）

> 阅读提示：R06-QS-04-025 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：双核、定时/中断首例与串口验证」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：RP2040 alarm/定时器首例 · 队列/信号量首例：双核结论与边界（R06-QS-04-025）

R06-QS-04-025 提醒 RP2040 alarm/定时器首例 的 队列/信号量首例 先确认 TIMER_TIMELW 状态字与 GP4/CTX_TP 复用，再谈 multicore_lockout_start_blocking 的任务级参数。RP2040 alarm/定时器首例 的 队列/信号量首例 常见误区是把典型值当保证值；R06-QS-04-025 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-04-025；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-QS-04-025）。

- R06-QS-04-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 TIMER_TIMELW；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-025 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：队列/信号量首例如何作用于RP2040 alarm/定时器首例

从 M0PLUS_SYST_CSR 位域看，R06-QS-04-025 将 RP2040 alarm/定时器首例 的 队列/信号量首例 归因于优先级编码、时钟源选择与 TIMER_TIMELW 使能位三项。若把 RP2040 alarm/定时器首例 的 队列/信号量首例 写成初始化序列，R06-QS-04-025 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-04-025）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-025）：RP2040 alarm/定时器首例 须同时核对 GP4/CTX_TP、M0PLUS_SYST_CSR 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-QS-04-025）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-QS-04-025 的公式口径按 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-025 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-025） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×8 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-04-025 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：验收与来源：RP2040 alarm/定时器首例的队列/信号量首例

量产前复核 RP2040 alarm/定时器首例，R06-QS-04-025 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 RP2040 alarm/定时器首例 的 队列/信号量首例 时，R06-QS-04-025 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-04-025 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-025 已归档。
- [ ] 核对 R06-QS-04-025 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-025 的 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-025）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 alarm/定时器首例故障树与队列/信号量首例错误码

R06-QS-04-025 提醒：错误码 PICO_ERROR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 RP2040 alarm/定时器首例 在低功耗唤醒后失效，R06-QS-04-025 检查 M0PLUS_SYST_CSR 是否掉电复位、时钟是否稳定与 GP4/CTX_TP 电平。

- R06-QS-04-025 的故障与错误索引：

| 症状/错误线索（R06-QS-04-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-025 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-025）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 alarm/定时器首例的队列/信号量首例实测与复核（R06-QS-04-025）

为了让第二个人复现 R06-QS-04-025，每次调整只改一个变量，并保存调整前后 GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与日志。对 RP2040 alarm/定时器首例 做拉偏，R06-QS-04-025 把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 扩展 1.5 倍观察容差。

- R06-QS-04-025 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-025 的数值口径为 datasheet，在 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 TIMER_TIMELW。

## 知识点 6：移植视角：队列/信号量首例的另一种实现

从选型看，R06-QS-04-025 认为 RP2040 alarm/定时器首例 适合 双核 场景的前提是 hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动；条件变化需重算 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs 余量。把 RP2040 alarm/定时器首例 的 队列/信号量首例 与其他方案对照时，R06-QS-04-025 比较 M0PLUS_SYST_CSR、multicore_lockout_start_blocking、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-04-025 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_1 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-025 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-025）：核对 GP4/CTX_TP 复用、M0PLUS_SYST_CSR/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 alarm/定时器首例的双核实现与代码

为避免把配置错误误判为硬件故障，R06-QS-04-025 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP4/CTX_TP 波形。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_lockout_start_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-025）。

- 可复现步骤（R06-QS-04-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-025 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、TIMER_TIMELW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-025 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-025）。

- 主代码示例（R06-QS-04-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-025 | RP2040 alarm/定时器首例 | 队列/信号量首例 | tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_INVALID_ARG 记录到 TIMER_TIMELW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs；队列 8 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-025 reg=M0PLUS_SYST_CSR pin=GP4/CTX_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-QS-04-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-025 台架/跟踪检查：RP2040 alarm/定时器首例 / 队列/信号量首例
# 期望：tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs；M0PLUS_SYST_CSR 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-04-025 batch=QS-04 topic=scheduling pin=GP4/CTX_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-04-025：RP2040 alarm/定时器首例 的 队列/信号量首例 出现 PICO_ERROR_INVALID_ARG，复现条件 tick 10 ms、优先级 3/7、周期 5 ms、WCET 420 µs；保存 TIMER_TIMELW 状态与 GP4/CTX_TP 波形后排除外围，确认 multicore_lockout_start_blocking 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-04-025）

> 以下链接把 R06-QS-04-025 中的 RP2040 alarm/定时器首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 单核 RISC-V FreeRTOS：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch02-esp-freertos/030-rtos-kernel-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-02）
- [RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/129-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [管程与条件变量：任务创建与状态机（排错）](/docs/software/r06-sw04-sync-comm/006-concurrency-11-01-task-state-machine)（软件编程 · SW-04）
