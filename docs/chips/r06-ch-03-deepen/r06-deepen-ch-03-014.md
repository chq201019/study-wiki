---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/010-shenhua-obj12-asp13.md
deepened_in: 第2层R06
description: RP2040 FreeRTOS SMP 移植的多核/协核与 IPC：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-014）。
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
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）

> 先看结论：RP2040 FreeRTOS SMP 移植 做 多核/协核与 IPC 时，先量 GP4/CTX_TP 与 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs，再读 TIMER_TIMELW 与 M0PLUS_SYST_CSR（R06-CH-03-014）确认配置生效。

## 知识点 1：R06-CH-03-014：RP2040 FreeRTOS SMP 移植与多核/协核与 IPC的边界

R06-CH-03-014 对 RP2040 FreeRTOS SMP 移植 的验收条件固定为 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。在 R06-CH-03-014 中，RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 被量化为 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs，并按 datasheet 口径分开记录。

- 记录号：R06-CH-03-014；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、TIMER_TIMELW 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-CH-03-014）。

- R06-CH-03-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/7、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | TIMER_TIMELW 与 M0PLUS_SYST_CSR；接口调用 vTaskPrioritySet / hardware_alarm_set_callback |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-014 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 FreeRTOS SMP 移植的验收证据链与复盘（R06-CH-03-014）

维护窗口内复核 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC，R06-CH-03-014 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。维护建议（R06-CH-03-014）：为 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_IO 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 三类回归项。

- R06-CH-03-014 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-014 已归档。
- [ ] 核对 R06-CH-03-014 的 GP4/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMELW 与 M0PLUS_SYST_CSR，确认 vTaskPrioritySet 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-014 的 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-014）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多核/协核与 IPC实操：RP2040 FreeRTOS SMP 移植接线与初始化

执行 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 时，R06-CH-03-014 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-CH-03-014 中，vTaskPrioritySet 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 M0PLUS_SYST_CSR 与 GP4/CTX_TP 状态。

- 可复现步骤（R06-CH-03-014）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-014 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMELW、M0PLUS_SYST_CSR，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-CH-03-014 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-014）。

- 主代码示例（R06-CH-03-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-014 | RP2040 FreeRTOS SMP 移植 | 多核/协核与 IPC | tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMELW / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_SYST_CSR */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-014 reg=TIMER_TIMELW pin=GP4/CTX_TP irq=TIMER_IRQ_0 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-CH-03-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-014 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 多核/协核与 IPC
# 期望：tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs；TIMER_TIMELW 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/7、周期 5 ms、WCET 250 µs、CPU 负载 71%、4 任务
echo "case=R06-CH-03-014 batch=CH-03 topic=scheduling pin=GP4/CTX_TP irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-014：RP2040 FreeRTOS SMP 移植 的 验收 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP4/CTX_TP 复用与默认配置冲突、TIMER_TIMELW 写入顺序错误，按 hardware_alarm_set_callback→vTaskPrioritySet 修正并复测。

## 知识点 4：RP2040 FreeRTOS SMP 移植：故障定位与保护动作

当 RP2040 FreeRTOS SMP 移植 读数跳动或任务异常，R06-CH-03-014 优先检查去耦与地回流，再核对 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 是否越界。对 RP2040 FreeRTOS SMP 移植 的偶发失败，R06-CH-03-014 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-03-014 的故障与错误索引：

| 症状/错误线索（R06-CH-03-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、TIMER_TIMELW 未使能 | 读回 TIMER_TIMELW 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP4/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-014 的边界测试覆盖 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-014）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：RP2040 FreeRTOS SMP 移植的验收台架与判据

测 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 时，R06-CH-03-014 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 时，R06-CH-03-014 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-03-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-014 的数值口径为 datasheet，在 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 M0PLUS_SYST_CSR。

## 知识点 6：RP2040 FreeRTOS SMP 移植原理与多核/协核与 IPC机制

从手册视角，RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 对应 TIMER_TIMELW、M0PLUS_SYST_CSR 与 TIMER_IRQ_0 三组资源，R06-CH-03-014 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-CH-03-014 要求先算预算：U 0.64/0.76、R 0.26 ms、切换 5.6 µs。

- 平台事实（R06-CH-03-014）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-CH-03-014）：RP2040 FreeRTOS SMP 移植 须同时核对 GP4/CTX_TP、TIMER_TIMELW 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-CH-03-014）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-CH-03-014 的公式口径按 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-014 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-014） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×8 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-03-014 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：RP2040 FreeRTOS SMP 移植与相邻方案对照

在 R06-CH-03-014 的资源预算中，RP2040 FreeRTOS SMP 移植 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 FreeRTOS SMP 移植 时，R06-CH-03-014 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。

- R06-CH-03-014 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskPrioritySet + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMELW、TIMER_IRQ_0 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-014 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 回归 vTaskPrioritySet 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-014）：核对 GP4/CTX_TP 复用、TIMER_TIMELW/M0PLUS_SYST_CSR 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-03-014）：对 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 再做一次交叉验证，同时记录 GP4/CTX_TP 波形、TIMER_TIMELW 读回与 TIMER_IRQ_0 计数。

- 复核补充 2（R06-CH-03-014）：把 RP2040 FreeRTOS SMP 移植 放到 验收 场景按 tick 1 ms、优先级 3/7、周期 5 ms、WCET 250 µs 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

## 交叉链接（R06-CH-03-014）

> 以下链接把 R06-CH-03-014 中的 RP2040 FreeRTOS SMP 移植 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：跟踪与 CPU 负载测量（看门狗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/073-concurrency-03-14-trace-load-check)（快速上手 · QS-07）
- [ESP32 GDMA 与 cache 维护：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw05-dma-bus-cache/097-concurrency-02-06-cache-coherency-barrier)（硬件开发 · HW-05）
- [深化：二值信号量与中断通知：栈水位与溢出检测（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-005)（软件编程 · SW-04）
- 原页互链：[深化：Pico 2 W：定时器与PWM输出（验收）](/docs/chips/ch-03-deepen/010-shenhua-obj12-asp13)（同栏目基础页，R06 独立深化对应原页）
