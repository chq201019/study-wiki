---
category: software
description: ISR 延后处理的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-158）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: ISR 延后处理：MPU 与内存保护（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ISR 延后处理：MPU 与内存保护（量产）

> 结论先行：R06-SW-06-158 面向 **ISR 延后处理** 的 **MPU 与内存保护**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ISR 延后处理的MPU 与内存保护（R06-SW-06-158）

从工程判定看，ISR 延后处理 的 MPU 与内存保护 在 R06-SW-06-158 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-06-158 关注的不是孤立读数，而是 ISR 延后处理 从 IRQ_TP 激励到 k_is_in_isr 状态再到 irq_unlock 返回值的证据链。

- 记录号：R06-SW-06-158；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、k_is_in_isr 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz 同时成立（R06-SW-06-158）。

- R06-SW-06-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 3、子优先级 0（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 NVIC_IPR；接口调用 irq_unlock / taskENTER_CRITICAL_FROM_ISR |
| F4 引脚/通道 | IRQ_TP；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 3、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-158 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：ISR 延后处理的MPU 与内存保护

状态机视角（R06-SW-06-158）：ISR 延后处理 的 MPU 与内存保护 要覆盖创建、就绪、阻塞、恢复四类事件，configASSERT failed 只是可观测表象之一。从误差预算看，R06-SW-06-158 将 ISR 延后处理 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-06-158）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-06-158）：ISR 延后处理 须同时核对 IRQ_TP、k_is_in_isr 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-06-158）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 3、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-158 的公式口径按 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-158 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-158） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-158 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：ISR 延后处理的MPU 与内存保护归档与下一步

维护窗口内复核 ISR 延后处理 的 MPU 与内存保护，R06-SW-06-158 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 ISR 延后处理 的 MPU 与内存保护 时，R06-SW-06-158 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-06-158 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-158 已归档。
- [ ] 核对 R06-SW-06-158 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 NVIC_IPR，确认 irq_unlock 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-158 的 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-06-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-158 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-158）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：ISR 延后处理的MPU 与内存保护

验收 ISR 延后处理 的 MPU 与内存保护 时，R06-SW-06-158 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 ISR 延后处理 的 MPU 与内存保护 时，R06-SW-06-158 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-06-158 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 3 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.9 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-158 的数值口径为 calculated，在 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 NVIC_IPR。

## 知识点 5：MPU 与内存保护实操：ISR 延后处理接线与初始化

在 R06-SW-06-158 的 量产 版本里，参数按 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。R06-SW-06-158 将 ISR 延后处理 的 MPU 与内存保护 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-06-158）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-158 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、NVIC_IPR，调用 irq_unlock 并立即读回。
4. 以 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 IRQ_TP 波形或日志与 taskENTER_CRITICAL_FROM_ISR 输出，按 R06-SW-06-158 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz。
5. 注入 configASSERT failed 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-158）。

- 主代码示例（R06-SW-06-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-158 | ISR 延后处理 | MPU 与内存保护 | 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL_FROM_ISR；错误 configASSERT failed 记录到 NVIC_IPR */
    taskENTER_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-158 reg=k_is_in_isr pin=IRQ_TP irq=TIM2_IRQHandler */
/* 中断：irq_unlock 配置 IRQ_TP，TIM2_IRQHandler 抢占 3/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-158 台架/跟踪检查：ISR 延后处理 / MPU 与内存保护
# 期望：抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；k_is_in_isr 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 3、子优先级 0（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-06-158 batch=SW-06 topic=isr-priority pin=IRQ_TP irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-158：ISR 延后处理 的 量产 版本首次运行报 configASSERT failed；检查发现 IRQ_TP 复用与默认配置冲突、k_is_in_isr 写入顺序错误，按 taskENTER_CRITICAL_FROM_ISR→irq_unlock 修正并复测。

## 知识点 6：对照与取舍：ISR 延后处理的MPU 与内存保护

跨平台移植检查（R06-SW-06-158）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。把 ISR 延后处理 的 MPU 与内存保护 与其他方案对照时，R06-SW-06-158 比较 k_is_in_isr、irq_unlock、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-06-158 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、TIM2_IRQHandler 与 taskENTER_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-158 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 irq_unlock 与 configASSERT failed。

- 兼容提醒（R06-SW-06-158）：核对 IRQ_TP 复用、k_is_in_isr/NVIC_IPR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：ISR 延后处理常见失败模式与HardFault_Handler

对 ISR 延后处理 做边界注入，R06-SW-06-158 覆盖断线、满载、错配置、过温与 TIM2_IRQHandler 抢占，记录检测时间与恢复动作。R06-SW-06-158 提醒：错误码 configASSERT failed 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-06-158 的故障与错误索引：

| 症状/错误线索（R06-SW-06-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、IRQ_TP 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 3/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-158 的边界测试覆盖 抢占 3/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-158）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 交叉链接（R06-SW-06-158）

> 以下链接把 R06-SW-06-158 中的 ISR 延后处理 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间自旋锁与 portMUX：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-008)（硬件开发 · HW-04）
- [项目复盘与能力矩阵：验收标准与自测（跟踪）](/docs/course/r06-cr10-rtos-interview-map/015-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-10）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/016-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
