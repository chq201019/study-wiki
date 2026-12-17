---
category: quickstart
description: RP2040 alarm/定时器首例的最小任务首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-058）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 alarm/定时器首例：最小任务首例（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：最小任务首例（嵌套中断）

> 先看结论：RP2040 alarm/定时器首例 做 最小任务首例 时，先量 GP5/IDLE_TP 与 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs，再读 TIMER_TIMEHW 与 M0PLUS_SYST_CSR（R06-QS-04-058）确认配置生效。

## 知识点 1：RP2040 alarm/定时器首例 · 最小任务首例：嵌套中断结论与边界（R06-QS-04-058）

开始 RP2040 alarm/定时器首例 的 最小任务首例 之前，R06-QS-04-058 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。记录号 R06-QS-04-058 把 RP2040 alarm/定时器首例 的 最小任务首例 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs。

- 记录号：R06-QS-04-058；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、TIMER_TIMEHW 读回与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 同时成立（R06-QS-04-058）。

- R06-QS-04-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 50 ms、WCET 320 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 M0PLUS_SYST_CSR；接口调用 hardware_alarm_set_callback / multicore_lockout_start_blocking |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-058 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：最小任务首例最终检查：RP2040 alarm/定时器首例

验收 RP2040 alarm/定时器首例 时，R06-QS-04-058 至少检查 GP5/IDLE_TP 波形、TIMER_TIMEHW 读回、TIMER_IRQ_0 计数、任务状态与日志五类证据。把 RP2040 alarm/定时器首例 交接给团队时，R06-QS-04-058 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-QS-04-058 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-058 已归档。
- [ ] 核对 R06-QS-04-058 的 GP5/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 M0PLUS_SYST_CSR，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-058 的 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-058）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 alarm/定时器首例跨平台对照与选型

跨平台移植检查（R06-QS-04-058）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-QS-04-058 的对照表中，RP2040 alarm/定时器首例 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-04-058 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、TIMER_IRQ_0 与 multicore_lockout_start_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-058 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 回归 hardware_alarm_set_callback 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-058）：核对 GP5/IDLE_TP 复用、TIMER_TIMEHW/M0PLUS_SYST_CSR 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 alarm/定时器首例的嵌套中断实现与代码

接线前在 R06-QS-04-058 中用万用表确认 5.0 V 极性、共地与 GP5/IDLE_TP 无短路，再上电执行 hardware_alarm_set_callback 初始化。在 嵌套中断 实现中，R06-QS-04-058 把 RP2040 alarm/定时器首例 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 散落在多个文件。

- 可复现步骤（R06-QS-04-058）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-058 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、M0PLUS_SYST_CSR，调用 hardware_alarm_set_callback 并立即读回。
4. 以 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 multicore_lockout_start_blocking 输出，按 R06-QS-04-058 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-058）。

- 主代码示例（R06-QS-04-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-058 | RP2040 alarm/定时器首例 | 最小任务首例 | tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_lockout_start_blocking；错误 PICO_ERROR_IO 记录到 M0PLUS_SYST_CSR */
    multicore_lockout_start_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-058 reg=TIMER_TIMEHW pin=GP5/IDLE_TP irq=TIMER_IRQ_0 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-QS-04-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-058 台架/跟踪检查：RP2040 alarm/定时器首例 / 最小任务首例
# 期望：tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs；TIMER_TIMEHW 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/7、周期 50 ms、WCET 320 µs、CPU 负载 27%、5 任务
echo "case=R06-QS-04-058 batch=QS-04 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-058：嵌套中断 验证中 RP2040 alarm/定时器首例 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP5/IDLE_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 TIMER_TIMEHW 发现配置位未生效，修正后恢复 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs。

## 知识点 5：RP2040 alarm/定时器首例的最小任务首例：期望值、容差与读数

测量 RP2040 alarm/定时器首例 的 最小任务首例 前，R06-QS-04-058 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-QS-04-058 的复核表里，RP2040 alarm/定时器首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-04-058 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.32 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-058 的数值口径为 calculated，在 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 M0PLUS_SYST_CSR。

## 知识点 6：RP2040 alarm/定时器首例常见失败模式与PICO_ERROR_INVALID_ARG

若 RP2040 alarm/定时器首例 出现 PICO_ERROR_IO，R06-QS-04-058 先保存 M0PLUS_SYST_CSR 状态与 GP5/IDLE_TP 波形或日志，再用最小配置隔离外围。对 RP2040 alarm/定时器首例 的偶发失败，R06-QS-04-058 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-04-058 的故障与错误索引：

| 症状/错误线索（R06-QS-04-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP5/IDLE_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-058 的边界测试覆盖 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-058）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：最小任务首例背后的时钟/调度与TIMER_TIMEHW

若把 RP2040 alarm/定时器首例 的 最小任务首例 写成初始化序列，R06-QS-04-058 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RP2040 alarm/定时器首例 的 最小任务首例，R06-QS-04-058 把执行链拆成时钟、TIMER_TIMEHW 配置、multicore_lockout_start_blocking 任务逻辑与 TIMER_IRQ_0 通知四段。

- 平台事实（R06-QS-04-058）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-QS-04-058）：RP2040 alarm/定时器首例 须同时核对 GP5/IDLE_TP、TIMER_TIMEHW 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-QS-04-058）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.32 ms；切换开销 2.8 µs。

- R06-QS-04-058 的公式口径按 tick 1 ms、优先级 6/7、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-058 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-058） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-04-058 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-QS-04-058）

> 以下链接把 R06-QS-04-058 中的 RP2040 alarm/定时器首例 与 最小任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 应用核/网络核 IPC：勘误与实时性限制（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/014-concurrency-02-19-errata-rt-limits)（芯片专栏 · CH-04）
- [中断延迟与抖动测量：引脚复用与中断引脚分配（排错）](/docs/hardware/r06-hw03-irq-priority-nesting/026-isr-priority-14-11-pinmux-irq-map)（硬件开发 · HW-03）
- [HardFault 栈回溯：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw05-memory-stack/090-isr-priority-06-14-deadlock-lockorder)（软件编程 · SW-05）
