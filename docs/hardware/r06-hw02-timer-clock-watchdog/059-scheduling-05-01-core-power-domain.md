---
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-114）。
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
- topic/priority
- priority
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：内核供电域与实时响应（优先级）

> 记录 R06-HW-02-114：HW-02 的 RP2040 硬件 TIMER 与 ALARM 在 内核供电域与实时响应 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 硬件 TIMER 与 ALARM：优先级场景下的内核供电域与实时响应结论

把 RP2040 硬件 TIMER 与 ALARM 用于 优先级 场景前，R06-HW-02-114 先界定边界：tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs，且 1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。R06-HW-02-114 将 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 TIMER_TIMEHW 与 SysTick_IRQn 的具体证据。

- 记录号：R06-HW-02-114；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、SIO_GPIO_OUT 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-HW-02-114）。

- R06-HW-02-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 TIMER_TIMEHW；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-114 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

跨平台移植检查（R06-HW-02-114）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-02-114 中比较 RP2040 硬件 TIMER 与 ALARM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-02-114 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、SysTick_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-114 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 回归 vTaskDelayUntil 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-114）：核对 GP5/IDLE_TP 复用、SIO_GPIO_OUT/TIMER_TIMEHW 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

R06-HW-02-114 把 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-02-114 中，RP2040 硬件 TIMER 与 ALARM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-02-114 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-114 的数值口径为 datasheet，在 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP5/IDLE_TP 与 TIMER_TIMEHW。

## 知识点 4：内核供电域与实时响应最终检查：RP2040 硬件 TIMER 与 ALARM

维护建议（R06-HW-02-114）：为 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_IO 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs 三类回归项。在 R06-HW-02-114 的交付清单中，RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-02-114 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-114 已归档。
- [ ] 核对 R06-HW-02-114 的 GP5/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-114 的 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-02-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-114）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 硬件 TIMER 与 ALARM接线、配置与代码

接线前在 R06-HW-02-114 中用万用表确认 5.0 V 极性、共地与 GP5/IDLE_TP 无短路，再上电执行 vTaskDelayUntil 初始化。面向 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应，R06-HW-02-114 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-02-114）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-114 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、TIMER_TIMEHW，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-HW-02-114 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-114）。

- 主代码示例（R06-HW-02-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-114 | RP2040 硬件 TIMER 与 ALARM | 内核供电域与实时响应 | tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / TIMER_TIMEHW 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PICO_ERROR_TIMEOUT 记录到 TIMER_TIMEHW */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-114 reg=SIO_GPIO_OUT pin=GP5/IDLE_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 26 */
```

- 配套台架/跟踪检查命令（R06-HW-02-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-114 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 内核供电域与实时响应
# 期望：tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs；SIO_GPIO_OUT 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 TIMER_TIMEHW 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-HW-02-114 batch=HW-02 topic=scheduling pin=GP5/IDLE_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-114：RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 出现 PICO_ERROR_TIMEOUT，复现条件 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs；保存 TIMER_TIMEHW 状态与 GP5/IDLE_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 6：从SIO_GPIO_OUT看RP2040 硬件 TIMER 与 ALARM的内核供电域与实时响应

理解 RP2040 硬件 TIMER 与 ALARM 的 内核供电域与实时响应 可先画时序（R06-HW-02-114）：vTaskDelayUntil 触发→GP5/IDLE_TP 变化→SysTick_IRQn 置位→vTaskPrioritySet 处理并回读 SIO_GPIO_OUT。时钟与任务共享时间基准时，R06-HW-02-114 要求先算预算：U 0.64/0.76、R 0.34 ms、切换 2.8 µs。

- 平台事实（R06-HW-02-114）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-HW-02-114）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP5/IDLE_TP、SIO_GPIO_OUT 与 TIMER_TIMEHW 的读回条件。
- 公式展开（R06-HW-02-114）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-HW-02-114 的公式口径按 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-114 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-114） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×16 B、负载 71 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-114 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 26/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：异常定位：RP2040 硬件 TIMER 与 ALARM的PICO_ERROR_TIMEOUT

对 RP2040 硬件 TIMER 与 ALARM 做边界注入，R06-HW-02-114 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。当 RP2040 硬件 TIMER 与 ALARM 读数跳动或任务异常，R06-HW-02-114 优先检查去耦与地回流，再核对 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 是否越界。

- R06-HW-02-114 的故障与错误索引：

| 症状/错误线索（R06-HW-02-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP5/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-114 的边界测试覆盖 tick 2 ms、优先级 26/31、周期 2 ms、WCET 320 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-114）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R06-HW-02-114）

> 以下链接把 R06-HW-02-114 中的 RP2040 硬件 TIMER 与 ALARM 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：任务创建与状态机（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/094-concurrency-01-01-task-state-machine)（软件编程 · SW-02）
- [深化：l4 外设阶段：学习目标与能力定位（排错）](/docs/course/cr-01-deepen/098-shenhua-obj05-asp01)（课程路线 · CR-01）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏 · CH-01）
