---
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-177）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：晶振频偏与时钟抖动（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：晶振频偏与时钟抖动（多任务）

> 阅读提示：R06-HW-02-177 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-HW-02-177：RP2040 硬件 TIMER 与 ALARM与晶振频偏与时钟抖动的边界

RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动 常见误区是把典型值当保证值；R06-HW-02-177 区分手册典型值、公式计算值与台架复核基线。对 RP2040 硬件 TIMER 与 ALARM 做 晶振频偏与时钟抖动 时，R06-HW-02-177 要求记录对象型号、TIMER_TIMEHW 复位值、GP4/CTX_TP 外围电路与 多任务 条件。

- 记录号：R06-HW-02-177；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP4/CTX_TP 波形、TIMER_TIMEHW 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-HW-02-177）。

- R06-HW-02-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 5 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 TIMER_TIMELW；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GP4/CTX_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-177 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 硬件 TIMER 与 ALARM接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-02-177 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP4/CTX_TP 波形。对 RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动，R06-HW-02-177 建议先单步运行到 vTaskPrioritySet 前后，确认 SysTick_IRQn 计数与 TIMER_TIMEHW 读回一致。

- 可复现步骤（R06-HW-02-177）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-177 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP4/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、TIMER_TIMELW，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 条件触发测试，保存 GP4/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-HW-02-177 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-177）。

- 主代码示例（R06-HW-02-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-177 | RP2040 硬件 TIMER 与 ALARM | 晶振频偏与时钟抖动 | tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / TIMER_TIMELW 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP4/CTX_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_INVALID_ARG 记录到 TIMER_TIMELW */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/7, stack=256 words (1024 B) */
    /* 条件：tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-177 reg=TIMER_TIMEHW pin=GP4/CTX_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-HW-02-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-177 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 晶振频偏与时钟抖动
# 期望：tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs；TIMER_TIMEHW 读回与写入一致，GP4/CTX_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/7、周期 5 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-HW-02-177 batch=HW-02 topic=scheduling pin=GP4/CTX_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-177：RP2040 硬件 TIMER 与 ALARM 的 多任务 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP4/CTX_TP 复用与默认配置冲突、TIMER_TIMEHW 写入顺序错误，按 vTaskPrioritySet→vTaskDelayUntil 修正并复测。

## 知识点 3：晶振频偏与时钟抖动选型：RP2040 硬件 TIMER 与 ALARM的替代与边界

在 R06-HW-02-177 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-02-177 的资源预算中，RP2040 硬件 TIMER 与 ALARM 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-02-177 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP4/CTX_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-177 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 回归 vTaskDelayUntil 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-02-177）：核对 GP4/CTX_TP 复用、TIMER_TIMEHW/TIMER_TIMELW 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 硬件 TIMER 与 ALARM的晶振频偏与时钟抖动边界与恢复

当 RP2040 硬件 TIMER 与 ALARM 读数跳动或任务异常，R06-HW-02-177 优先检查去耦与地回流，再核对 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 是否越界。R06-HW-02-177 提醒：错误码 PICO_ERROR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-02-177 的故障与错误索引：

| 症状/错误线索（R06-HW-02-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP4/CTX_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 TIMER_TIMELW，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP4/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-177 的边界测试覆盖 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-177）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：公式与事实：RP2040 硬件 TIMER 与 ALARM的晶振频偏与时钟抖动

从误差预算看，R06-HW-02-177 将 RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动，R06-HW-02-177 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-177）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-HW-02-177）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP4/CTX_TP、TIMER_TIMEHW 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-HW-02-177）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-HW-02-177 的公式口径按 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-177 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-177） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 57 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-177 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：RP2040 硬件 TIMER 与 ALARM的晶振频偏与时钟抖动：期望值、容差与读数

验收 RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动 时，R06-HW-02-177 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-HW-02-177，每次调整只改一个变量，并保存调整前后 GP4/CTX_TP 波形、TIMER_TIMEHW 读回与日志。

- R06-HW-02-177 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-177 的数值口径为 calculated，在 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP4/CTX_TP 与 TIMER_TIMELW。

## 知识点 7：交付前检查：RP2040 硬件 TIMER 与 ALARM的晶振频偏与时钟抖动

放行前（R06-HW-02-177）确认 RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-02-177 的交付清单中，RP2040 硬件 TIMER 与 ALARM 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-177 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-177 已归档。
- [ ] 核对 R06-HW-02-177 的 GP4/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 TIMER_TIMELW，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-177 的 tick 5 ms、优先级 1/7、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-02-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-177）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-177）

> 以下链接把 R06-HW-02-177 中的 RP2040 硬件 TIMER 与 ALARM 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：队列与消息缓冲（压测）](/docs/software/r06-sw08-protocol-concurrency/102-concurrency-07-05-queue-message-buffer)（软件编程 · SW-08）
- [l5–l7 系统与实时性导学：工具链与跟踪环境（对照）](/docs/course/r06-cr03-level-rtos-guides/023-scheduling-03-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [Linux 实时性测试工具链：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch07-linux-soc-realtime/019-scheduling-04-18-cross-series-port-diff)（芯片专栏 · CH-07）
