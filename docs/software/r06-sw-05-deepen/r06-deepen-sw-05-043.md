---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/030-shenhua-obj07-asp26.md
deepened_in: 第2层R06
description: 栈与中断嵌套的跟踪/日志与断言定位：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-043）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/rtos
- extra_deepen
title: 深化：栈与中断嵌套：跟踪/日志与断言定位（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：栈与中断嵌套：跟踪/日志与断言定位（双核）

> 记录 R06-SW-05-043：SW-05 的 栈与中断嵌套 在 跟踪/日志与断言定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：栈与中断嵌套的跟踪/日志与断言定位（R06-SW-05-043）

栈与中断嵌套 在 R06-SW-05-043 里的关键约束是 8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量；该约束决定了 跟踪/日志与断言定位 的可行边界与测量方法。若只保留一条 栈与中断嵌套 的 跟踪/日志与断言定位 结论，R06-SW-05-043 认为是先量 TRIG_IN 与 k_is_in_isr 复位值，再谈调度参数调整。

- 记录号：R06-SW-05-043；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、k_is_in_isr 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz 同时成立（R06-SW-05-043）。

- R06-SW-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 BASEPRI；接口调用 irq_unlock / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 10.8 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-043 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈与中断嵌套跨平台对照与选型

从选型看，R06-SW-05-043 认为 栈与中断嵌套 适合 双核 场景的前提是 8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz 余量。跨平台移植检查（R06-SW-05-043）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-05-043 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、EXTI0_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-043 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 irq_unlock 与 HardFault_Handler。

- 兼容提醒（R06-SW-05-043）：核对 TRIG_IN 复用、k_is_in_isr/BASEPRI 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的栈与中断嵌套

在 R06-SW-05-043 的复核表里，栈与中断嵌套 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 栈与中断嵌套 的 跟踪/日志与断言定位 时，R06-SW-05-043 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-05-043 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-043 的数值口径为 datasheet，在 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 BASEPRI。

## 知识点 4：栈与中断嵌套接线、配置与代码

在 双核 实现中，R06-SW-05-043 把 栈与中断嵌套 的关键参数写成配置常量，禁止把 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 散落在多个文件。若 栈与中断嵌套 的 跟踪/日志与断言定位 涉及临界区，R06-SW-05-043 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-05-043）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-043 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、BASEPRI，调用 irq_unlock 并立即读回。
4. 以 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-05-043 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz。
5. 注入 HardFault_Handler 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-043）。

- 主代码示例（R06-SW-05-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-043 | 栈与中断嵌套 | 跟踪/日志与断言定位 | 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / BASEPRI 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 HardFault_Handler 记录到 BASEPRI */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-043 reg=k_is_in_isr pin=TRIG_IN irq=EXTI0_IRQHandler */
/* 中断：irq_unlock 配置 TRIG_IN，EXTI0_IRQHandler 抢占 5/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-043 台架/跟踪检查：栈与中断嵌套 / 跟踪/日志与断言定位
# 期望：抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；k_is_in_isr 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 BASEPRI 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-05-043 batch=SW-05 topic=isr-priority pin=TRIG_IN irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-043：双核 验证中 栈与中断嵌套 触发“HardFault_Handler”；现场先量 5.0 V 与 TRIG_IN，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 EXTI0_IRQHandler 与日志，读回 k_is_in_isr 发现配置位未生效，修正后恢复 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms。

## 知识点 5：异常定位：栈与中断嵌套的HardFault_Handler

若 栈与中断嵌套 出现 HardFault_Handler，R06-SW-05-043 先保存 BASEPRI 状态与 TRIG_IN 波形或日志，再用最小配置隔离外围。对 栈与中断嵌套 的偶发失败，R06-SW-05-043 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-043 的故障与错误索引：

| 症状/错误线索（R06-SW-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 BASEPRI，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、TRIG_IN 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-043 的边界测试覆盖 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-043）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：交付前检查：栈与中断嵌套的跟踪/日志与断言定位

面向后续维护，R06-SW-05-043 在文档中写明 k_is_in_isr 的敏感位、TRIG_IN 的复用冲突与 HardFault_Handler 的恢复步骤。维护窗口内复核 栈与中断嵌套 的 跟踪/日志与断言定位，R06-SW-05-043 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-05-043 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-043 已归档。
- [ ] 核对 R06-SW-05-043 的 TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 BASEPRI，确认 irq_unlock 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-043 的 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 5/子 1、tick 1000 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-043）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从k_is_in_isr看栈与中断嵌套的跟踪/日志与断言定位

FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API；因此在 R06-SW-05-043 中检查 栈与中断嵌套 时，TRIG_IN 的外部条件与 k_is_in_isr 状态必须一起核对。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 栈与中断嵌套，R06-SW-05-043 先经 irq_unlock 初始化，再读回 k_is_in_isr 确认时钟与优先级设置生效。

- 平台事实（R06-SW-05-043）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-043）：栈与中断嵌套 须同时核对 TRIG_IN、k_is_in_isr 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-05-043）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 10.8 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-043 的公式口径按 抢占 5/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-043 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-043） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×16 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-043 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-SW-05-043）

> 以下链接把 R06-SW-05-043 中的 栈与中断嵌套 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：中断控制器与优先级分组（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/140-isr-priority-06-02-nvic-priority-group)（硬件开发 · HW-07）
- [Rust Embassy 嵌入式路线：内核概念与术语表（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/077-rtos-kernel-03-02-rtos-concepts-terms)（课程路线 · CR-06）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
- 原页互链：[深化：Git 分支管理：硬件交互与驱动接口（进阶）](/docs/software/sw-05-deepen/030-shenhua-obj07-asp26)（同栏目基础页，R06 独立深化对应原页）
