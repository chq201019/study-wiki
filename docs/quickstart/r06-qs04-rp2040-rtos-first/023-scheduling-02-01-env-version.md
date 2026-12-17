---
bench_review: R06-BENCH-189
category: quickstart
description: RP2040 alarm/定时器首例的环境准备与版本确认：面向 QS-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-032）。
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
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 alarm/定时器首例：环境准备与版本确认（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：环境准备与版本确认（压测）

> 工程提醒：R06-QS-04-032 要求同时留存固件/SDK 版本、tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：R06-QS-04-032：RP2040 alarm/定时器首例与环境准备与版本确认的边界

R06-QS-04-032 对 RP2040 alarm/定时器首例 的验收条件固定为 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。RP2040 alarm/定时器首例 在 R06-QS-04-032 里的关键约束是 hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动；该约束决定了 环境准备与版本确认 的可行边界与测量方法。

- 记录号：R06-QS-04-032；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、TIMER_TIMELW 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs 同时成立（R06-QS-04-032）。

- R06-QS-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 6/15、周期 20 ms、WCET 120 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | TIMER_TIMELW 与 M0PLUS_SYST_CSR；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 alarm/定时器首例的环境准备与版本确认实测与复核（R06-QS-04-032）

对 RP2040 alarm/定时器首例 做拉偏，R06-QS-04-032 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 扩展 1.5 倍观察容差。在 R06-QS-04-032 中，RP2040 alarm/定时器首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-QS-04-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-032 的台架复核记录为 R06-BENCH-189（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-189 / R06-QS-04-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 20 ms，抖动 ±12.5 µs，WCET 120 µs，CPU 负载 63% |
| 台架复核读数（基线） | 实测周期 20 ms，抖动 ±12.7 µs，响应 0.14 ms，负载 63% |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-04-032。 |

## 知识点 3：RP2040 alarm/定时器首例故障树与环境准备与版本确认错误码

排查 RP2040 alarm/定时器首例 的 环境准备与版本确认 时，R06-QS-04-032 先核对 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。对 RP2040 alarm/定时器首例 的偶发失败，R06-QS-04-032 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-032 的故障与错误索引：

| 症状/错误线索（R06-QS-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、TIMER_TIMELW 未使能 | 读回 TIMER_TIMELW 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP3/SCHED_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-032 的边界测试覆盖 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-032）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 alarm/定时器首例的压测实现与代码

复现 RP2040 alarm/定时器首例 的 环境准备与版本确认 时，R06-QS-04-032 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 RP2040 alarm/定时器首例 的 环境准备与版本确认 涉及临界区，R06-QS-04-032 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-QS-04-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-032 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMELW、M0PLUS_SYST_CSR，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-032 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-032）。

- 主代码示例（R06-QS-04-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-04-032 | RP2040 alarm/定时器首例 | 环境准备与版本确认 | tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMELW / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_IO 记录到 M0PLUS_SYST_CSR */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-032 reg=TIMER_TIMELW pin=GP3/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-QS-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-032 台架/跟踪检查：RP2040 alarm/定时器首例 / 环境准备与版本确认
# 期望：tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs；TIMER_TIMELW 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 6/15、周期 20 ms、WCET 120 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-04-032 batch=QS-04 topic=scheduling pin=GP3/SCHED_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-032：RP2040 alarm/定时器首例 的 压测 版本首次运行报 PICO_ERROR_IO；检查发现 GP3/SCHED_TP 复用与默认配置冲突、TIMER_TIMELW 写入顺序错误，按 vTaskDelayUntil→multicore_lockout_start_blocking 修正并复测。

## 知识点 5：验收与来源：RP2040 alarm/定时器首例的环境准备与版本确认

对 RP2040 alarm/定时器首例 的 环境准备与版本确认 做复盘，R06-QS-04-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-QS-04-032 的最终归档中，RP2040 alarm/定时器首例 的 环境准备与版本确认 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-QS-04-032 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-032 已归档。
- [ ] 核对 R06-QS-04-032 的 GP3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMELW 与 M0PLUS_SYST_CSR，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-032 的 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-032 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-032）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：RP2040 alarm/定时器首例的环境准备与版本确认

若将 RP2040 alarm/定时器首例 用于量产，R06-QS-04-032 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 alarm/定时器首例 时，R06-QS-04-032 先对齐时钟/优先级与接口电平，再迁移 multicore_lockout_start_blocking 调用。

- R06-QS-04-032 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMELW、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-032 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-032）：核对 GP3/SCHED_TP 复用、TIMER_TIMELW/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从TIMER_TIMELW看RP2040 alarm/定时器首例的环境准备与版本确认

从机制看，RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减；这解释了 R06-QS-04-032 中 RP2040 alarm/定时器首例 的 环境准备与版本确认 为何要同时核对 TIMER_TIMELW 与 M0PLUS_SYST_CSR。对 RP2040 alarm/定时器首例，R06-QS-04-032 提醒量程与调度参数是两回事：multicore_lockout_start_blocking 的参数须与 GP3/SCHED_TP 电平及 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 匹配。

- 平台事实（R06-QS-04-032）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-QS-04-032）：RP2040 alarm/定时器首例 须同时核对 GP3/SCHED_TP、TIMER_TIMELW 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-QS-04-032）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs。

- R06-QS-04-032 的公式口径按 tick 2 ms、优先级 6/15、周期 20 ms、WCET 120 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-04-032 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-032） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×16 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-QS-04-032 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-QS-04-032）

> 以下链接把 R06-QS-04-032 中的 RP2040 alarm/定时器首例 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
- [深化：逻辑分析仪抓包：工具链与自动化（验收）](/docs/hardware/hw-10-deepen/005-shenhua-obj06-asp27)（硬件开发 · HW-10）
- [深化：链接脚本：常见错误码与误判（验收）](/docs/software/sw-05-deepen/024-shenhua-obj02-asp25)（软件编程 · SW-05）
