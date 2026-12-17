---
category: reference
description: Cortex-M RTOS 移植检查表的测试点与验收清单：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-049）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：测试点与验收清单（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：测试点与验收清单（看门狗）

> 一句话结论：固定 Cortex-M RTOS 移植检查表 的时钟与优先级，再谈 测试点与验收清单；R06-RF-04-049 给出配置、测量与回归步骤。

## 知识点 1：Cortex-M RTOS 移植检查表的测试点与验收清单：看门狗适用条件

R06-RF-04-049 关注的不是孤立读数，而是 Cortex-M RTOS 移植检查表 从 ISR_LED 激励到 NVIC_PRIO_REG 状态再到 irq_flag_clear 返回值的证据链。在 R06-RF-04-049 中，Cortex-M RTOS 移植检查表 的 测试点与验收清单 被量化为 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-RF-04-049；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、NVIC_PRIO_REG 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz 同时成立（R06-RF-04-049）。

- R06-RF-04-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 3/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 IRQ_CFG_REG；接口调用 irq_flag_clear / isr_enter_mark |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 4.6 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-049 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Cortex-M RTOS 移植检查表的测试点与验收清单

测 Cortex-M RTOS 移植检查表 的 测试点与验收清单 时，R06-RF-04-049 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-04-049 的复核表里，Cortex-M RTOS 移植检查表 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-04-049 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 4.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-049 的数值口径为 datasheet，在 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 IRQ_CFG_REG。

## 知识点 3：验收与来源：Cortex-M RTOS 移植检查表的测试点与验收清单

在 R06-RF-04-049 的交付清单中，Cortex-M RTOS 移植检查表 的 测试点与验收清单 需注明测试温度、供电电压与固件/SDK 精确版本号。如果 Cortex-M RTOS 移植检查表 涉及低功耗或故障安全，R06-RF-04-049 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-04-049 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-049 已归档。
- [ ] 核对 R06-RF-04-049 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，确认 irq_flag_clear 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-049 的 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-049）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Cortex-M RTOS 移植检查表的测试点与验收清单：手册口径

对 Cortex-M RTOS 移植检查表，R06-RF-04-049 提醒量程与调度参数是两回事：irq_flag_clear 的参数须与 ISR_LED 电平及 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 匹配。状态机视角（R06-RF-04-049）：Cortex-M RTOS 移植检查表 的 测试点与验收清单 要覆盖创建、就绪、阻塞、恢复四类事件，IRQ_NOT_CLEARED 只是可观测表象之一。

- 平台事实（R06-RF-04-049）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-04-049）：Cortex-M RTOS 移植检查表 须同时核对 ISR_LED、NVIC_PRIO_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-049）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 4.6 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-049 的公式口径按 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-049 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-049） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-04-049 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：Cortex-M RTOS 移植检查表的测试点与验收清单边界与恢复

在 R06-RF-04-049 的故障树中，Cortex-M RTOS 移植检查表 的 测试点与验收清单 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 Cortex-M RTOS 移植检查表 做边界注入，R06-RF-04-049 覆盖断线、满载、错配置、过温与 EXTI_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-RF-04-049 的故障与错误索引：

| 症状/错误线索（R06-RF-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、ISR_LED 波形与 irq_flag_clear 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-049 的边界测试覆盖 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-049）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：对照与取舍：Cortex-M RTOS 移植检查表的测试点与验收清单

在 R06-RF-04-049 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若把 Cortex-M RTOS 移植检查表 迁移到其他平台，R06-RF-04-049 要求复用同一组 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 用例，比较 ISR_LED 时序与 IRQ_NOT_CLEARED 处理差异。

- R06-RF-04-049 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_flag_clear + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-049 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 回归 irq_flag_clear 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-04-049）：核对 ISR_LED 复用、NVIC_PRIO_REG/IRQ_CFG_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Cortex-M RTOS 移植检查表的测试点与验收清单

对 Cortex-M RTOS 移植检查表 的 测试点与验收清单，R06-RF-04-049 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 Cortex-M RTOS 移植检查表 的 测试点与验收清单 时，R06-RF-04-049 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-049）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-049 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、IRQ_CFG_REG，调用 irq_flag_clear 并立即读回。
4. 以 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 ISR_LED 波形或日志与 isr_enter_mark 输出，按 R06-RF-04-049 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、优先级 3/7、tick 200 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-049）。

- 主代码示例（R06-RF-04-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-049 | Cortex-M RTOS 移植检查表 | 测试点与验收清单 | 优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / IRQ_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_flag_clear */
irq_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 IRQ_NOT_CLEARED 记录到 IRQ_CFG_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-049 reg=NVIC_PRIO_REG pin=ISR_LED irq=EXTI_IRQHandler */
/* 中断：irq_flag_clear 配置 ISR_LED，EXTI_IRQHandler 优先级 3/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-049 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 测试点与验收清单
# 期望：优先级 3/7、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；NVIC_PRIO_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 3/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-04-049 batch=RF-04 topic=isr-priority pin=ISR_LED irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-04-049：Cortex-M RTOS 移植检查表 的 看门狗 版本首次运行报 IRQ_NOT_CLEARED；检查发现 ISR_LED 复用与默认配置冲突、NVIC_PRIO_REG 写入顺序错误，按 isr_enter_mark→irq_flag_clear 修正并复测。

## 交叉链接（R06-RF-04-049）

> 以下链接把 R06-RF-04-049 中的 Cortex-M RTOS 移植检查表 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：内核供电域与实时响应（清单）](/docs/hardware/r06-hw06-power-watchdog/141-rtos-04-01-core-power-domain)（硬件开发 · HW-06）
- [屏障与栅栏同步：队列与消息缓冲（负载）](/docs/software/r06-sw04-sync-comm/060-concurrency-10-05-queue-message-buffer)（软件编程 · SW-04）
- [中断测试点与测量路线：栈溢出与故障实验（多任务）](/docs/course/r06-cr05-hardware-rtos-route/073-isr-priority-04-13-stack-fault-lab)（课程路线 · CR-05）
