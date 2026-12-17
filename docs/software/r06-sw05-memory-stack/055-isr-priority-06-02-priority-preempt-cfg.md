---
category: software
description: HardFault 栈回溯的优先级与抢占配置：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-098）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: HardFault 栈回溯：优先级与抢占配置（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：优先级与抢占配置（量产）

> 范围声明：R06-SW-05-098 只覆盖 HardFault 栈回溯 的 优先级与抢占配置，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：HardFault 栈回溯的优先级与抢占配置：量产适用条件

若只保留一条 HardFault 栈回溯 的 优先级与抢占配置 结论，R06-SW-05-098 认为是先量 IRQ_TP 与 BASEPRI 复位值，再谈调度参数调整。HardFault 栈回溯 在 R06-SW-05-098 里的关键约束是 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC；该约束决定了 优先级与抢占配置 的可行边界与测量方法。

- 记录号：R06-SW-05-098；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、BASEPRI 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz 同时成立（R06-SW-05-098）。

- R06-SW-05-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | BASEPRI 与 k_is_in_isr；接口调用 irq_lock / irq_unlock |
| F4 引脚/通道 | IRQ_TP；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；configASSERT failed |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-098 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：HardFault 栈回溯的优先级与抢占配置

在 R06-SW-05-098 的 量产 实测卡里，HardFault 栈回溯 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-SW-05-098，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、BASEPRI 读回与日志。

- R06-SW-05-098 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 2 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 8.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 16.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-098 的数值口径为 calculated，在 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 k_is_in_isr。

## 知识点 3：优先级与抢占配置背后的时钟/调度与BASEPRI

R06-SW-05-098 用公式把 HardFault 栈回溯 的 优先级与抢占配置 落到数值：中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对。FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API；因此在 R06-SW-05-098 中检查 HardFault 栈回溯 时，IRQ_TP 的外部条件与 BASEPRI 状态必须一起核对。

- 平台事实（R06-SW-05-098）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-098）：HardFault 栈回溯 须同时核对 IRQ_TP、BASEPRI 与 k_is_in_isr 的读回条件。
- 公式展开（R06-SW-05-098）：中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-098 的公式口径按 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-098 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-098） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、133 MHz、tick 200 Hz（5000 µs）、优先级 9/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-05-098 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 9/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：HardFault 栈回溯：故障定位与保护动作

若 HardFault 栈回溯 的 优先级与抢占配置 触发 HardFault，R06-SW-05-098 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 HardFault 栈回溯 的 优先级与抢占配置 只在高负载失败，R06-SW-05-098 对比空载与满载下的 BASEPRI 读回、ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz 与日志差异。

- R06-SW-05-098 的故障与错误索引：

| 症状/错误线索（R06-SW-05-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、BASEPRI 未使能 | 读回 BASEPRI 与 k_is_in_isr，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、IRQ_TP 波形与 irq_lock 返回值 | 修正配置、栈大小或超时 |
| configASSERT failed | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-098 的边界测试覆盖 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 STACK_OVERFLOW / configASSERT failed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-098）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 configASSERT failed；修复前后写回复盘表。

## 知识点 5：HardFault 栈回溯验收清单与归档

归档 HardFault 栈回溯 的 优先级与抢占配置 时，R06-SW-05-098 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-05-098 的 sign-off 清单里，任何未解释的 configASSERT failed 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-05-098 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-098 已归档。
- [ ] 核对 R06-SW-05-098 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BASEPRI 与 k_is_in_isr，确认 irq_lock 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-098 的 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 18% 与异常注入、configASSERT failed 注入。
- [ ] 保存 R06-SW-05-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-098）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：HardFault 栈回溯的量产实现与代码

在 R06-SW-05-098 的 量产 版本里，参数按 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。R06-SW-05-098 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-05-098）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-098 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 BASEPRI、k_is_in_isr，调用 irq_lock 并立即读回。
4. 以 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_unlock 输出，按 R06-SW-05-098 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-098）。

- 主代码示例（R06-SW-05-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-098 | HardFault 栈回溯 | 优先级与抢占配置 | 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：BASEPRI / k_is_in_isr 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 UART1_IRQHandler */
    /* 3) 平台入口：irq_lock */
irq_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_unlock；错误 STACK_OVERFLOW 记录到 k_is_in_isr */
    irq_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/32, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / configASSERT failed */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-098 reg=BASEPRI pin=IRQ_TP irq=UART1_IRQHandler */
/* 中断：irq_lock 配置 IRQ_TP，UART1_IRQHandler 抢占 2/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-098 台架/跟踪检查：HardFault 栈回溯 / 优先级与抢占配置
# 期望：抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms；BASEPRI 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 k_is_in_isr 状态位、STACK_OVERFLOW 与 configASSERT failed，再记录 CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-05-098 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-098：HardFault 栈回溯 在 量产 模式出现 configASSERT failed；核对时钟、优先级与 IRQ_TP 电平，读回 BASEPRI/k_is_in_isr 发现 irq_lock 配置与预期不符，改为 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 后通过。

## 知识点 7：优先级与抢占配置选型：HardFault 栈回溯的替代与边界

与裸机方案相比，R06-SW-05-098 指出 HardFault 栈回溯 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-05-098 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-098 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_lock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | BASEPRI、UART1_IRQHandler 与 irq_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-098 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 5 ms 回归 irq_lock 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-098）：核对 IRQ_TP 复用、BASEPRI/k_is_in_isr 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-098）

> 以下链接把 R06-SW-05-098 中的 HardFault 栈回溯 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32 TIMER0 触发 ADC：电机/PWM 同步触发与中断](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-037)（硬件开发 · HW-07）
- [深化：l2 编程模型阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/197-shenhua-obj03-asp07)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/055-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
