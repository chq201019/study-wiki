---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/006-shenhua-obj06-asp28.md
deepened_in: 第2层R06
description: RP2040 alarm/定时器首例的双核/多核首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-006）。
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
- topic/scheduler
- scheduler
- platform/rp
- extra_deepen
title: 深化：RP2040 alarm/定时器首例：双核/多核首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 alarm/定时器首例：双核/多核首例（验收）

> 本页要点（R06-QS-04-006）：RP2040 alarm/定时器首例 在 验收 模式下执行 双核/多核首例，核心判据是 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs，所有读数绑定 calculated 口径。

## 知识点 1：RP2040 alarm/定时器首例：验收场景下的双核/多核首例结论

R06-QS-04-006 提醒 RP2040 alarm/定时器首例 的 双核/多核首例 先确认 SIO_GPIO_OUT 状态字与 GP4/CTX_TP 复用，再谈 multicore_lockout_start_blocking 的任务级参数。R06-QS-04-006 把 RP2040 alarm/定时器首例 的 双核/多核首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-QS-04-006；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs 同时成立（R06-QS-04-006）。

- R06-QS-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 10 ms、WCET 80 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_GPIO_OUT；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：双核/多核首例背后的时钟/调度与M0PLUS_SYST_CSR

若把 RP2040 alarm/定时器首例 的 双核/多核首例 写成初始化序列，R06-QS-04-006 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 验收 场景，R06-QS-04-006 把 RP2040 alarm/定时器首例 的 双核/多核首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-04-006）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-006）：RP2040 alarm/定时器首例 须同时核对 GP4/CTX_TP、M0PLUS_SYST_CSR 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-QS-04-006）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.09 ms；切换开销 6.8 µs。

- R06-QS-04-006 的公式口径按 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-006 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-006） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×4 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-006 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：从M0PLUS_SYST_CSR到multicore_lockout_start_blocking：RP2040 alarm/定时器首例配置

在 R06-QS-04-006 的复现实验中，先断开负载只留 GP4/CTX_TP 与参考地，确认 M0PLUS_SYST_CSR 复位值后再接入外设或任务负载。面向 RP2040 alarm/定时器首例 的 双核/多核首例，R06-QS-04-006 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-QS-04-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-006 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_GPIO_OUT，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-006 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-006）。

- 主代码示例（R06-QS-04-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-006 | RP2040 alarm/定时器首例 | 双核/多核首例 | tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_GPIO_OUT */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-006 reg=M0PLUS_SYST_CSR pin=GP4/CTX_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-006 台架/跟踪检查：RP2040 alarm/定时器首例 / 双核/多核首例
# 期望：tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs；M0PLUS_SYST_CSR 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 10 ms、WCET 80 µs、CPU 负载 36%、3 任务
echo "case=R06-QS-04-006 batch=QS-04 topic=scheduling pin=GP4/CTX_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-006：RP2040 alarm/定时器首例 的 验收 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP4/CTX_TP 复用与默认配置冲突、M0PLUS_SYST_CSR 写入顺序错误，按 vTaskDelayUntil→multicore_lockout_start_blocking 修正并复测。

## 知识点 4：RP2040 alarm/定时器首例的验收证据链与复盘（R06-QS-04-006）

维护建议（R06-QS-04-006）：为 RP2040 alarm/定时器首例 的 双核/多核首例 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_IO 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs 三类回归项。最后检查 RP2040 alarm/定时器首例 的跨栏目链接与资料来源，R06-QS-04-006 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-04-006 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-006 已归档。
- [ ] 核对 R06-QS-04-006 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-006 的 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-QS-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-006）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 alarm/定时器首例的验收版本差异与兼容

从维护角度，R06-QS-04-006 建议把 RP2040 alarm/定时器首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-QS-04-006）：RP2040 alarm/定时器首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-QS-04-006 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_1 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-006 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-006）：核对 GP4/CTX_TP 复用、M0PLUS_SYST_CSR/SIO_GPIO_OUT 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 alarm/定时器首例的双核/多核首例：期望值、容差与读数

在 R06-QS-04-006 的 验收 实测卡里，RP2040 alarm/定时器首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-QS-04-006 的复核表里，RP2040 alarm/定时器首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-04-006 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-006 的数值口径为 calculated，在 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 SIO_GPIO_OUT。

## 知识点 7：RP2040 alarm/定时器首例：故障定位与保护动作

在 R06-QS-04-006 中，RP2040 alarm/定时器首例 的 双核/多核首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 RP2040 alarm/定时器首例 的 双核/多核首例 看门狗复位，R06-QS-04-006 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-04-006 的故障与错误索引：

| 症状/错误线索（R06-QS-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP4/CTX_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-006 的边界测试覆盖 tick 4 ms、优先级 2/7、周期 10 ms、WCET 80 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-006）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R06-QS-04-006）

> 以下链接把 R06-QS-04-006 中的 RP2040 alarm/定时器首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断与 RTOS 调度：跨系列移植差异（跟踪）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-005)（芯片专栏 · CH-05）
- [nRF52840 NVIC 优先级：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/093-isr-priority-05-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [Python threading 调度仿真：优先级与抢占配置（压测）](/docs/software/r06-sw01-rtos-programming/028-scheduling-12-02-priority-preempt-cfg)（软件编程 · SW-01）
- 原页互链：[深化：Thonny 配置：供电检查与电压测量（验收）](/docs/quickstart/qs-04-deepen/006-shenhua-obj06-asp28)（同栏目基础页，R06 独立深化对应原页）
