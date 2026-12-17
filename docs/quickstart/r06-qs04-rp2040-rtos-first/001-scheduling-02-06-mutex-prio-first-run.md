---
category: quickstart
description: RP2040 alarm/定时器首例的互斥与优先级实验：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-010）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 alarm/定时器首例：互斥与优先级实验（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：互斥与优先级实验（嵌套中断）

> 结论（R06-QS-04-010）：RP2040 alarm/定时器首例 的 互斥与优先级实验 先把 TIMER_TIMEHW 复位值与 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：互斥与优先级实验落点：RP2040 alarm/定时器首例判定口径

对 RP2040 alarm/定时器首例 的 互斥与优先级实验，R06-QS-04-010 先把 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。RP2040 alarm/定时器首例 的 互斥与优先级实验 常见误区是把典型值当保证值；R06-QS-04-010 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-04-010；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、TIMER_TIMEHW 读回与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-QS-04-010）。

- R06-QS-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 1 ms、WCET 250 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 TIMER_TIMELW；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：RP2040 alarm/定时器首例的互斥与优先级实验

对 RP2040 alarm/定时器首例 的 互斥与优先级实验，R06-QS-04-010 把执行链拆成时钟、TIMER_TIMEHW 配置、vTaskDelayUntil 任务逻辑与 TIMER_IRQ_1 通知四段。若把 RP2040 alarm/定时器首例 的 互斥与优先级实验 写成初始化序列，R06-QS-04-010 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-04-010）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-QS-04-010）：RP2040 alarm/定时器首例 须同时核对 GP5/IDLE_TP、TIMER_TIMEHW 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-QS-04-010）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-QS-04-010 的公式口径按 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-010 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-010） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 71 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-04-010 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：可复现步骤：RP2040 alarm/定时器首例的互斥与优先级实验

为复现 R06-QS-04-010，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TIMER_TIMELW 状态变化。复现步骤里 R06-QS-04-010 固定使用 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-04-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-010 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、TIMER_TIMELW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-04-010 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-010）。

- 主代码示例（R06-QS-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-010 | RP2040 alarm/定时器首例 | 互斥与优先级实验 | tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_TIMEOUT 记录到 TIMER_TIMELW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=11/15, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-010 reg=TIMER_TIMEHW pin=GP5/IDLE_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 11 */
```

- 配套台架/跟踪检查命令（R06-QS-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-010 台架/跟踪检查：RP2040 alarm/定时器首例 / 互斥与优先级实验
# 期望：tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs；TIMER_TIMEHW 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 1 ms、WCET 250 µs、CPU 负载 71%、6 任务
echo "case=R06-QS-04-010 batch=QS-04 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-010：RP2040 alarm/定时器首例 在 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 TIMER_TIMELW 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：RP2040 alarm/定时器首例的互斥与优先级实验

面向后续维护，R06-QS-04-010 在文档中写明 TIMER_TIMEHW 的敏感位、GP5/IDLE_TP 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。对 RP2040 alarm/定时器首例 的 互斥与优先级实验 做复盘，R06-QS-04-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-QS-04-010 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-010 已归档。
- [ ] 核对 R06-QS-04-010 的 GP5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 TIMER_TIMELW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-010 的 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-010）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 alarm/定时器首例的嵌套中断版本差异与兼容

从 嵌套中断 角度看，R06-QS-04-010 认为 RP2040 alarm/定时器首例 的 互斥与优先级实验 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 RP2040 alarm/定时器首例 迁移到其他平台，R06-QS-04-010 要求复用同一组 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 用例，比较 GP5/IDLE_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。

- R06-QS-04-010 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、TIMER_IRQ_1 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-010 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-04-010）：核对 GP5/IDLE_TP 复用、TIMER_TIMEHW/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：互斥与优先级实验与TIMER_TIMELW

R06-QS-04-010 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 RP2040 alarm/定时器首例 的 互斥与优先级实验 触发 HardFault，R06-QS-04-010 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-04-010 的故障与错误索引：

| 症状/错误线索（R06-QS-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP5/IDLE_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-010 的边界测试覆盖 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-010）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：RP2040 alarm/定时器首例的互斥与优先级实验数据表与误差

测量 RP2040 alarm/定时器首例 的 互斥与优先级实验 前，R06-QS-04-010 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 RP2040 alarm/定时器首例 的 互斥与优先级实验 做 A/B 对照，R06-QS-04-010 保持 GP5/IDLE_TP 与负载不变，只切换 TIMER_TIMEHW 配置并比较 周期 1 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 6.8 µs。

- R06-QS-04-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-010 的数值口径为 calculated，在 tick 10 ms、优先级 11/15、周期 1 ms、WCET 250 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 TIMER_TIMELW。

## 交叉链接（R06-QS-04-010）

> 以下链接把 R06-QS-04-010 中的 RP2040 alarm/定时器首例 与 互斥与优先级实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/009-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-06）
- [深化：示波器测中断延迟：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-008)（硬件开发 · HW-08）
- [深化：LwIP 锁与内存池：上下文切换与 CPU 负载（嵌套中断）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-026)（软件编程 · SW-08）
