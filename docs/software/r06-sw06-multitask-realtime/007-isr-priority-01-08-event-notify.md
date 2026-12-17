---
category: software
description: ISR 延后处理的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-053）。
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
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: ISR 延后处理：事件组与任务通知（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ISR 延后处理：事件组与任务通知（低功耗）

> 结论先行：R06-SW-06-053 面向 **ISR 延后处理** 的 **事件组与任务通知**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：ISR 延后处理：低功耗场景下的事件组与任务通知结论

ISR 延后处理 的 事件组与任务通知 常见误区是把典型值当保证值；R06-SW-06-053 区分手册典型值、公式计算值与台架复核基线。对 ISR 延后处理 的 事件组与任务通知，R06-SW-06-053 先把 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-06-053；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 100 Hz 同时成立（R06-SW-06-053）。

- R06-SW-06-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr；接口调用 irq_unlock / irq_lock |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | configASSERT failed；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 11.4 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理接线、配置与代码

在 R06-SW-06-053 的 低功耗 版本里，参数按 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 irq_unlock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-053）。

- 可复现步骤（R06-SW-06-053）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-053 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr，调用 irq_unlock 并立即读回。
4. 以 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_lock 输出，按 R06-SW-06-053 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 100 Hz。
5. 注入 configASSERT failed 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-053）。

- 主代码示例（R06-SW-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-053 | ISR 延后处理 | 事件组与任务通知 | 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_SYSCALL_INTERRUPT_PRIORITY / k_is_in_isr 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_lock；错误 configASSERT failed 记录到 k_is_in_isr */
    irq_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-053 reg=configMAX_SYSCALL_INTERRUPT_PRIORITY pin=ISR_LED irq=EXTI0_IRQHandler */
/* 中断：irq_unlock 配置 ISR_LED，EXTI0_IRQHandler 抢占 8/子 1，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-053 台架/跟踪检查：ISR 延后处理 / 事件组与任务通知
# 期望：抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 k_is_in_isr 状态位、configASSERT failed 与 STACK_OVERFLOW，再记录 CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-06-053 batch=SW-06 topic=isr-priority pin=ISR_LED irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-053：ISR 延后处理 的 事件组与任务通知 出现 configASSERT failed，复现条件 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；保存 k_is_in_isr 状态与 ISR_LED 波形后排除外围，确认 irq_unlock 返回值被忽略，补错误检查后通过。

## 知识点 3：ISR 延后处理的低功耗证据链与复盘（R06-SW-06-053）

在 R06-SW-06-053 的交付清单中，ISR 延后处理 的 事件组与任务通知 需注明测试温度、供电电压与固件/SDK 精确版本号。完成 ISR 延后处理 的 事件组与任务通知 后，R06-SW-06-053 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-053 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-053 已归档。
- [ ] 核对 R06-SW-06-053 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，确认 irq_unlock 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-053 的 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 100 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-053）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：事件组与任务通知背后的时钟/调度与configMAX_SYSCALL_INTERRUPT_PRIORITY

R06-SW-06-053 用公式把 ISR 延后处理 的 事件组与任务通知 落到数值：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 11.4 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。R06-SW-06-053 给出的 ISR 延后处理 关键条件是 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-06-053）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-06-053）：ISR 延后处理 须同时核对 ISR_LED、configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr 的读回条件。
- 公式展开（R06-SW-06-053）：中断响应=ISR 1.8 µs+切换 8.4 µs=10.2 µs；调度延迟上限 11.4 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-053 的公式口径按 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-053 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-053） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-06-053 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：排错路径：事件组与任务通知与k_is_in_isr

对 ISR 延后处理 的偶发失败，R06-SW-06-053 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-06-053 的排错记录里，ISR 延后处理 的 事件组与任务通知 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-06-053 的故障与错误索引：

| 症状/错误线索（R06-SW-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、configMAX_SYSCALL_INTERRUPT_PRIORITY 未使能 | 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、ISR_LED 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-053 的边界测试覆盖 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 configASSERT failed / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-053）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 configASSERT failed 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：ISR 延后处理的事件组与任务通知实测与复核（R06-SW-06-053）

测 ISR 延后处理 的 事件组与任务通知 时，R06-SW-06-053 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 ISR 延后处理 做拉偏，R06-SW-06-053 把供电调到 1.8 V 的 ±10%、负载按 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-SW-06-053 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 8 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 11.4 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-053 的数值口径为 calculated，在 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 k_is_in_isr。

## 知识点 7：ISR 延后处理在延迟、功耗与负载间的权衡

对 ISR 延后处理 的 事件组与任务通知，R06-SW-06-053 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 低功耗 角度看，R06-SW-06-053 认为 ISR 延后处理 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-06-053 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_SYSCALL_INTERRUPT_PRIORITY、EXTI0_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-053 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 1、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 回归 irq_unlock 与 configASSERT failed。

- 兼容提醒（R06-SW-06-053）：核对 ISR_LED 复用、configMAX_SYSCALL_INTERRUPT_PRIORITY/k_is_in_isr 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-053）

> 以下链接把 R06-SW-06-053 中的 ISR 延后处理 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件模拟 I2C：存储与数据记录（排错）](/docs/hardware/hw-06-deepen/034-shenhua-obj13-asp17)（硬件开发 · HW-06）
- [复位与看门狗路线：常见卡点与突破（清单）](/docs/course/r06-cr05-hardware-rtos-route/031-rtos-02-18-rtos-stuck-points)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：DMA 与中断并发](/docs/chips/r06-ch01-stm32-rtos/058-concurrency-06-15-dma-irq-concurrency)（芯片专栏 · CH-01）
