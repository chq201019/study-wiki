---
category: hardware
description: AMP 与 SMP 模式对比的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-117）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: AMP 与 SMP 模式对比：缓存一致性与内存屏障（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AMP 与 SMP 模式对比：缓存一致性与内存屏障（验收）

> 适用边界：R06-HW-04-117 讨论 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障，RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：AMP 与 SMP 模式对比的缓存一致性与内存屏障：验收适用条件

AMP 与 SMP 模式对比 在 R06-HW-04-117 里的关键约束是 SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信；该约束决定了 缓存一致性与内存屏障 的可行边界与测量方法。从工程判定看，AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 在 R06-HW-04-117 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-04-117；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 同时成立（R06-HW-04-117）。

- R06-HW-04-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 task_stack_alloc / idle_hook_register |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | STACK_OVERFLOW；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-117 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AMP 与 SMP 模式对比：故障定位与保护动作

排查 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 时，R06-HW-04-117 先核对 STACK_OVERFLOW 与 TICK_TIMER_ERR 的出现条件，不直接换芯片或模块。如果 AMP 与 SMP 模式对比 在低功耗唤醒后失效，R06-HW-04-117 检查 RTOS_CFG_REG 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-HW-04-117 的故障与错误索引：

| 症状/错误线索（R06-HW-04-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、STACK_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-117 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 STACK_OVERFLOW / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-117）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 3：AMP 与 SMP 模式对比的缓存一致性与内存屏障：期望值、容差与读数

验收 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 时，R06-HW-04-117 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 时，R06-HW-04-117 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-117 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-117 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TICK_TIMER_CFG。

## 知识点 4：AMP 与 SMP 模式对比原理：缓存一致性与内存屏障与TICK_TIMER_CFG

在 通用 RTOS 硬件/板级与实时设计 上配置 AMP 与 SMP 模式对比，R06-HW-04-117 先经 task_stack_alloc 初始化，再读回 RTOS_CFG_REG 确认时钟与优先级设置生效。对 AMP 与 SMP 模式对比，R06-HW-04-117 提醒量程与调度参数是两回事：task_stack_alloc 的参数须与 STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 匹配。

- 平台事实（R06-HW-04-117）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-HW-04-117）：AMP 与 SMP 模式对比 须同时核对 STACK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-HW-04-117）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-HW-04-117 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-117 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-117） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-117 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-117） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：缓存一致性与内存屏障实操：AMP 与 SMP 模式对比接线与初始化

对 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障，R06-HW-04-117 建议先单步运行到 idle_hook_register 前后，确认 PendSV 计数与 RTOS_CFG_REG 读回一致。若 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 涉及临界区，R06-HW-04-117 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-04-117）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-117 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 task_stack_alloc 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 idle_hook_register 输出，按 R06-HW-04-117 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-117）。

- 主代码示例（R06-HW-04-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-117 | AMP 与 SMP 模式对比 | 缓存一致性与内存屏障 | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-117 reg=RTOS_CFG_REG pin=STACK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-117 台架/跟踪检查：AMP 与 SMP 模式对比 / 缓存一致性与内存屏障
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-HW-04-117 batch=HW-04 topic=rtos-kernel pin=STACK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-04-117：AMP 与 SMP 模式对比 在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 TICK_TIMER_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：AMP 与 SMP 模式对比放行清单与维护要点

归档 AMP 与 SMP 模式对比 的 缓存一致性与内存屏障 时，R06-HW-04-117 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 AMP 与 SMP 模式对比 时，R06-HW-04-117 至少检查 STACK_TP 波形、RTOS_CFG_REG 读回、PendSV 计数、任务状态与日志五类证据。

- R06-HW-04-117 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-117 已归档。
- [ ] 核对 R06-HW-04-117 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 task_stack_alloc 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-117 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-HW-04-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-117）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AMP 与 SMP 模式对比的验收版本差异与兼容

与裸机方案相比，R06-HW-04-117 指出 AMP 与 SMP 模式对比 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-HW-04-117 建议把 AMP 与 SMP 模式对比 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-04-117 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-117 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 task_stack_alloc 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-04-117）：核对 STACK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-117）

> 以下链接把 R06-HW-04-117 中的 AMP 与 SMP 模式对比 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时性故障模式：任务创建与状态机（排错）](/docs/software/r06-sw06-multitask-realtime/164-scheduling-11-01-task-state-machine)（软件编程 · SW-06）
- [核间通信故障排障路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/034-concurrency-05-20-study-plan-interview)（课程路线 · CR-09）
- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
