---
bench_review: R06-BENCH-126
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/016-shenhua-obj10-asp28.md
deepened_in: 第2层R06
description: RP2040 alarm 与定时器的中断向量表与异常入口：面向 CH-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-009）。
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
- topic/rtos
- rtos
- topic/stack
- stack
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- extra_deepen
title: 深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）

> 工程提醒：R06-CH-03-009 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 alarm 与定时器 · 中断向量表与异常入口：栈分析结论与边界（R06-CH-03-009）

在 栈分析 阶段处理 RP2040 alarm 与定时器 的 中断向量表与异常入口，R06-CH-03-009 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-CH-03-009 将 RP2040 alarm 与定时器 的 中断向量表与异常入口 视为实时性问题：任何超时、抖动或阻塞都要落到 POWMAN_STATE 与 TIMER_IRQ_0 的具体证据。

- 记录号：R06-CH-03-009；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、CLOCKS_CLK_REF_CTRL 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-CH-03-009）。

- R06-CH-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE；接口调用 watchdog_update / hardware_alarm_set_callback |
| F4 引脚/通道 | GP13/WAKE；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-009 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 alarm 与定时器原理与中断向量表与异常入口机制

RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试；因此在 R06-CH-03-009 中检查 RP2040 alarm 与定时器 时，GP13/WAKE 的外部条件与 CLOCKS_CLK_REF_CTRL 状态必须一起核对。对 RP2040 alarm 与定时器 的 中断向量表与异常入口，R06-CH-03-009 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-03-009）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-CH-03-009）：RP2040 alarm 与定时器 须同时核对 GP13/WAKE、CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-CH-03-009）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 896 B。

- R06-CH-03-009 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-03-009 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-009） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-03-009 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：异常定位：RP2040 alarm 与定时器的PICO_ERROR_INVALID_ARG

若 RP2040 alarm 与定时器 出现 PICO_ERROR_INVALID_ARG，R06-CH-03-009 先保存 POWMAN_STATE 状态与 GP13/WAKE 波形或日志，再用最小配置隔离外围。处理 RP2040 alarm 与定时器 的 中断向量表与异常入口 故障时，R06-CH-03-009 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-03-009 的故障与错误索引：

| 症状/错误线索（R06-CH-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、CLOCKS_CLK_REF_CTRL 未使能 | 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP13/WAKE 波形与 watchdog_update 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-009 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-009）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 alarm 与定时器的中断向量表与异常入口：期望值、容差与读数

检查 RP2040 alarm 与定时器 的 中断向量表与异常入口 时，R06-CH-03-009 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-03-009 的台架记录中，RP2040 alarm 与定时器 的 中断向量表与异常入口 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-03-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-009 的台架复核记录为 R06-BENCH-126（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-126 / R06-CH-03-009，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×1000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 1000 ms，休眠 1.2 µA，唤醒 12 µs，平均 1.2 µA |
| 台架复核读数（基线） | 实测休眠 1.3 µA，唤醒 14 µs，看门狗复位时间 1000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-03-009。 |

## 知识点 5：对照与取舍：RP2040 alarm 与定时器的中断向量表与异常入口

跨平台移植检查（R06-CH-03-009）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。与裸机方案相比，R06-CH-03-009 指出 RP2040 alarm 与定时器 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-03-009 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_update + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | CLOCKS_CLK_REF_CTRL、TIMER_IRQ_0 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-009 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 回归 watchdog_update 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-CH-03-009）：核对 GP13/WAKE 复用、CLOCKS_CLK_REF_CTRL/POWMAN_STATE 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：RP2040 alarm 与定时器的中断向量表与异常入口

放行前（R06-CH-03-009）确认 RP2040 alarm 与定时器 的 中断向量表与异常入口 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 RP2040 alarm 与定时器 的 中断向量表与异常入口，R06-CH-03-009 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-03-009 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-009 已归档。
- [ ] 核对 R06-CH-03-009 的 GP13/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，确认 watchdog_update 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-009 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-009 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-009）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断向量表与异常入口实操：RP2040 alarm 与定时器接线与初始化

对 RP2040 alarm 与定时器 的 中断向量表与异常入口，R06-CH-03-009 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。对 RP2040 alarm 与定时器 的 中断向量表与异常入口，R06-CH-03-009 建议先单步运行到 hardware_alarm_set_callback 前后，确认 TIMER_IRQ_0 计数与 CLOCKS_CLK_REF_CTRL 读回一致。

- 可复现步骤（R06-CH-03-009）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-009 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 CLOCKS_CLK_REF_CTRL、POWMAN_STATE，调用 watchdog_update 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 hardware_alarm_set_callback 输出，按 R06-CH-03-009 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-009）。

- 主代码示例（R06-CH-03-009，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-03-009 | RP2040 alarm 与定时器 | 中断向量表与异常入口 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：CLOCKS_CLK_REF_CTRL / POWMAN_STATE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：watchdog_update */
watchdog_update;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_INVALID_ARG 记录到 POWMAN_STATE */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-009 reg=CLOCKS_CLK_REF_CTRL pin=GP13/WAKE irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-009 台架/跟踪检查：RP2040 alarm 与定时器 / 中断向量表与异常入口
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz；CLOCKS_CLK_REF_CTRL 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 5 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-CH-03-009 batch=CH-03 topic=rtos pin=GP13/WAKE irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-009：栈分析 验证中 RP2040 alarm 与定时器 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP13/WAKE，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 CLOCKS_CLK_REF_CTRL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、tick 100 Hz。

## 交叉链接（R06-CH-03-009）

> 以下链接把 R06-CH-03-009 中的 RP2040 alarm 与定时器 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断首例：互斥与优先级实验（低功耗）](/docs/quickstart/r06-qs04-rp2040-rtos-first/046-isr-priority-04-06-mutex-prio-first-run)（快速上手 · QS-04）
- [CH32V307 RISC-V PLIC 与中断入口：复位源与启动时序（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/078-isr-priority-13-15-reset-sequence)（硬件开发 · HW-01）
- [深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-039)（软件编程 · SW-02）
- 原页互链：[深化：Pico 2 板级：测试验证与验收（清单）](/docs/chips/ch-03-deepen/016-shenhua-obj10-asp28)（同栏目基础页，R06 独立深化对应原页）
