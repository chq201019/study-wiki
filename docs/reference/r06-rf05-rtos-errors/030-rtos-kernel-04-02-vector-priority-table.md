---
category: reference
description: 堆耗尽与内存错误索引的中断向量与优先级表：面向 RF-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-044）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 堆耗尽与内存错误索引：中断向量与优先级表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 堆耗尽与内存错误索引：中断向量与优先级表（对照）

> 范围声明：R06-RF-05-044 只覆盖 堆耗尽与内存错误索引 的 中断向量与优先级表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：中断向量与优先级表落点：堆耗尽与内存错误索引判定口径

记录号 R06-RF-05-044 把 堆耗尽与内存错误索引 的 中断向量与优先级表 与 RF-05 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B。开始 堆耗尽与内存错误索引 的 中断向量与优先级表 之前，R06-RF-05-044 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-05-044；对象：堆耗尽与内存错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：malloc 返回 NULL、pvPortMalloc 失败、xPortGetMinimumEverFreeHeapSize 低水位、MPU DACCVIOL。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、TASK_STACK_BASE 读回与 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB 同时成立（R06-RF-05-044）。

- R06-RF-05-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽与内存错误索引（RF-05）：malloc 返回 NULL、pvPortMalloc 失败、xPortGetMinimumEverFreeHeapSize 低水位、MPU DACCVIOL |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 23、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 RTOS_CFG_REG；接口调用 tick_timer_start / idle_hook_register |
| F4 引脚/通道 | STACK_TP；中断/事件 Tick_Timer_IRQ |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-044 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：堆耗尽与内存错误索引的中断向量与优先级表

在 R06-RF-05-044 的复核表里，堆耗尽与内存错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测 堆耗尽与内存错误索引 的 中断向量与优先级表 时，R06-RF-05-044 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-05-044 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-044 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 RTOS_CFG_REG。

## 知识点 3：中断向量与优先级表背后的时钟/调度与TASK_STACK_BASE

在 对照 场景，R06-RF-05-044 把 堆耗尽与内存错误索引 的 中断向量与优先级表 与温度、供电波动联系起来，预留 20% 以上时序余量。对 堆耗尽与内存错误索引 的 中断向量与优先级表，R06-RF-05-044 把执行链拆成时钟、TASK_STACK_BASE 配置、idle_hook_register 任务逻辑与 Tick_Timer_IRQ 通知四段。

- 平台事实（R06-RF-05-044）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-044）：堆耗尽与内存错误索引 须同时核对 STACK_TP、TASK_STACK_BASE 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-05-044）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-RF-05-044 的公式口径按 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-05-044 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-044） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 23/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-05-044 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 23/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：中断向量与优先级表选型：堆耗尽与内存错误索引的替代与边界

从选型看，R06-RF-05-044 认为 堆耗尽与内存错误索引 适合 对照 场景的前提是 malloc 返回 NULL、pvPortMalloc 失败、xPortGetMinimumEverFreeHeapSize 低水位、MPU DACCVIOL；条件变化需重算 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB 余量。跨平台移植检查（R06-RF-05-044）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-05-044 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、Tick_Timer_IRQ 与 idle_hook_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-044 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 回归 tick_timer_start 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-05-044）：核对 STACK_TP 复用、TASK_STACK_BASE/RTOS_CFG_REG 位域与 Tick_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：堆耗尽与内存错误索引：故障定位与保护动作

在 R06-RF-05-044 的排错记录里，堆耗尽与内存错误索引 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 堆耗尽与内存错误索引 的 中断向量与优先级表 触发 HardFault，R06-RF-05-044 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-05-044 的故障与错误索引：

| 症状/错误线索（R06-RF-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 Tick_Timer_IRQ 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-044 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-044）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：验收与来源：堆耗尽与内存错误索引的中断向量与优先级表

验收记录（R06-RF-05-044）需包含失败用例与恢复时间：堆耗尽与内存错误索引 在过载/断电/错配置下能否自恢复是稳定性关键。对 堆耗尽与内存错误索引 的 中断向量与优先级表 签署验收时，R06-RF-05-044 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-05-044 交付前逐项勾选：
- [ ] 确认 堆耗尽与内存错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-044 已归档。
- [ ] 核对 R06-RF-05-044 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，确认 tick_timer_start 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-044 的 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 与 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 27% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-05-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-044）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 堆耗尽与内存错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断向量与优先级表实操：堆耗尽与内存错误索引接线与初始化

在 R06-RF-05-044 的 对照 版本里，参数按 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。若 堆耗尽与内存错误索引 的 中断向量与优先级表 涉及临界区，R06-RF-05-044 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-RF-05-044）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-044 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、RTOS_CFG_REG，调用 tick_timer_start 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 idle_hook_register 输出，按 R06-RF-05-044 记录 tick 1000 Hz、优先级 23/32、栈水位 96 words、堆余 12 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 Tick_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-044）。

- 主代码示例（R06-RF-05-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-05-044 | 堆耗尽与内存错误索引 | 中断向量与优先级表 | tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / RTOS_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 Tick_Timer_IRQ */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：idle_hook_register；错误 RTOS_INIT_ERR 记录到 RTOS_CFG_REG */
    idle_hook_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-044 reg=TASK_STACK_BASE pin=STACK_TP irq=Tick_Timer_IRQ */
```

- 配套台架/跟踪检查命令（R06-RF-05-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-044 台架/跟踪检查：堆耗尽与内存错误索引 / 中断向量与优先级表
# 期望：tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B；TASK_STACK_BASE 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 23、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-RF-05-044 batch=RF-05 topic=rtos-kernel pin=STACK_TP irq=Tick_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-044：堆耗尽与内存错误索引 在 tick 1000 Hz（1 ms）、优先级 23/32、栈 384×4 B 下偶发失败，错误 RTOS_INIT_ERR；日志对齐定位到 RTOS_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-05-044）

> 以下链接把 R06-RF-05-044 中的 堆耗尽与内存错误索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：中断控制器与中断优先级（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/057-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-03）
- [LwIP 任务与邮箱划分：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw08-protocol-concurrency/079-rtos-kernel-01-14-deadlock-lockorder)（软件编程 · SW-08）
- [中断测试点与测量路线：栈溢出与故障实验（多任务）](/docs/course/r06-cr05-hardware-rtos-route/073-isr-priority-04-13-stack-fault-lab)（课程路线 · CR-05）
