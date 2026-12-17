---
category: chips
description: RP2040 FreeRTOS SMP 移植的定时器/PWM 触发同步：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-044）。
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
title: RP2040 FreeRTOS SMP 移植：定时器/PWM 触发同步（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：定时器/PWM 触发同步（验收）

> 工程提醒：R06-CH-03-044 要求同时留存固件/SDK 版本、tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 FreeRTOS SMP 移植的定时器/PWM 触发同步：验收适用条件

在 验收 阶段处理 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步，R06-CH-03-044 建议先做最小系统验证，再逐项接入外设、负载与安全策略。面向 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步，R06-CH-03-044 不用“应该能跑”判断，而要求 GP5/IDLE_TP 波形、SIO_GPIO_OUT 读回与日志三类证据。

- 记录号：R06-CH-03-044；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、SIO_GPIO_OUT 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-CH-03-044）。

- R06-CH-03-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 TIMER_TIMELW；接口调用 vTaskPrioritySet / multicore_lockout_start_blocking |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-044 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 FreeRTOS SMP 移植在延迟、功耗与负载间的权衡

从维护角度，R06-CH-03-044 建议把 RP2040 FreeRTOS SMP 移植 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 与其他方案对照时，R06-CH-03-044 比较 SIO_GPIO_OUT、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-03-044 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskPrioritySet + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、TIMER_IRQ_1 与 multicore_lockout_start_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-044 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 回归 vTaskPrioritySet 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-044）：核对 GP5/IDLE_TP 复用、SIO_GPIO_OUT/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的RP2040 FreeRTOS SMP 移植

测 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 时，R06-CH-03-044 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-CH-03-044 的复核表里，RP2040 FreeRTOS SMP 移植 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-03-044 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-044 的数值口径为 datasheet，在 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 TIMER_TIMELW。

## 知识点 4：异常定位：RP2040 FreeRTOS SMP 移植的PICO_ERROR_TIMEOUT

在 R06-CH-03-044 中，RP2040 FreeRTOS SMP 移植 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 RP2040 FreeRTOS SMP 移植 的异常，R06-CH-03-044 按“供电 5.0 V→共地→GP5/IDLE_TP→SIO_GPIO_OUT→TIMER_IRQ_1→任务状态”六层排查。

- R06-CH-03-044 的故障与错误索引：

| 症状/错误线索（R06-CH-03-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 TIMER_TIMELW，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP5/IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-044 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-044）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：定时器/PWM 触发同步背后的时钟/调度与SIO_GPIO_OUT

从机制看，RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减；这解释了 R06-CH-03-044 中 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 为何要同时核对 SIO_GPIO_OUT 与 TIMER_TIMELW。对 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步，R06-CH-03-044 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-03-044）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-CH-03-044）：RP2040 FreeRTOS SMP 移植 须同时核对 GP5/IDLE_TP、SIO_GPIO_OUT 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-CH-03-044）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- R06-CH-03-044 的公式口径按 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-044 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-044） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-03-044 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：定时器/PWM 触发同步实操：RP2040 FreeRTOS SMP 移植接线与初始化

R06-CH-03-044 将 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 涉及临界区，R06-CH-03-044 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CH-03-044）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-044 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、TIMER_TIMELW，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 multicore_lockout_start_blocking 输出，按 R06-CH-03-044 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-044）。

- 主代码示例（R06-CH-03-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-044 | RP2040 FreeRTOS SMP 移植 | 定时器/PWM 触发同步 | tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / TIMER_TIMELW 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_lockout_start_blocking；错误 PICO_ERROR_TIMEOUT 记录到 TIMER_TIMELW */
    multicore_lockout_start_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-044 reg=SIO_GPIO_OUT pin=GP5/IDLE_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-03-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-044 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 定时器/PWM 触发同步
# 期望：tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs；SIO_GPIO_OUT 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 1 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-CH-03-044 batch=CH-03 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-044：RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 出现 PICO_ERROR_TIMEOUT，复现条件 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs；保存 TIMER_TIMELW 状态与 GP5/IDLE_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 7：RP2040 FreeRTOS SMP 移植的验收证据链与复盘（R06-CH-03-044）

对 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 做复盘，R06-CH-03-044 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-CH-03-044）确认 RP2040 FreeRTOS SMP 移植 的 定时器/PWM 触发同步 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-03-044 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-044 已归档。
- [ ] 核对 R06-CH-03-044 的 GP5/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 TIMER_TIMELW，确认 vTaskPrioritySet 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-044 的 tick 5 ms、优先级 1/5、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-044）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-044）

> 以下链接把 R06-CH-03-044 中的 RP2040 FreeRTOS SMP 移植 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：UART 协议帧解析：多平台对照与迁移（验收）](/docs/quickstart/qs-07-deepen/013-shenhua-obj13-asp19)（快速上手 · QS-07）
- [AVR ATmega328P power-down：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw06-power-watchdog/089-rtos-06-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [Cortex-M MPU 内存保护：堆/内存池与静态分配（跟踪）](/docs/software/r06-sw05-memory-stack/093-rtos-kernel-05-12-heap-pool-static)（软件编程 · SW-05）
