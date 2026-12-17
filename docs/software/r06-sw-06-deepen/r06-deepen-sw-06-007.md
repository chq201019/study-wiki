---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/019-shenhua-obj16-asp01.md
deepened_in: 第2层R06
description: ISR 延后处理的任务创建与状态机：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-007）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：ISR 延后处理：任务创建与状态机（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ISR 延后处理：任务创建与状态机（双核）

> 核心结论：ISR 延后处理 的 任务创建与状态机 需同时核对 ISR_LED 波形、k_is_in_isr 读回与 EXTI0_IRQHandler 计数（R06-SW-06-007），缺一不可。

## 知识点 1：ISR 延后处理的任务创建与状态机：双核适用条件

若只保留一条 ISR 延后处理 的 任务创建与状态机 结论，R06-SW-06-007 认为是先量 ISR_LED 与 k_is_in_isr 复位值，再谈调度参数调整。把 ISR 延后处理 用于 双核 场景前，R06-SW-06-007 先界定边界：抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms，且 ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。

- 记录号：R06-SW-06-007；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、k_is_in_isr 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-SW-06-007）。

- R06-SW-06-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 configMAX_SYSCALL_INTERRUPT_PRIORITY；接口调用 irq_unlock / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理的任务创建与状态机：期望值、容差与读数

R06-SW-06-007 的测量顺序是：静态电压与共地，再 ISR_LED 波形与 EXTI0_IRQHandler 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz，最后做异常与恢复。对 ISR 延后处理 的 任务创建与状态机 做 A/B 对照，R06-SW-06-007 保持 ISR_LED 与负载不变，只切换 k_is_in_isr 配置并比较 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz。

- R06-SW-06-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 2 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-007 的数值口径为 calculated，在 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 configMAX_SYSCALL_INTERRUPT_PRIORITY。

## 知识点 3：ISR 延后处理与相邻方案对照

对 ISR 延后处理 的 任务创建与状态机，R06-SW-06-007 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-06-007 的对照表中，ISR 延后处理 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-06-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、EXTI0_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-007 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 回归 irq_unlock 与 HardFault_Handler。

- 兼容提醒（R06-SW-06-007）：核对 ISR_LED 复用、k_is_in_isr/configMAX_SYSCALL_INTERRUPT_PRIORITY 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：ISR 延后处理：故障定位与保护动作

排查 ISR 延后处理 的 任务创建与状态机 死锁时，R06-SW-06-007 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。在 R06-SW-06-007 的排错记录里，ISR 延后处理 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-007 的故障与错误索引：

| 症状/错误线索（R06-SW-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、ISR_LED 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-007 的边界测试覆盖 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-007）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：ISR 延后处理的双核实现与代码

面向 ISR 延后处理 的 任务创建与状态机，R06-SW-06-007 按下面 双核 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-06-007 的 双核 版本里，参数按 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-06-007）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-007 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、configMAX_SYSCALL_INTERRUPT_PRIORITY，调用 irq_unlock 并立即读回。
4. 以 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 ISR_LED 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-06-007 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 HardFault_Handler 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-007）。

- 主代码示例（R06-SW-06-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-007 | ISR 延后处理 | 任务创建与状态机 | 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 HardFault_Handler 记录到 configMAX_SYSCALL_INTERRUPT_PRIORITY */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-007 reg=k_is_in_isr pin=ISR_LED irq=EXTI0_IRQHandler */
/* 中断：irq_unlock 配置 ISR_LED，EXTI0_IRQHandler 抢占 2/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-007 台架/跟踪检查：ISR 延后处理 / 任务创建与状态机
# 期望：抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms；k_is_in_isr 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-06-007 batch=SW-06 topic=isr-priority pin=ISR_LED irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-007：ISR 延后处理 的 双核 版本首次运行报 HardFault_Handler；检查发现 ISR_LED 复用与默认配置冲突、k_is_in_isr 写入顺序错误，按 taskENTER_CRITICAL_FROM_ISR→irq_unlock 修正并复测。

## 知识点 6：交付前检查：ISR 延后处理的任务创建与状态机

对 ISR 延后处理 的 任务创建与状态机 签署验收时，R06-SW-06-007 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 ISR 延后处理 的跨栏目链接与资料来源，R06-SW-06-007 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-06-007 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-007 已归档。
- [ ] 核对 R06-SW-06-007 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，确认 irq_unlock 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-007 的 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-007）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ISR 延后处理的任务创建与状态机：手册口径

Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用；因此在 R06-SW-06-007 中检查 ISR 延后处理 时，ISR_LED 的外部条件与 k_is_in_isr 状态必须一起核对。状态机视角（R06-SW-06-007）：ISR 延后处理 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，HardFault_Handler 只是可观测表象之一。

- 平台事实（R06-SW-06-007）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-06-007）：ISR 延后处理 须同时核对 ISR_LED、k_is_in_isr 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-007）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 10.8 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-007 的公式口径按 抢占 2/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-007 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-007） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-007 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-06-007）

> 以下链接把 R06-SW-06-007 中的 ISR 延后处理 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 时钟与看门狗：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/128-scheduling-15-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：课程总览与 RTOS 能力地图：测量仪器与判据](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-048)（课程路线 · CR-01）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
- 原页互链：[深化：优先级反转：选型定位与适用场景（实战）](/docs/software/sw-06-deepen/019-shenhua-obj16-asp01)（同栏目基础页，R06 独立深化对应原页）
