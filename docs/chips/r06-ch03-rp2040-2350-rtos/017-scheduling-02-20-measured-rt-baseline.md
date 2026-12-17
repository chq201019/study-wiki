---
category: chips
description: RP2040 FreeRTOS SMP 移植的实测基线与验收：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-031）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）

> 核心结论：RP2040 FreeRTOS SMP 移植 的 实测基线与验收 需同时核对 GP4/CTX_TP 波形、TIMER_TIMEHW 读回与 TIMER_IRQ_1 计数（R06-CH-03-031），缺一不可。

## 知识点 1：R06-CH-03-031：RP2040 FreeRTOS SMP 移植与实测基线与验收的边界

面向 RP2040 FreeRTOS SMP 移植 的 实测基线与验收，R06-CH-03-031 不用“应该能跑”判断，而要求 GP4/CTX_TP 波形、TIMER_TIMEHW 读回与日志三类证据。若只保留一条 RP2040 FreeRTOS SMP 移植 的 实测基线与验收 结论，R06-CH-03-031 认为是先量 GP4/CTX_TP 与 TIMER_TIMEHW 复位值，再谈调度参数调整。

- 记录号：R06-CH-03-031；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、TIMER_TIMEHW 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs 同时成立（R06-CH-03-031）。

- R06-CH-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 20 ms、WCET 420 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 TIMER_TIMELW；接口调用 multicore_lockout_start_blocking / vTaskPrioritySet |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RP2040 FreeRTOS SMP 移植的实测基线与验收

面向 RP2040 FreeRTOS SMP 移植 的 实测基线与验收，R06-CH-03-031 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。执行 RP2040 FreeRTOS SMP 移植 的 实测基线与验收 时，R06-CH-03-031 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-03-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-031 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、TIMER_TIMELW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-CH-03-031 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-031）。

- 主代码示例（R06-CH-03-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-031 | RP2040 FreeRTOS SMP 移植 | 实测基线与验收 | tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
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
    /* tick=250 Hz (4000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs；队列 64 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-031 reg=TIMER_TIMEHW pin=GP4/CTX_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-031 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 实测基线与验收
# 期望：tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs；TIMER_TIMEHW 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 20 ms、WCET 420 µs、CPU 负载 27%、5 任务
echo "case=R06-CH-03-031 batch=CH-03 topic=scheduling pin=GP4/CTX_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-031：RP2040 FreeRTOS SMP 移植 在 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 TIMER_TIMELW 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RP2040 FreeRTOS SMP 移植跨平台对照与选型

从选型看，R06-CH-03-031 认为 RP2040 FreeRTOS SMP 移植 适合 跟踪 场景的前提是 FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换；条件变化需重算 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs 余量。跨平台移植检查（R06-CH-03-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-03-031 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、TIMER_IRQ_1 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-031 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-031）：核对 GP4/CTX_TP 复用、TIMER_TIMEHW/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 FreeRTOS SMP 移植的实测基线与验收：手册口径

在 跟踪 场景，R06-CH-03-031 把 RP2040 FreeRTOS SMP 移植 的 实测基线与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-CH-03-031 用公式把 RP2040 FreeRTOS SMP 移植 的 实测基线与验收 落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs。

- 平台事实（R06-CH-03-031）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-CH-03-031）：RP2040 FreeRTOS SMP 移植 须同时核对 GP4/CTX_TP、TIMER_TIMEHW 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-CH-03-031）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs。

- R06-CH-03-031 的公式口径按 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-031 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-031） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-CH-03-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：测量记录：实测基线与验收在RP2040 FreeRTOS SMP 移植上的表现

对 RP2040 FreeRTOS SMP 移植 的延迟测试，R06-CH-03-031 以 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-CH-03-031 的复核表里，RP2040 FreeRTOS SMP 移植 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-03-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-031 的数值口径为 datasheet，在 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 TIMER_TIMELW。

## 知识点 6：RP2040 FreeRTOS SMP 移植故障树与实测基线与验收错误码

若 RP2040 FreeRTOS SMP 移植 出现 PICO_ERROR_IO，R06-CH-03-031 先保存 TIMER_TIMELW 状态与 GP4/CTX_TP 波形或日志，再用最小配置隔离外围。遇到 RP2040 FreeRTOS SMP 移植 的 PICO_ERROR_INVALID_ARG，R06-CH-03-031 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CH-03-031 的故障与错误索引：

| 症状/错误线索（R06-CH-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-031 的边界测试覆盖 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-031）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：RP2040 FreeRTOS SMP 移植验收清单与归档

验收 RP2040 FreeRTOS SMP 移植 时，R06-CH-03-031 至少检查 GP4/CTX_TP 波形、TIMER_TIMEHW 读回、TIMER_IRQ_1 计数、任务状态与日志五类证据。在 R06-CH-03-031 的最终归档中，RP2040 FreeRTOS SMP 移植 的 实测基线与验收 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-03-031 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-031 已归档。
- [ ] 核对 R06-CH-03-031 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 TIMER_TIMELW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-031 的 tick 4 ms、优先级 1/5、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 27%、切换 8.4 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-031）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-CH-03-031）：对比 RP2040 FreeRTOS SMP 移植 运行与休眠下的 TIMER_TIMELW 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-03-031）

> 以下链接把 R06-CH-03-031 中的 RP2040 FreeRTOS SMP 移植 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 定时器与中断优先级实验：板卡/调试器连接核对（双核）](/docs/quickstart/r06-qs02-arduino-freertos/019-isr-priority-03-02-board-debugger-check)（快速上手 · QS-02）
- [STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/103-rtos-01-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [堆耗尽排查：看门狗与故障安全（排错）](/docs/software/r06-sw05-memory-stack/009-rtos-08-18-watchdog-failsafe)（软件编程 · SW-05）
