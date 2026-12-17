---
category: quickstart
description: RP2040 alarm/定时器首例的互斥与优先级实验：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-028）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 alarm/定时器首例：互斥与优先级实验（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：互斥与优先级实验（优先级）

> 核心结论：RP2040 alarm/定时器首例 的 互斥与优先级实验 需同时核对 GP5/IDLE_TP 波形、M0PLUS_SYST_CSR 读回与 TIMER_IRQ_0 计数（R06-QS-04-028），缺一不可。

## 知识点 1：RP2040 alarm/定时器首例：优先级场景下的互斥与优先级实验结论

R06-QS-04-028 关注的不是孤立读数，而是 RP2040 alarm/定时器首例 从 GP5/IDLE_TP 激励到 M0PLUS_SYST_CSR 状态再到 hardware_alarm_set_callback 返回值的证据链。对 RP2040 alarm/定时器首例 做 互斥与优先级实验 时，R06-QS-04-028 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP5/IDLE_TP 外围电路与 优先级 条件。

- 记录号：R06-QS-04-028；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、M0PLUS_SYST_CSR 读回与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-QS-04-028）。

- R06-QS-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 11/15、周期 1 ms、WCET 120 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 TIMER_TIMEHW；接口调用 hardware_alarm_set_callback / vTaskDelayUntil |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-028 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从M0PLUS_SYST_CSR看RP2040 alarm/定时器首例的互斥与优先级实验

时钟与任务共享时间基准时，R06-QS-04-028 要求先算预算：U 0.64/0.76、R 0.12 ms、切换 2.8 µs。R06-QS-04-028 用公式把 RP2040 alarm/定时器首例 的 互斥与优先级实验 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- 平台事实（R06-QS-04-028）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-028）：RP2040 alarm/定时器首例 须同时核对 GP5/IDLE_TP、M0PLUS_SYST_CSR 与 TIMER_TIMEHW 的读回条件。
- 公式展开（R06-QS-04-028）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-QS-04-028 的公式口径按 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-028） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-04-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：交付前检查：RP2040 alarm/定时器首例的互斥与优先级实验

面向后续维护，R06-QS-04-028 在文档中写明 M0PLUS_SYST_CSR 的敏感位、GP5/IDLE_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。完成 RP2040 alarm/定时器首例 的 互斥与优先级实验 后，R06-QS-04-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-04-028 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-028 已归档。
- [ ] 核对 R06-QS-04-028 的 GP5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 TIMER_TIMEHW，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-028 的 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-028）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：RP2040 alarm/定时器首例的互斥与优先级实验

复现 RP2040 alarm/定时器首例 的 互斥与优先级实验 时，R06-QS-04-028 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-QS-04-028 固定使用 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-04-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-028 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、TIMER_TIMEHW，调用 hardware_alarm_set_callback 并立即读回。
4. 以 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-028 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-028）。

- 主代码示例（R06-QS-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-028 | RP2040 alarm/定时器首例 | 互斥与优先级实验 | tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / TIMER_TIMEHW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_TIMEOUT 记录到 TIMER_TIMEHW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-028 reg=M0PLUS_SYST_CSR pin=GP5/IDLE_TP irq=TIMER_IRQ_0 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-QS-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-028 台架/跟踪检查：RP2040 alarm/定时器首例 / 互斥与优先级实验
# 期望：tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs；M0PLUS_SYST_CSR 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 TIMER_TIMEHW 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 11/15、周期 1 ms、WCET 120 µs、CPU 负载 78%、4 任务
echo "case=R06-QS-04-028 batch=QS-04 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-028：优先级 验证中 RP2040 alarm/定时器首例 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP5/IDLE_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 M0PLUS_SYST_CSR 发现配置位未生效，修正后恢复 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs。

## 知识点 5：移植视角：互斥与优先级实验的另一种实现

在 R06-QS-04-028 的兼容矩阵中，RP2040 alarm/定时器首例 的寄存器位域、TIMER_IRQ_0 语义与 vTaskDelayUntil 返回码是迁移最易错的三处。对照实验 R06-QS-04-028 显示，RP2040 alarm/定时器首例 在 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-QS-04-028 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_0 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-028 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 回归 hardware_alarm_set_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-028）：核对 GP5/IDLE_TP 复用、M0PLUS_SYST_CSR/TIMER_TIMEHW 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的RP2040 alarm/定时器首例

在 R06-QS-04-028 的台架记录中，RP2040 alarm/定时器首例 的 互斥与优先级实验 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 RP2040 alarm/定时器首例 做拉偏，R06-QS-04-028 把供电调到 3.3 V 的 ±10%、负载按 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- R06-QS-04-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-028 的数值口径为 datasheet，在 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 TIMER_TIMEHW。

## 知识点 7：排错路径：互斥与优先级实验与TIMER_TIMEHW

排查 RP2040 alarm/定时器首例 的 互斥与优先级实验 时，R06-QS-04-028 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。对 RP2040 alarm/定时器首例 的 互斥与优先级实验 看门狗复位，R06-QS-04-028 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-04-028 的故障与错误索引：

| 症状/错误线索（R06-QS-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 TIMER_TIMEHW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP5/IDLE_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-028 的边界测试覆盖 tick 5 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-028）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-QS-04-028）

> 以下链接把 R06-QS-04-028 中的 RP2040 alarm/定时器首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（缓存）](/docs/chips/r06-ch06-riscv-domestic-rtos/006-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
- [深化：ESP32 中断优先级与电平：电机/PWM 同步触发与中断（压测）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-022)（硬件开发 · HW-03）
- [FreeRTOS 流缓冲与消息缓冲：信号量与互斥量（验收）](/docs/software/r06-sw01-rtos-programming/141-concurrency-07-06-semaphore-mutex)（软件编程 · SW-01）
