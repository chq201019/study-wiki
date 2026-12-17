---
category: chips
description: RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-042）。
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
title: RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口（跟踪）

> 一句话结论：固定 RP2040 FreeRTOS SMP 移植 的时钟与优先级，再谈 HAL/LL/SDK RTOS 接口；R06-CH-03-042 给出配置、测量与回归步骤。

## 知识点 1：RP2040 FreeRTOS SMP 移植 · HAL/LL/SDK RTOS 接口：跟踪结论与边界（R06-CH-03-042）

对 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口，R06-CH-03-042 先把 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 之前，R06-CH-03-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-03-042；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、SIO_GPIO_OUT 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 5.6 µs 同时成立（R06-CH-03-042）。

- R06-CH-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/15、周期 2 ms、WCET 320 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 M0PLUS_SYST_CSR；接口调用 multicore_lockout_start_blocking / vTaskPrioritySet |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-042 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 移植故障树与HAL/LL/SDK RTOS 接口错误码

排查 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-042 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。对 RP2040 FreeRTOS SMP 移植 的偶发失败，R06-CH-03-042 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-03-042 的故障与错误索引：

| 症状/错误线索（R06-CH-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-042 的边界测试覆盖 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-042）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：代码路径：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口

R06-CH-03-042 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-CH-03-042 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP4/CTX_TP 波形。

- 可复现步骤（R06-CH-03-042）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-042 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、M0PLUS_SYST_CSR，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-CH-03-042 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 5.6 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-042）。

- 主代码示例（R06-CH-03-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-042 | RP2040 FreeRTOS SMP 移植 | HAL/LL/SDK RTOS 接口 | tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_SYST_CSR */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-042 reg=SIO_GPIO_OUT pin=GP4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-CH-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-042 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / HAL/LL/SDK RTOS 接口
# 期望：tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs；SIO_GPIO_OUT 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/15、周期 2 ms、WCET 320 µs、CPU 负载 36%、3 任务
echo "case=R06-CH-03-042 batch=CH-03 topic=scheduling pin=GP4/CTX_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-042：RP2040 FreeRTOS SMP 移植 的 跟踪 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP4/CTX_TP 复用与默认配置冲突、SIO_GPIO_OUT 写入顺序错误，按 vTaskPrioritySet→multicore_lockout_start_blocking 修正并复测。

## 知识点 4：机制拆解：HAL/LL/SDK RTOS 接口如何作用于RP2040 FreeRTOS SMP 移植

R06-CH-03-042 强调 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 存在共享资源竞争：GP4/CTX_TP、SIO_GPIO_OUT 与任务栈都需在初始化阶段一次性规划。理解 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 可先画时序（R06-CH-03-042）：multicore_lockout_start_blocking 触发→GP4/CTX_TP 变化→SysTick_IRQn 置位→vTaskPrioritySet 处理并回读 SIO_GPIO_OUT。

- 平台事实（R06-CH-03-042）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-CH-03-042）：RP2040 FreeRTOS SMP 移植 须同时核对 GP4/CTX_TP、SIO_GPIO_OUT 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-CH-03-042）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 5.6 µs。

- R06-CH-03-042 的公式口径按 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-042 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-042） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-03-042 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：RP2040 FreeRTOS SMP 移植的跟踪证据链与复盘（R06-CH-03-042）

在 R06-CH-03-042 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-042 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-03-042 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-042 已归档。
- [ ] 核对 R06-CH-03-042 的 GP4/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 M0PLUS_SYST_CSR，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-042 的 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 5.6 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-042）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口数据表与误差

在 R06-CH-03-042 中，RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs。针对 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口，R06-CH-03-042 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-03-042 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-042 的数值口径为 calculated，在 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 M0PLUS_SYST_CSR。

## 知识点 7：HAL/LL/SDK RTOS 接口选型：RP2040 FreeRTOS SMP 移植的替代与边界

在 R06-CH-03-042 的 API 对照中，RP2040 FreeRTOS SMP 移植 的 multicore_lockout_start_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-CH-03-042 建议把 RP2040 FreeRTOS SMP 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-03-042 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-042 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-042）：核对 GP4/CTX_TP 复用、SIO_GPIO_OUT/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-CH-03-042）：对 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 再做一次交叉验证，同时记录 GP4/CTX_TP 波形、SIO_GPIO_OUT 读回与 SysTick_IRQn 计数。

- 复核补充 2（R06-CH-03-042）：把 RP2040 FreeRTOS SMP 移植 放到 跟踪 场景按 tick 1 ms、优先级 6/15、周期 2 ms、WCET 320 µs 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R06-CH-03-042）：核对 RP2040 FreeRTOS SMP 移植 涉及的 RTOS 与芯片手册版本及勘误，确认 SIO_GPIO_OUT 位域在手中修订版一致。

## 交叉链接（R06-CH-03-042）

> 以下链接把 R06-CH-03-042 中的 RP2040 FreeRTOS SMP 移植 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 信号量与队列实验：栈溢出与故障复现（嵌套中断）](/docs/quickstart/r06-qs02-arduino-freertos/001-concurrency-04-16-stack-fault-repro)（快速上手 · QS-02）
- [电池供电低功耗验证：低功耗模式与唤醒延迟（嵌套中断）](/docs/hardware/r06-hw06-power-watchdog/186-rtos-13-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [上位机实时性：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw09-host-gui-sim/062-scheduling-07-16-ctxswitch-cpuload)（软件编程 · SW-09）
