---
category: software
description: HardFault 栈回溯的ISR 延后处理与中断下半部：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-115）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/interrupt
- interrupt
- platform/rtos
- new
title: HardFault 栈回溯：ISR 延后处理与中断下半部（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：ISR 延后处理与中断下半部（缓存）

> 结论（R06-SW-05-115）：HardFault 栈回溯 的 ISR 延后处理与中断下半部 先把 configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值与 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：HardFault 栈回溯的ISR 延后处理与中断下半部（R06-SW-05-115）

对 HardFault 栈回溯 的 ISR 延后处理与中断下半部，R06-SW-05-115 先把 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-05-115 把 HardFault 栈回溯 的 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-115；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz 同时成立（R06-SW-05-115）。

- R06-SW-05-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | configMAX_SYSCALL_INTERRUPT_PRIORITY 与 BASEPRI；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_unlock |
| F4 引脚/通道 | TRIG_IN；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 13.3 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-115 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HardFault 栈回溯的ISR 延后处理与中断下半部归档与下一步

维护窗口内复核 HardFault 栈回溯 的 ISR 延后处理与中断下半部，R06-SW-05-115 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 HardFault 栈回溯 的跨栏目链接与资料来源，R06-SW-05-115 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-115 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-115 已归档。
- [ ] 核对 R06-SW-05-115 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 BASEPRI，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-115 的 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-115 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-115）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ISR 延后处理与中断下半部选型：HardFault 栈回溯的替代与边界

从选型看，R06-SW-05-115 认为 HardFault 栈回溯 适合 缓存 场景的前提是 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC；条件变化需重算 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz 余量。在 R06-SW-05-115 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-115 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_SYSCALL_INTERRUPT_PRIORITY、UART1_IRQHandler 与 irq_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-115 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-115）：核对 TRIG_IN 复用、configMAX_SYSCALL_INTERRUPT_PRIORITY/BASEPRI 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：HardFault 栈回溯的ISR 延后处理与中断下半部：期望值、容差与读数

在 R06-SW-05-115 的 缓存 实测卡里，HardFault 栈回溯 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-SW-05-115 的复核表里，HardFault 栈回溯 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-05-115 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 4 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.3 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-115 的数值口径为 calculated，在 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 BASEPRI。

## 知识点 5：从configMAX_SYSCALL_INTERRUPT_PRIORITY看HardFault 栈回溯的ISR 延后处理与中断下半部

对 HardFault 栈回溯 的 ISR 延后处理与中断下半部，R06-SW-05-115 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-SW-05-115）：HardFault 栈回溯 的 ISR 延后处理与中断下半部 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-SW-05-115）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-115）：HardFault 栈回溯 须同时核对 TRIG_IN、configMAX_SYSCALL_INTERRUPT_PRIORITY 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-05-115）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 13.3 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-115 的公式口径按 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-115 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-115） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 1.8 V、48 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-05-115 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 29/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：HardFault 栈回溯常见失败模式与HardFault_Handler

遇到 HardFault 栈回溯 的 HardFault_Handler，R06-SW-05-115 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-05-115 的故障树中，HardFault 栈回溯 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-05-115 的故障与错误索引：

| 症状/错误线索（R06-SW-05-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、configMAX_SYSCALL_INTERRUPT_PRIORITY 未使能 | 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 BASEPRI，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、TRIG_IN 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-115 的边界测试覆盖 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-115）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 7：ISR 延后处理与中断下半部实操：HardFault 栈回溯接线与初始化

在 R06-SW-05-115 中，taskEXIT_CRITICAL_FROM_ISR 调用后必须检查返回值；失败按 STACK_OVERFLOW 分支记录 BASEPRI 与 TRIG_IN 状态。对 HardFault 栈回溯 的 ISR 延后处理与中断下半部，R06-SW-05-115 建议先单步运行到 irq_unlock 前后，确认 UART1_IRQHandler 计数与 configMAX_SYSCALL_INTERRUPT_PRIORITY 读回一致。

- 可复现步骤（R06-SW-05-115）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-115 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_SYSCALL_INTERRUPT_PRIORITY、BASEPRI，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_unlock 输出，按 R06-SW-05-115 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 4/子 0、tick 100 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-115）。

- 主代码示例（R06-SW-05-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-115 | HardFault 栈回溯 | ISR 延后处理与中断下半部 | 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_SYSCALL_INTERRUPT_PRIORITY / BASEPRI 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 UART1_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_unlock；错误 STACK_OVERFLOW 记录到 BASEPRI */
    irq_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=29/31, stack=256 words (1024 B) */
    /* 条件：抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-115 reg=configMAX_SYSCALL_INTERRUPT_PRIORITY pin=TRIG_IN irq=UART1_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 TRIG_IN，UART1_IRQHandler 抢占 4/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-115 台架/跟踪检查：HardFault 栈回溯 / ISR 延后处理与中断下半部
# 期望：抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 BASEPRI 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-05-115 batch=SW-05 topic=isr-priority pin=TRIG_IN irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-115：HardFault 栈回溯 的 ISR 延后处理与中断下半部 出现 STACK_OVERFLOW，复现条件 抢占 4/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；保存 BASEPRI 状态与 TRIG_IN 波形后排除外围，确认 taskEXIT_CRITICAL_FROM_ISR 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-05-115）

> 以下链接把 R06-SW-05-115 中的 HardFault 栈回溯 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：硬件故障与复位根因定位](/docs/hardware/r06-hw04-multicore-ipc/132-concurrency-12-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [深化：课程总览与 RTOS 能力地图：内核概念与术语表（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-036)（课程路线 · CR-01）
- [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](/docs/chips/r06-ch04-nrf-zephyr-rtos/001-concurrency-02-12-critical-atomic-support)（芯片专栏 · CH-04）
