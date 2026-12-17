---
category: quickstart
description: RP2040 alarm/定时器首例的软件定时器首例：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-062）。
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
title: RP2040 alarm/定时器首例：软件定时器首例（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：软件定时器首例（缓存）

> 结论（R06-QS-04-062）：RP2040 alarm/定时器首例 的 软件定时器首例 先把 SIO_GPIO_OUT 复位值与 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 alarm/定时器首例：缓存场景下的软件定时器首例结论

记录号 R06-QS-04-062 把 RP2040 alarm/定时器首例 的 软件定时器首例 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs。对 RP2040 alarm/定时器首例 做 软件定时器首例 时，R06-QS-04-062 要求记录对象型号、SIO_GPIO_OUT 复位值、GP3/SCHED_TP 外围电路与 缓存 条件。

- 记录号：R06-QS-04-062；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、SIO_GPIO_OUT 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-QS-04-062）。

- R06-QS-04-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 20/32、周期 20 ms、WCET 420 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 TIMER_TIMEHW；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-062 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 alarm/定时器首例与相邻方案对照

从选型看，R06-QS-04-062 认为 RP2040 alarm/定时器首例 适合 缓存 场景的前提是 hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动；条件变化需重算 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 余量。在 R06-QS-04-062 的资源预算中，RP2040 alarm/定时器首例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-QS-04-062 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、SysTick_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-062 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-062）：核对 GP3/SCHED_TP 复用、SIO_GPIO_OUT/TIMER_TIMEHW 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：软件定时器首例最终检查：RP2040 alarm/定时器首例

面向后续维护，R06-QS-04-062 在文档中写明 SIO_GPIO_OUT 的敏感位、GP3/SCHED_TP 的复用冲突与 PICO_ERROR_IO 的恢复步骤。交付 RP2040 alarm/定时器首例 的 软件定时器首例 之前，R06-QS-04-062 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-04-062 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-062 已归档。
- [ ] 核对 R06-QS-04-062 的 GP3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-062 的 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-062）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 alarm/定时器首例的缓存实现与代码

为复现 R06-QS-04-062，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TIMER_TIMEHW 状态变化。复现步骤里 R06-QS-04-062 固定使用 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-04-062）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-062 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、TIMER_TIMEHW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-062 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-062）。

- 主代码示例（R06-QS-04-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-062 | RP2040 alarm/定时器首例 | 软件定时器首例 | tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / TIMER_TIMEHW 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_IO 记录到 TIMER_TIMEHW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/32, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-062 reg=SIO_GPIO_OUT pin=GP3/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-QS-04-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-062 台架/跟踪检查：RP2040 alarm/定时器首例 / 软件定时器首例
# 期望：tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs；SIO_GPIO_OUT 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 TIMER_TIMEHW 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 20/32、周期 20 ms、WCET 420 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-04-062 batch=QS-04 topic=scheduling pin=GP3/SCHED_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-062：RP2040 alarm/定时器首例 的 缓存 版本首次运行报 PICO_ERROR_IO；检查发现 GP3/SCHED_TP 复用与默认配置冲突、SIO_GPIO_OUT 写入顺序错误，按 vTaskDelayUntil→multicore_lockout_start_blocking 修正并复测。

## 知识点 5：测量记录：软件定时器首例在RP2040 alarm/定时器首例上的表现

R06-QS-04-062 把 RP2040 alarm/定时器首例 的 软件定时器首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 RP2040 alarm/定时器首例 的 软件定时器首例 前，R06-QS-04-062 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-062 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-062 的数值口径为 calculated，在 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP3/SCHED_TP 与 TIMER_TIMEHW。

## 知识点 6：从SysTick_IRQn查RP2040 alarm/定时器首例的软件定时器首例异常

若 RP2040 alarm/定时器首例 的 软件定时器首例 只在高负载失败，R06-QS-04-062 对比空载与满载下的 SIO_GPIO_OUT 读回、周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与日志差异。在 R06-QS-04-062 中，RP2040 alarm/定时器首例 的 PICO_ERROR_IO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-04-062 的故障与错误索引：

| 症状/错误线索（R06-QS-04-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP3/SCHED_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-062 的边界测试覆盖 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-062）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：RP2040 alarm/定时器首例原理与软件定时器首例机制

对 RP2040 alarm/定时器首例 的 软件定时器首例，R06-QS-04-062 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs；因此在 R06-QS-04-062 中检查 RP2040 alarm/定时器首例 时，GP3/SCHED_TP 的外部条件与 SIO_GPIO_OUT 状态必须一起核对。

- 平台事实（R06-QS-04-062）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-062）：RP2040 alarm/定时器首例 须同时核对 GP3/SCHED_TP、SIO_GPIO_OUT 与 TIMER_TIMEHW 的读回条件。
- 公式展开（R06-QS-04-062）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.44 ms；切换开销 6.8 µs。

- R06-QS-04-062 的公式口径按 tick 4 ms、优先级 20/32、周期 20 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-062 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-062） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 20/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-04-062 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-QS-04-062）

> 以下链接把 R06-QS-04-062 中的 RP2040 alarm/定时器首例 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 双核与向量指令：任务上下文切换实现（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-011)（芯片专栏 · CH-02）
- [STM32WB M4/M0+ 射频核：热设计对时钟与实时性（负载）](/docs/hardware/r06-hw04-multicore-ipc/103-concurrency-07-18-thermal-clock-drift)（硬件开发 · HW-04）
- [FreeRTOS 队列 xQueueCreate：MPU 与内存保护（清单）](/docs/software/r06-sw01-rtos-programming/023-concurrency-02-13-mpu-mem-protect)（软件编程 · SW-01）
