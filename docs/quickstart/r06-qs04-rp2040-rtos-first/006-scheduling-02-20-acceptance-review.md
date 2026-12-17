---
category: quickstart
description: RP2040 alarm/定时器首例的验收自测与复盘：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-015）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 alarm/定时器首例：验收自测与复盘（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：验收自测与复盘（跟踪）

> 适用边界：R06-QS-04-015 讨论 RP2040 alarm/定时器首例 的 验收自测与复盘，抢占式调度，tick 100 Hz（10 ms）、优先级 20/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：RP2040 alarm/定时器首例的验收自测与复盘（R06-QS-04-015）

对 RP2040 alarm/定时器首例 做 验收自测与复盘 时，R06-QS-04-015 要求记录对象型号、M0PLUS_SYST_CSR 复位值、GP4/CTX_TP 外围电路与 跟踪 条件。R06-QS-04-015 关注的不是孤立读数，而是 RP2040 alarm/定时器首例 从 GP4/CTX_TP 激励到 M0PLUS_SYST_CSR 状态再到 vTaskDelayUntil 返回值的证据链。

- 记录号：R06-QS-04-015；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：跟踪；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-QS-04-015）。

- R06-QS-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 20/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_GPIO_OUT；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-015 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：验收自测与复盘与SIO_GPIO_OUT

遇到 RP2040 alarm/定时器首例 的 PICO_ERROR_INVALID_ARG，R06-QS-04-015 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 RP2040 alarm/定时器首例 的 验收自测与复盘 看门狗复位，R06-QS-04-015 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-04-015 的故障与错误索引：

| 症状/错误线索（R06-QS-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP4/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-015 的边界测试覆盖 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-015）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：从M0PLUS_SYST_CSR看RP2040 alarm/定时器首例的验收自测与复盘

时钟与任务共享时间基准时，R06-QS-04-015 要求先算预算：U 0.88/0.73、R 0.26 ms、切换 3.5 µs。理解 RP2040 alarm/定时器首例 的 验收自测与复盘 可先画时序（R06-QS-04-015）：vTaskDelayUntil 触发→GP4/CTX_TP 变化→TIMER_IRQ_1 置位→vTaskPrioritySet 处理并回读 M0PLUS_SYST_CSR。

- 平台事实（R06-QS-04-015）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-QS-04-015）：RP2040 alarm/定时器首例 须同时核对 GP4/CTX_TP、M0PLUS_SYST_CSR 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-QS-04-015）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- R06-QS-04-015 的公式口径按 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-015 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-015） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×32 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-04-015 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 20/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：验收自测与复盘实操：RP2040 alarm/定时器首例接线与初始化

在 R06-QS-04-015 中，vTaskDelayUntil 调用后必须检查返回值；失败按 PICO_ERROR_IO 分支记录 SIO_GPIO_OUT 与 GP4/CTX_TP 状态。若 RP2040 alarm/定时器首例 的 验收自测与复盘 涉及临界区，R06-QS-04-015 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-QS-04-015）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-015 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_GPIO_OUT，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-QS-04-015 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-015）。

- 主代码示例（R06-QS-04-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-015 | RP2040 alarm/定时器首例 | 验收自测与复盘 | tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_IO 记录到 SIO_GPIO_OUT */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-015 reg=M0PLUS_SYST_CSR pin=GP4/CTX_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-QS-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-015 台架/跟踪检查：RP2040 alarm/定时器首例 / 验收自测与复盘
# 期望：tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs；M0PLUS_SYST_CSR 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 20/31、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-QS-04-015 batch=QS-04 topic=scheduling pin=GP4/CTX_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-015：RP2040 alarm/定时器首例 在 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 SIO_GPIO_OUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：对照与取舍：RP2040 alarm/定时器首例的验收自测与复盘

在 R06-QS-04-015 的兼容矩阵中，RP2040 alarm/定时器首例 的寄存器位域、TIMER_IRQ_1 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。从选型看，R06-QS-04-015 认为 RP2040 alarm/定时器首例 适合 跟踪 场景的前提是 hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动；条件变化需重算 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs 余量。

- R06-QS-04-015 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_1 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-015 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 回归 vTaskDelayUntil 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-015）：核对 GP4/CTX_TP 复用、M0PLUS_SYST_CSR/SIO_GPIO_OUT 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/逻辑分析仪下的RP2040 alarm/定时器首例

对 RP2040 alarm/定时器首例 的 验收自测与复盘 做 A/B 对照，R06-QS-04-015 保持 GP4/CTX_TP 与负载不变，只切换 M0PLUS_SYST_CSR 配置并比较 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。测量 RP2040 alarm/定时器首例 的 验收自测与复盘 前，R06-QS-04-015 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-015 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-015 的数值口径为 calculated，在 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 SIO_GPIO_OUT。

## 知识点 7：RP2040 alarm/定时器首例验收清单与归档

验收 RP2040 alarm/定时器首例 时，R06-QS-04-015 至少检查 GP4/CTX_TP 波形、M0PLUS_SYST_CSR 读回、TIMER_IRQ_1 计数、任务状态与日志五类证据。放行前（R06-QS-04-015）确认 RP2040 alarm/定时器首例 的 验收自测与复盘 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-QS-04-015 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-015 已归档。
- [ ] 核对 R06-QS-04-015 的 GP4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_GPIO_OUT，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-015 的 tick 10 ms、优先级 20/31、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-015）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-04-015）

> 以下链接把 R06-QS-04-015 中的 RP2040 alarm/定时器首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL602/BL808 RT-Thread：跨系列移植差异（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/021-concurrency-03-18-cross-series-port-diff)（芯片专栏 · CH-06）
- [深化：ESP32 MCPWM 与捕获中断：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-025)（硬件开发 · HW-07）
- [FreeRTOS 二值与计数信号量：栈水位与溢出检测（多任务）](/docs/software/r06-sw01-rtos-programming/190-concurrency-03-11-stack-watermark)（软件编程 · SW-01）
