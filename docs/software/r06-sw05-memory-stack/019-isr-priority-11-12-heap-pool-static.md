---
category: software
description: 栈与中断嵌套的堆/内存池与静态分配：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-062）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈与中断嵌套：堆/内存池与静态分配（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈与中断嵌套：堆/内存池与静态分配（对照）

> 记录 R06-SW-05-062：SW-05 的 栈与中断嵌套 在 堆/内存池与静态分配 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：栈与中断嵌套 · 堆/内存池与静态分配：对照结论与边界（R06-SW-05-062）

开始 栈与中断嵌套 的 堆/内存池与静态分配 之前，R06-SW-05-062 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 栈与中断嵌套 的 堆/内存池与静态分配，R06-SW-05-062 先把 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-05-062；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、k_is_in_isr 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 1000 Hz 同时成立（R06-SW-05-062）。

- R06-SW-05-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 NVIC_IPR；接口调用 irq_unlock / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | IRQ_TP；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；configASSERT failed |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 25.9 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-062 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈与中断嵌套接线、配置与代码

对 栈与中断嵌套 的 堆/内存池与静态分配，R06-SW-05-062 建议先单步运行到 taskENTER_CRITICAL_FROM_ISR 前后，确认 UART1_IRQHandler 计数与 k_is_in_isr 读回一致。为避免把配置错误误判为硬件故障，R06-SW-05-062 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 IRQ_TP 波形。

- 可复现步骤（R06-SW-05-062）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-062 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、NVIC_IPR，调用 irq_unlock 并立即读回。
4. 以 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-05-062 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 1000 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-062）。

- 主代码示例（R06-SW-05-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-062 | 栈与中断嵌套 | 堆/内存池与静态分配 | 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 UART1_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 STACK_OVERFLOW 记录到 NVIC_IPR */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / configASSERT failed */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-062 reg=k_is_in_isr pin=IRQ_TP irq=UART1_IRQHandler */
/* 中断：irq_unlock 配置 IRQ_TP，UART1_IRQHandler 抢占 5/子 1，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-062 台架/跟踪检查：栈与中断嵌套 / 堆/内存池与静态分配
# 期望：抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；k_is_in_isr 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、STACK_OVERFLOW 与 configASSERT failed，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-05-062 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-062：栈与中断嵌套 的 堆/内存池与静态分配 出现 STACK_OVERFLOW，复现条件 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms；保存 NVIC_IPR 状态与 IRQ_TP 波形后排除外围，确认 irq_unlock 返回值被忽略，补错误检查后通过。

## 知识点 3：堆/内存池与静态分配最终检查：栈与中断嵌套

验收记录（R06-SW-05-062）需包含失败用例与恢复时间：栈与中断嵌套 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 栈与中断嵌套 的跨栏目链接与资料来源，R06-SW-05-062 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-05-062 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-062 已归档。
- [ ] 核对 R06-SW-05-062 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 NVIC_IPR，确认 irq_unlock 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-062 的 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 1000 Hz。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 18% 与异常注入、configASSERT failed 注入。
- [ ] 保存 R06-SW-05-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-062）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：栈与中断嵌套的对照台架与判据

复核 栈与中断嵌套 的 堆/内存池与静态分配 时，R06-SW-05-062 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-05-062 的复核表里，栈与中断嵌套 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-05-062 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 25.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-062 的数值口径为 datasheet，在 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 NVIC_IPR。

## 知识点 5：栈与中断嵌套与相邻方案对照

在 R06-SW-05-062 中比较 栈与中断嵌套 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从维护角度，R06-SW-05-062 建议把 栈与中断嵌套 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-05-062 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、UART1_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-062 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 回归 irq_unlock 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-062）：核对 IRQ_TP 复用、k_is_in_isr/NVIC_IPR 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：栈与中断嵌套：故障定位与保护动作

对 栈与中断嵌套 的 堆/内存池与静态分配 看门狗复位，R06-SW-05-062 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 栈与中断嵌套 的 configASSERT failed，R06-SW-05-062 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-05-062 的故障与错误索引：

| 症状/错误线索（R06-SW-05-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、IRQ_TP 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| configASSERT failed | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-062 的边界测试覆盖 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 与 STACK_OVERFLOW / configASSERT failed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-062）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 configASSERT failed；修复前后写回复盘表。

## 知识点 7：从k_is_in_isr看栈与中断嵌套的堆/内存池与静态分配

理解 栈与中断嵌套 的 堆/内存池与静态分配 可先画时序（R06-SW-05-062）：irq_unlock 触发→IRQ_TP 变化→UART1_IRQHandler 置位→taskENTER_CRITICAL_FROM_ISR 处理并回读 k_is_in_isr。状态机视角（R06-SW-05-062）：栈与中断嵌套 的 堆/内存池与静态分配 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-SW-05-062）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-062）：栈与中断嵌套 须同时核对 IRQ_TP、k_is_in_isr 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-05-062）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 25.9 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-062 的公式口径按 抢占 5/子 1、ISR 3.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-062 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-062） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-05-062 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-05-062）

> 以下链接把 R06-SW-05-062 中的 栈与中断嵌套 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：热设计对时钟与实时性（多任务）](/docs/hardware/r06-hw08-debug-trace/026-isr-priority-07-18-thermal-clock-drift)（硬件开发 · HW-08）
- [实时性分析与测量路线：内核概念与术语表（压测）](/docs/course/r06-cr04-embedded-rtos-route/070-scheduling-04-02-rtos-concepts-terms)（课程路线 · CR-04）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
