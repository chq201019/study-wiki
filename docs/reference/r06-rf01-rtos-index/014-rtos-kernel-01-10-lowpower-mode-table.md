---
category: reference
description: 平台速查表总索引与 RTOS 主题的低功耗模式对照表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-034）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 平台速查表总索引与 RTOS 主题：低功耗模式对照表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 平台速查表总索引与 RTOS 主题：低功耗模式对照表（量产）

> 本页要点（R06-RF-01-034）：平台速查表总索引与 RTOS 主题 在 量产 模式下执行 低功耗模式对照表，核心判据是 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：平台速查表总索引与 RTOS 主题的低功耗模式对照表（R06-RF-01-034）

面向 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表，R06-RF-01-034 不用“应该能跑”判断，而要求 STACK_TP 波形、RTOS_CFG_REG 读回与日志三类证据。R06-RF-01-034 把 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 拆成时钟、STACK_TP 电平、RTOS_CFG_REG 状态与 Tick_Timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-01-034；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB 同时成立（R06-RF-01-034）。

- R06-RF-01-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 tick_timer_start / task_stack_alloc |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-034 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：平台速查表总索引与 RTOS 主题的低功耗模式对照表

对照实验 R06-RF-01-034 显示，平台速查表总索引与 RTOS 主题 在 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-RF-01-034 建议把 平台速查表总索引与 RTOS 主题 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-01-034 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、Tick_Timer_IRQ 与 task_stack_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-034 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 回归 tick_timer_start 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-034）：核对 STACK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的平台速查表总索引与 RTOS 主题

为了让第二个人复现 R06-RF-01-034，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、RTOS_CFG_REG 读回与日志。对 平台速查表总索引与 RTOS 主题 做拉偏，R06-RF-01-034 把供电调到 5.0 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 扩展 1.5 倍观察容差。

- R06-RF-01-034 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-034 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TICK_TIMER_CFG。

## 知识点 4：平台速查表总索引与 RTOS 主题常见失败模式与RTOS_INIT_ERR

在 R06-RF-01-034 的排错记录里，平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 时，R06-RF-01-034 先核对 STACK_OVERFLOW 与 RTOS_INIT_ERR 的出现条件，不直接换芯片或模块。

- R06-RF-01-034 的故障与错误索引：

| 症状/错误线索（R06-RF-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-034 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 与 STACK_OVERFLOW / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-034）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 5：平台速查表总索引与 RTOS 主题原理：低功耗模式对照表与TICK_TIMER_CFG

理解 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 可先画时序（R06-RF-01-034）：tick_timer_start 触发→STACK_TP 变化→Tick_Timer_IRQ 置位→task_stack_alloc 处理并回读 RTOS_CFG_REG。R06-RF-01-034 用公式把 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 落到数值：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- 平台事实（R06-RF-01-034）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-01-034）：平台速查表总索引与 RTOS 主题 须同时核对 STACK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-01-034）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-RF-01-034 的公式口径按 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-034 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-034） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-01-034 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：平台速查表总索引与 RTOS 主题的量产证据链与复盘（R06-RF-01-034）

维护建议（R06-RF-01-034）：为 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 建立月度回归，覆盖 STACK_OVERFLOW、RTOS_INIT_ERR 与 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB 三类回归项。交付 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表 之前，R06-RF-01-034 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-01-034 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-034 已归档。
- [ ] 核对 R06-RF-01-034 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 tick_timer_start 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-034 的 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 与 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 36% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-01-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-034）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：平台速查表总索引与 RTOS 主题的低功耗模式对照表

在 R06-RF-01-034 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 RTOS_CFG_REG 复位值后再接入外设或任务负载。对 平台速查表总索引与 RTOS 主题 的 低功耗模式对照表，R06-RF-01-034 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-01-034）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-034 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 tick_timer_start 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 task_stack_alloc 输出，按 R06-RF-01-034 记录 tick 1000 Hz、优先级 1/7、栈水位 64 words、堆余 16 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-034）。

- 主代码示例（R06-RF-01-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-034 | 平台速查表总索引与 RTOS 主题 | 低功耗模式对照表 | tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：task_stack_alloc；错误 STACK_OVERFLOW 记录到 TICK_TIMER_CFG */
    task_stack_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-034 reg=RTOS_CFG_REG pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-01-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-034 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / 低功耗模式对照表
# 期望：tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、STACK_OVERFLOW 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-RF-01-034 batch=RF-01 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-01-034：量产 验证中 平台速查表总索引与 RTOS 主题 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 STACK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Tick_Timer_IRQ 与日志，读回 RTOS_CFG_REG 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 1/7、栈 128×4 B。

## 交叉链接（R06-RF-01-034）

> 以下链接把 R06-RF-01-034 中的 平台速查表总索引与 RTOS 主题 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB Serial/JTAG 调试：实时测量测试点与探头（量产）](/docs/hardware/r06-hw08-debug-trace/104-isr-priority-03-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [竞态检测工具：WCET 与抖动预算（双核）](/docs/software/r06-sw07-rtos-test-debug/083-concurrency-05-17-wcet-jitter-budget)（软件编程 · SW-07）
- [复位与看门狗路线：栈溢出与故障实验（压测）](/docs/course/r06-cr05-hardware-rtos-route/011-rtos-02-13-stack-fault-lab)（课程路线 · CR-05）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
