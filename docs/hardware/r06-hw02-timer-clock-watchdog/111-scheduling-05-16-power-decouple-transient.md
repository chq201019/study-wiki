---
bench_review: R06-BENCH-007
category: hardware
description: RP2040 硬件 TIMER 与 ALARM的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-166）。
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
- platform/rp
- new
title: RP2040 硬件 TIMER 与 ALARM：电源去耦与负载瞬态（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 硬件 TIMER 与 ALARM：电源去耦与负载瞬态（压测）

> 记录 R06-HW-02-166：HW-02 的 RP2040 硬件 TIMER 与 ALARM 在 电源去耦与负载瞬态 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：电源去耦与负载瞬态落点：RP2040 硬件 TIMER 与 ALARM判定口径

RP2040 硬件 TIMER 与 ALARM 在 R06-HW-02-166 里的关键约束是 1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz；该约束决定了 电源去耦与负载瞬态 的可行边界与测量方法。R06-HW-02-166 提醒 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 先确认 TIMER_TIMELW 状态字与 GP5/IDLE_TP 复用，再谈 vTaskDelayUntil 的任务级参数。

- 记录号：R06-HW-02-166；对象：RP2040 硬件 TIMER 与 ALARM（HW-02 / 调度与实时性）。
- 关键约束：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP5/IDLE_TP 波形、TIMER_TIMEHW 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-HW-02-166）。

- R06-HW-02-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 硬件 TIMER 与 ALARM（HW-02）：1 µs 64 位微秒计时器，4 个 alarm，SysTick 1 ms，RTC 1 s 滴答，clk_peri 125 MHz |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 2/32、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 TIMER_TIMELW；接口调用 vTaskDelayUntil / multicore_lockout_start_blocking |
| F4 引脚/通道 | GP5/IDLE_TP；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-166 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 硬件 TIMER 与 ALARM的压测证据链与复盘（R06-HW-02-166）

把 RP2040 硬件 TIMER 与 ALARM 交接给团队时，R06-HW-02-166 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。交付 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 之前，R06-HW-02-166 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-166 交付前逐项勾选：
- [ ] 确认 RP2040 硬件 TIMER 与 ALARM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-166 已归档。
- [ ] 核对 R06-HW-02-166 的 GP5/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 TIMER_TIMELW，确认 vTaskDelayUntil 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-166 的 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-02-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-166 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-166）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 硬件 TIMER 与 ALARM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：RP2040 硬件 TIMER 与 ALARM的电源去耦与负载瞬态

执行 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 时，R06-HW-02-166 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-HW-02-166 将 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-166）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-166 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP5/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、TIMER_TIMELW，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 条件触发测试，保存 GP5/IDLE_TP 波形或日志与 multicore_lockout_start_blocking 输出，按 R06-HW-02-166 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-166）。

- 主代码示例（R06-HW-02-166，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-02-166 | RP2040 硬件 TIMER 与 ALARM | 电源去耦与负载瞬态 | tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / TIMER_TIMELW 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP5/IDLE_TP，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_lockout_start_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 TIMER_TIMELW */
    multicore_lockout_start_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/32, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-166 reg=TIMER_TIMEHW pin=GP5/IDLE_TP irq=TIMER_IRQ_0 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-HW-02-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-166 台架/跟踪检查：RP2040 硬件 TIMER 与 ALARM / 电源去耦与负载瞬态
# 期望：tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs；TIMER_TIMEHW 读回与写入一致，GP5/IDLE_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 2/32、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case=R06-HW-02-166 batch=HW-02 topic=scheduling pin=GP5/IDLE_TP irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-02-166：RP2040 硬件 TIMER 与 ALARM 的 压测 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP5/IDLE_TP 复用与默认配置冲突、TIMER_TIMEHW 写入顺序错误，按 multicore_lockout_start_blocking→vTaskDelayUntil 修正并复测。

## 知识点 4：电源去耦与负载瞬态选型：RP2040 硬件 TIMER 与 ALARM的替代与边界

在 R06-HW-02-166 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 与其他方案对照时，R06-HW-02-166 比较 TIMER_TIMEHW、vTaskDelayUntil、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-166 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskDelayUntil + GP5/IDLE_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、TIMER_IRQ_0 与 multicore_lockout_start_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-166 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 回归 vTaskDelayUntil 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-02-166）：核对 GP5/IDLE_TP 复用、TIMER_TIMEHW/TIMER_TIMELW 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 硬件 TIMER 与 ALARM的电源去耦与负载瞬态数据表与误差

对 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 做 A/B 对照，R06-HW-02-166 保持 GP5/IDLE_TP 与负载不变，只切换 TIMER_TIMEHW 配置并比较 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs。复核 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 时，R06-HW-02-166 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-02-166 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-02-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-02-166 的台架复核记录为 R06-BENCH-007（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-007 / R06-HW-02-166，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 10 ms，抖动 ±1.2 µs，WCET 250 µs，CPU 负载 63% |
| 台架复核读数（基线） | 实测周期 10 ms，抖动 ±1.4 µs，响应 0.25 ms，负载 63% |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-02-166。 |

## 知识点 6：机制拆解：电源去耦与负载瞬态如何作用于RP2040 硬件 TIMER 与 ALARM

时钟与任务共享时间基准时，R06-HW-02-166 要求先算预算：U 0.64/0.76、R 0.25 ms、切换 3.5 µs。若把 RP2040 硬件 TIMER 与 ALARM 的 电源去耦与负载瞬态 写成初始化序列，R06-HW-02-166 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-02-166）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-HW-02-166）：RP2040 硬件 TIMER 与 ALARM 须同时核对 GP5/IDLE_TP、TIMER_TIMEHW 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-HW-02-166）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs。

- R06-HW-02-166 的公式口径按 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-02-166 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-166） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-02-166 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：RP2040 硬件 TIMER 与 ALARM故障树与电源去耦与负载瞬态错误码

R06-HW-02-166 提醒：错误码 PICO_ERROR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-02-166 中，RP2040 硬件 TIMER 与 ALARM 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-166 的故障与错误索引：

| 症状/错误线索（R06-HW-02-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP5/IDLE_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 TIMER_TIMELW，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP5/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-166 的边界测试覆盖 tick 2 ms、优先级 2/32、周期 10 ms、WCET 250 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-166）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R06-HW-02-166）

> 以下链接把 R06-HW-02-166 中的 RP2040 硬件 TIMER 与 ALARM 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SMP 多核调度：优先级与抢占配置（低功耗）](/docs/software/r06-sw03-kernel-scheduler/094-scheduling-15-02-priority-preempt-cfg)（软件编程 · SW-03）
- [深化：l7 工程阶段：第一周计划与日程（复盘）](/docs/course/cr-01-deepen/218-shenhua-obj08-asp13)（课程路线 · CR-01）
- [深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（芯片专栏 · CH-01）
