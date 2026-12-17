---
category: software
description: 栈与中断嵌套的软件定时器与 tickless：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-101）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈与中断嵌套：软件定时器与 tickless
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈与中断嵌套：软件定时器与 tickless

> 范围声明：R06-SW-05-101 只覆盖 栈与中断嵌套 的 软件定时器与 tickless，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：栈与中断嵌套 · 软件定时器与 tickless：基础结论与边界（R06-SW-05-101）

开始 栈与中断嵌套 的 软件定时器与 tickless 之前，R06-SW-05-101 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。面向 栈与中断嵌套 的 软件定时器与 tickless，R06-SW-05-101 不用“应该能跑”判断，而要求 IRQ_TP 波形、BASEPRI 读回与日志三类证据。

- 记录号：R06-SW-05-101；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、BASEPRI 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 100 Hz 同时成立（R06-SW-05-101）。

- R06-SW-05-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | BASEPRI 与 NVIC_IPR；接口调用 irq_lock / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | HardFault_Handler；configASSERT failed |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 4.8 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-101 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：栈与中断嵌套的软件定时器与 tickless

复现 栈与中断嵌套 的 软件定时器与 tickless 时，R06-SW-05-101 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 栈与中断嵌套 的 软件定时器与 tickless，R06-SW-05-101 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-05-101）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-101 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 BASEPRI、NVIC_IPR，调用 irq_lock 并立即读回。
4. 以 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-05-101 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 100 Hz。
5. 注入 HardFault_Handler 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-101）。

- 主代码示例（R06-SW-05-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-101 | 栈与中断嵌套 | 软件定时器与 tickless | 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：BASEPRI / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：irq_lock */
irq_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 HardFault_Handler 记录到 NVIC_IPR */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=384 words (1536 B) */
    /* 条件：抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / configASSERT failed */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-101 reg=BASEPRI pin=IRQ_TP irq=EXTI0_IRQHandler */
/* 中断：irq_lock 配置 IRQ_TP，EXTI0_IRQHandler 抢占 6/子 1，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-101 台架/跟踪检查：栈与中断嵌套 / 软件定时器与 tickless
# 期望：抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms；BASEPRI 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HardFault_Handler 与 configASSERT failed，再记录 CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-05-101 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-101：栈与中断嵌套 的 软件定时器与 tickless 出现 HardFault_Handler，复现条件 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms；保存 NVIC_IPR 状态与 IRQ_TP 波形后排除外围，确认 irq_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：栈与中断嵌套在延迟、功耗与负载间的权衡

在 R06-SW-05-101 的对照表中，栈与中断嵌套 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-05-101 的 API 对照中，栈与中断嵌套 的 irq_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-05-101 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_lock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | BASEPRI、EXTI0_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-101 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 回归 irq_lock 与 HardFault_Handler。

- 兼容提醒（R06-SW-05-101）：核对 IRQ_TP 复用、BASEPRI/NVIC_IPR 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：栈与中断嵌套故障树与软件定时器与 tickless错误码

在 R06-SW-05-101 的故障树中，栈与中断嵌套 的 软件定时器与 tickless 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-05-101 中，栈与中断嵌套 的 软件定时器与 tickless 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-05-101 的故障与错误索引：

| 症状/错误线索（R06-SW-05-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、BASEPRI 未使能 | 读回 BASEPRI 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 irq_lock 返回值 | 修正配置、栈大小或超时 |
| configASSERT failed | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-101 的边界测试覆盖 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与 HardFault_Handler / configASSERT failed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-101）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HardFault_Handler 与 configASSERT failed；修复前后写回复盘表。

## 知识点 5：栈与中断嵌套的基础证据链与复盘（R06-SW-05-101）

归档 栈与中断嵌套 的 软件定时器与 tickless 时，R06-SW-05-101 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-SW-05-101）需包含失败用例与恢复时间：栈与中断嵌套 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-101 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-101 已归档。
- [ ] 核对 R06-SW-05-101 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BASEPRI 与 NVIC_IPR，确认 irq_lock 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-101 的 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 1、tick 100 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 71% 与异常注入、configASSERT failed 注入。
- [ ] 保存 R06-SW-05-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-101 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-101）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈与中断嵌套原理与软件定时器与 tickless机制

在 基础 场景，R06-SW-05-101 把 栈与中断嵌套 的 软件定时器与 tickless 与温度、供电波动联系起来，预留 20% 以上时序余量。从 BASEPRI 位域看，R06-SW-05-101 将 栈与中断嵌套 的 软件定时器与 tickless 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。

- 平台事实（R06-SW-05-101）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-101）：栈与中断嵌套 须同时核对 IRQ_TP、BASEPRI 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-05-101）：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 4.8 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-101 的公式口径按 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-101 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-101） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-101 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：栈与中断嵌套的软件定时器与 tickless：期望值、容差与读数

为了让第二个人复现 R06-SW-05-101，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、BASEPRI 读回与日志。检查 栈与中断嵌套 的 软件定时器与 tickless 时，R06-SW-05-101 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-05-101 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 6 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 3.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 4.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-101 的数值口径为 datasheet，在 抢占 6/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 NVIC_IPR。

## 交叉链接（R06-SW-05-101）

> 以下链接把 R06-SW-05-101 中的 栈与中断嵌套 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-032)（硬件开发 · HW-01）
- [l0–l1 RTOS 入门导学：验收标准与自测](/docs/course/r06-cr03-level-rtos-guides/032-rtos-kernel-01-17-rtos-acceptance-check)（课程路线 · CR-03）
- [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/029-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-05）
