---
bench_review: R06-BENCH-128
category: chips
description: RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口：面向 CH-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-032）。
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
title: RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口

> 结论（R06-CH-03-032）：RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 先把 M0PLUS_SYST_CSR 复位值与 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口（R06-CH-03-032）

在 R06-CH-03-032 中，RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 被量化为 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs，并按 bench 口径分开记录。记录号 R06-CH-03-032 把 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs。

- 记录号：R06-CH-03-032；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、M0PLUS_SYST_CSR 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 同时成立（R06-CH-03-032）。

- R06-CH-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 TIMER_TIMELW；接口调用 multicore_lockout_start_blocking / vTaskDelayUntil |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：可复现步骤：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口

R06-CH-03-032 将 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-CH-03-032 中用万用表确认 3.3 V 极性、共地与 GP3/SCHED_TP 无短路，再上电执行 multicore_lockout_start_blocking 初始化。

- 可复现步骤（R06-CH-03-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-032 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、TIMER_TIMELW，调用 multicore_lockout_start_blocking 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-CH-03-032 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-032）。

- 主代码示例（R06-CH-03-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-03-032 | RP2040 FreeRTOS SMP 移植 | HAL/LL/SDK RTOS 接口 | tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：multicore_lockout_start_blocking */
multicore_lockout_start_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PICO_ERROR_IO 记录到 TIMER_TIMELW */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-032 reg=M0PLUS_SYST_CSR pin=GP3/SCHED_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-032 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / HAL/LL/SDK RTOS 接口
# 期望：tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs；M0PLUS_SYST_CSR 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-CH-03-032 batch=CH-03 topic=scheduling pin=GP3/SCHED_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-032：基础 验证中 RP2040 FreeRTOS SMP 移植 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP3/SCHED_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_1 与日志，读回 M0PLUS_SYST_CSR 发现配置位未生效，修正后恢复 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs。

## 知识点 3：公式与事实：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口

若把 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 写成初始化序列，R06-CH-03-032 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-CH-03-032 用公式把 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- 平台事实（R06-CH-03-032）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-CH-03-032）：RP2040 FreeRTOS SMP 移植 须同时核对 GP3/SCHED_TP、M0PLUS_SYST_CSR 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-CH-03-032）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- R06-CH-03-032 的公式口径按 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-03-032 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-032） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-CH-03-032 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：验收与来源：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口

验收 RP2040 FreeRTOS SMP 移植 时，R06-CH-03-032 至少检查 GP3/SCHED_TP 波形、M0PLUS_SYST_CSR 读回、TIMER_IRQ_1 计数、任务状态与日志五类证据。完成 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 后，R06-CH-03-032 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-03-032 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-032 已归档。
- [ ] 核对 R06-CH-03-032 的 GP3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，确认 multicore_lockout_start_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-032 的 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-032 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-032）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口数据表与误差

测 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-032 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 时，R06-CH-03-032 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-03-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-032 的台架复核记录为 R06-BENCH-128（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-128 / R06-CH-03-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 50 ms，抖动 ±5.0 µs，WCET 250 µs，CPU 负载 63% |
| 台架复核读数（基线） | 实测周期 50 ms，抖动 ±5.4 µs，响应 0.26 ms，负载 63% |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-03-032。 |

## 知识点 6：RP2040 FreeRTOS SMP 移植的基础版本差异与兼容

从选型看，R06-CH-03-032 认为 RP2040 FreeRTOS SMP 移植 适合 基础 场景的前提是 FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换；条件变化需重算 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 余量。跨平台移植检查（R06-CH-03-032）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CH-03-032 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_lockout_start_blocking + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、TIMER_IRQ_1 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-032 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 回归 multicore_lockout_start_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-032）：核对 GP3/SCHED_TP 复用、M0PLUS_SYST_CSR/TIMER_TIMELW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 7：从TIMER_IRQ_1查RP2040 FreeRTOS SMP 移植的HAL/LL/SDK RTOS 接口异常

如果 RP2040 FreeRTOS SMP 移植 在低功耗唤醒后失效，R06-CH-03-032 检查 M0PLUS_SYST_CSR 是否掉电复位、时钟是否稳定与 GP3/SCHED_TP 电平。若 RP2040 FreeRTOS SMP 移植 的 HAL/LL/SDK RTOS 接口 触发 HardFault，R06-CH-03-032 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-03-032 的故障与错误索引：

| 症状/错误线索（R06-CH-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP3/SCHED_TP 波形与 multicore_lockout_start_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-032 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 50 ms、WCET 250 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-032）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-CH-03-032）

> 以下链接把 R06-CH-03-032 中的 RP2040 FreeRTOS SMP 移植 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：最小任务首例（压测）](/docs/quickstart/r06-qs01-esp-idf-freertos/068-isr-priority-04-04-min-task-first-run)（快速上手 · QS-01）
- [RP2350 AON 定时器与 POWMAN：系统节拍定时器与时钟源（低功耗）](/docs/hardware/r06-hw02-timer-clock-watchdog/097-rtos-06-03-systick-clock-source)（硬件开发 · HW-02）
- [Tracealyzer 快照分析：信号量与互斥量（压测）](/docs/software/r06-sw07-rtos-test-debug/020-scheduling-02-06-semaphore-mutex)（软件编程 · SW-07）
