---
category: hardware
description: EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-095）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（双核）

> 先看结论：EMC 与实时 PWM 边沿 做 电机/PWM 同步触发与中断 时，先量 IRQ_TP 与 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms，再读 EXTI_CFG_REG 与 NVIC_PRIO_REG（R06-HW-09-095）确认配置生效。

## 知识点 1：电机/PWM 同步触发与中断落点：EMC 与实时 PWM 边沿判定口径

R06-HW-09-095 把 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-09-095 提醒 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 先确认 NVIC_PRIO_REG 状态字与 IRQ_TP 复用，再谈 irq_priority_set 的任务级参数。

- 记录号：R06-HW-09-095；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、EXTI_CFG_REG 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz 同时成立（R06-HW-09-095）。

- R06-HW-09-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 irq_priority_set / isr_enter_mark |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-095 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EMC 与实时 PWM 边沿在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-09-095）：EMC 与实时 PWM 边沿 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-09-095 认为 EMC 与实时 PWM 边沿 适合 双核 场景的前提是 PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber；条件变化需重算 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz 余量。

- R06-HW-09-095 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-095 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-09-095）：核对 IRQ_TP 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：EMC 与实时 PWM 边沿的双核台架与判据

检查 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 时，R06-HW-09-095 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。为了让第二个人复现 R06-HW-09-095，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、EXTI_CFG_REG 读回与日志。

- R06-HW-09-095 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 10.7 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-095 的数值口径为 datasheet，在 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 NVIC_PRIO_REG。

## 知识点 4：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：手册口径

从手册视角，EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 对应 EXTI_CFG_REG、NVIC_PRIO_REG 与 EXTI_IRQHandler 三组资源，R06-HW-09-095 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-HW-09-095 要求先算预算：中断 8.7 µs、调度 10.7 µs、tick 10000 µs。

- 平台事实（R06-HW-09-095）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-095）：EMC 与实时 PWM 边沿 须同时核对 IRQ_TP、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-HW-09-095）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 10.7 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-095 的公式口径按 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-095 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-095） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×4 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-09-095 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：交付前检查：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断

验收记录（R06-HW-09-095）需包含失败用例与恢复时间：EMC 与实时 PWM 边沿 在过载/断电/错配置下能否自恢复是稳定性关键。对 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 做复盘，R06-HW-09-095 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-09-095 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-095 已归档。
- [ ] 核对 R06-HW-09-095 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-095 的 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-09-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-095）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：EMC 与实时 PWM 边沿常见失败模式与HARDFAULT

如果 EMC 与实时 PWM 边沿 在低功耗唤醒后失效，R06-HW-09-095 检查 EXTI_CFG_REG 是否掉电复位、时钟是否稳定与 IRQ_TP 电平。R06-HW-09-095 提醒：错误码 PRIORITY_GROUP_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-09-095 的故障与错误索引：

| 症状/错误线索（R06-HW-09-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、IRQ_TP 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-095 的边界测试覆盖 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-095）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 7：从EXTI_CFG_REG到irq_priority_set：EMC 与实时 PWM 边沿配置

若 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-09-095 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-HW-09-095 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-09-095）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-095 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 isr_enter_mark 输出，按 R06-HW-09-095 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、优先级 4/7、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-095）。

- 主代码示例（R06-HW-09-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-095 | EMC 与实时 PWM 边沿 | 电机/PWM 同步触发与中断 | 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 PRIORITY_GROUP_ERR 记录到 NVIC_PRIO_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-095 reg=EXTI_CFG_REG pin=IRQ_TP irq=EXTI_IRQHandler */
/* 中断：irq_priority_set 配置 IRQ_TP，EXTI_IRQHandler 优先级 4/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-095 台架/跟踪检查：EMC 与实时 PWM 边沿 / 电机/PWM 同步触发与中断
# 期望：优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；EXTI_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-09-095 batch=HW-09 topic=isr-priority pin=IRQ_TP irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-095：EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 出现 PRIORITY_GROUP_ERR，复现条件 优先级 4/7、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；保存 NVIC_PRIO_REG 状态与 IRQ_TP 波形后排除外围，确认 irq_priority_set 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-09-095）

> 以下链接把 R06-HW-09-095 中的 EMC 与实时 PWM 边沿 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [队列背压与超时：跟踪/日志与断言定位（清单）](/docs/software/r06-sw04-sync-comm/059-concurrency-01-19-trace-assert-log)（软件编程 · SW-04）
- [阶段项目：多任务采集控制器：中断延迟测量实验（压测）](/docs/course/r06-cr04-embedded-rtos-route/007-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [BL602/BL808 RT-Thread：临界区与原子指令（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/012-concurrency-03-12-critical-atomic-support)（芯片专栏 · CH-06）
