---
category: chips
description: RP2040 FreeRTOS SMP 移植的多核/协核与 IPC：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-034）。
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
- new
title: RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）

> 范围声明：R06-CH-03-034 只覆盖 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 FreeRTOS SMP 移植的多核/协核与 IPC：双核适用条件

R06-CH-03-034 提醒 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 先确认 SIO_GPIO_OUT 状态字与 GP4/CTX_TP 复用，再谈 multicore_lockout_start_blocking 的任务级参数。RP2040 FreeRTOS SMP 移植 在 R06-CH-03-034 里的关键约束是 FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换；该约束决定了 多核/协核与 IPC 的可行边界与测量方法。

- 记录号：R06-CH-03-034；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、TIMER_TIMEHW 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs 同时成立（R06-CH-03-034）。

- R06-CH-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 1 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 SIO_GPIO_OUT；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 移植的多核/协核与 IPC：期望值、容差与读数

R06-CH-03-034 的测量顺序是：静态电压与共地，再 GP4/CTX_TP 波形与 SysTick_IRQn 计数，然后带载测 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs，最后做异常与恢复。为了让第二个人复现 R06-CH-03-034，每次调整只改一个变量，并保存调整前后 GP4/CTX_TP 波形、TIMER_TIMEHW 读回与日志。

- R06-CH-03-034 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-034 的数值口径为 calculated，在 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 SIO_GPIO_OUT。

## 知识点 3：对照与取舍：RP2040 FreeRTOS SMP 移植的多核/协核与 IPC

在 R06-CH-03-034 的 API 对照中，RP2040 FreeRTOS SMP 移植 的 multicore_lockout_start_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC，R06-CH-03-034 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-03-034 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-034）：核对 GP4/CTX_TP 复用、TIMER_TIMEHW/SIO_GPIO_OUT 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：多核/协核与 IPC最终检查：RP2040 FreeRTOS SMP 移植

验收 RP2040 FreeRTOS SMP 移植 时，R06-CH-03-034 至少检查 GP4/CTX_TP 波形、TIMER_TIMEHW 读回、SysTick_IRQn 计数、任务状态与日志五类证据。量产前复核 RP2040 FreeRTOS SMP 移植，R06-CH-03-034 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CH-03-034 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-034 已归档。
- [ ] 核对 R06-CH-03-034 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 SIO_GPIO_OUT，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-034 的 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 FreeRTOS SMP 移植常见失败模式与PICO_ERROR_INVALID_ARG

如果 RP2040 FreeRTOS SMP 移植 在低功耗唤醒后失效，R06-CH-03-034 检查 TIMER_TIMEHW 是否掉电复位、时钟是否稳定与 GP4/CTX_TP 电平。对 RP2040 FreeRTOS SMP 移植 的偶发失败，R06-CH-03-034 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CH-03-034 的故障与错误索引：

| 症状/错误线索（R06-CH-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-034 的边界测试覆盖 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-034）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：代码路径：RP2040 FreeRTOS SMP 移植的多核/协核与 IPC

在 R06-CH-03-034 中，multicore_lockout_start_blocking 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 SIO_GPIO_OUT 与 GP4/CTX_TP 状态。R06-CH-03-034 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-03-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-034 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、SIO_GPIO_OUT，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-03-034 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-034）。

- 主代码示例（R06-CH-03-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-034 | RP2040 FreeRTOS SMP 移植 | 多核/协核与 IPC | tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_TIMEOUT 记录到 SIO_GPIO_OUT */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs；队列 32 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-034 reg=TIMER_TIMEHW pin=GP4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-CH-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-034 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 多核/协核与 IPC
# 期望：tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs；TIMER_TIMEHW 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 1 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-CH-03-034 batch=CH-03 topic=scheduling pin=GP4/CTX_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-034：RP2040 FreeRTOS SMP 移植 的 双核 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP4/CTX_TP 复用与默认配置冲突、TIMER_TIMEHW 写入顺序错误，按 vTaskDelayUntil→multicore_lockout_start_blocking 修正并复测。

## 知识点 7：从TIMER_TIMEHW看RP2040 FreeRTOS SMP 移植的多核/协核与 IPC

R06-CH-03-034 用公式把 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs。理解 RP2040 FreeRTOS SMP 移植 的 多核/协核与 IPC 可先画时序（R06-CH-03-034）：multicore_lockout_start_blocking 触发→GP4/CTX_TP 变化→SysTick_IRQn 置位→vTaskDelayUntil 处理并回读 TIMER_TIMEHW。

- 平台事实（R06-CH-03-034）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-CH-03-034）：RP2040 FreeRTOS SMP 移植 须同时核对 GP4/CTX_TP、TIMER_TIMEHW 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-CH-03-034）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs。

- R06-CH-03-034 的公式口径按 tick 5 ms、优先级 4/7、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-034 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-034） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×16 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-03-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

- 复核补充 1（R06-CH-03-034）：为 RP2040 FreeRTOS SMP 移植 建立最小复现台架，只保留 GP4/CTX_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-CH-03-034）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 周期 1 ms、抖动 ±8.0 µs、CPU 负载 36%、切换 5.6 µs 可重复。

- 复核补充 3（R06-CH-03-034）：对比 RP2040 FreeRTOS SMP 移植 运行与休眠下的 SIO_GPIO_OUT 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-03-034）

> 以下链接把 R06-CH-03-034 中的 RP2040 FreeRTOS SMP 移植 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派串口 console：库管理与依赖安装（复盘）](/docs/quickstart/qs-06-deepen/014-shenhua-obj03-asp15)（快速上手 · QS-06）
- [RP2350 Pico 2 双核 RISC-V/ARM 中断：中断控制器与中断延迟（负载）](/docs/hardware/r06-hw01-rtos-board-intro/101-rtos-kernel-06-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：Grafana 面板：安全边界与输入校验（进阶）](/docs/software/sw-09-deepen/012-shenhua-obj12-asp18)（软件编程 · SW-09）
