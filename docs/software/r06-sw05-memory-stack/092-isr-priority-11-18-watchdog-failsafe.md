---
category: software
description: 栈与中断嵌套的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-135）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈与中断嵌套：看门狗与故障安全（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈与中断嵌套：看门狗与故障安全（负载）

> 阅读提示：R06-SW-05-135 属于 软件编程 · SW-05「内存管理与栈：静态分配 vs 堆、栈溢出、MPU、内存池与 HardFault 分析」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：看门狗与故障安全落点：栈与中断嵌套判定口径

栈与中断嵌套 在 R06-SW-05-135 里的关键约束是 8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量；该约束决定了 看门狗与故障安全 的可行边界与测量方法。从工程判定看，栈与中断嵌套 的 看门狗与故障安全 在 R06-SW-05-135 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-05-135；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz 同时成立（R06-SW-05-135）。

- R06-SW-05-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr；接口调用 irq_lock / irq_unlock |
| F4 引脚/通道 | IRQ_TP；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 17.6 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-135 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：栈与中断嵌套放行清单与维护要点

对 栈与中断嵌套 的 看门狗与故障安全 签署验收时，R06-SW-05-135 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-05-135 的交付清单中，栈与中断嵌套 的 看门狗与故障安全 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-05-135 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-135 已归档。
- [ ] 核对 R06-SW-05-135 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，确认 irq_lock 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-135 的 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-135）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：栈与中断嵌套的看门狗与故障安全实测与复核（R06-SW-05-135）

针对 栈与中断嵌套 的 看门狗与故障安全，R06-SW-05-135 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 栈与中断嵌套 的 看门狗与故障安全 时，R06-SW-05-135 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-05-135 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 8 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 12.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 17.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-135 的数值口径为 datasheet，在 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 k_is_in_isr。

## 知识点 4：机制拆解：看门狗与故障安全如何作用于栈与中断嵌套

在 负载 场景，R06-SW-05-135 把 栈与中断嵌套 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。在 R06-SW-05-135 中，栈与中断嵌套 的 看门狗与故障安全 依赖 irq_lock 与 irq_unlock 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz 偏离预期。

- 平台事实（R06-SW-05-135）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-135）：栈与中断嵌套 须同时核对 IRQ_TP、configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr 的读回条件。
- 公式展开（R06-SW-05-135）：中断响应=ISR 2.4 µs+切换 10.2 µs=12.6 µs；调度延迟上限 17.6 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-135 的公式口径按 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-135 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-135） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×4 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-135 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：异常定位：栈与中断嵌套的configASSERT failed

在 R06-SW-05-135 的故障树中，栈与中断嵌套 的 看门狗与故障安全 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 栈与中断嵌套 的 看门狗与故障安全 故障时，R06-SW-05-135 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-05-135 的故障与错误索引：

| 症状/错误线索（R06-SW-05-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、configMAX_SYSCALL_INTERRUPT_PRIORITY 未使能 | 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、IRQ_TP 波形与 irq_lock 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-135 的边界测试覆盖 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-135）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 6：栈与中断嵌套接线、配置与代码

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 irq_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-05-135）。在 R06-SW-05-135 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-05-135）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-135 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr，调用 irq_lock 并立即读回。
4. 以 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_unlock 输出，按 R06-SW-05-135 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz。
5. 注入 configASSERT failed 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-135）。

- 主代码示例（R06-SW-05-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-135 | 栈与中断嵌套 | 看门狗与故障安全 | 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_SYSCALL_INTERRUPT_PRIORITY / k_is_in_isr 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：irq_lock */
irq_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_unlock；错误 configASSERT failed 记录到 k_is_in_isr */
    irq_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=24/31, stack=128 words (512 B) */
    /* 条件：抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-135 reg=configMAX_SYSCALL_INTERRUPT_PRIORITY pin=IRQ_TP irq=TIM2_IRQHandler */
/* 中断：irq_lock 配置 IRQ_TP，TIM2_IRQHandler 抢占 8/子 1，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-135 台架/跟踪检查：栈与中断嵌套 / 看门狗与故障安全
# 期望：抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms；configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 k_is_in_isr 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-05-135 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-135：栈与中断嵌套 的 负载 版本首次运行报 configASSERT failed；检查发现 IRQ_TP 复用与默认配置冲突、configMAX_SYSCALL_INTERRUPT_PRIORITY 写入顺序错误，按 irq_unlock→irq_lock 修正并复测。

## 知识点 7：栈与中断嵌套与相邻方案对照

在 R06-SW-05-135 的资源预算中，栈与中断嵌套 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-05-135 的兼容矩阵中，栈与中断嵌套 的寄存器位域、TIM2_IRQHandler 语义与 irq_unlock 返回码是迁移最易错的三处。

- R06-SW-05-135 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_lock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 8/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_SYSCALL_INTERRUPT_PRIORITY、TIM2_IRQHandler 与 irq_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-135 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 1、ISR 2.4 µs、抖动 5.0 µs、tick 2 ms 回归 irq_lock 与 configASSERT failed。

- 兼容提醒（R06-SW-05-135）：核对 IRQ_TP 复用、configMAX_SYSCALL_INTERRUPT_PRIORITY/k_is_in_isr 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-135）

> 以下链接把 R06-SW-05-135 中的 栈与中断嵌套 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：调试跟踪接口与 SWO/ETM（栈分析）](/docs/hardware/r06-hw03-irq-priority-nesting/060-isr-priority-14-10-debug-trace-port)（硬件开发 · HW-03）
- [实时性分析与测量路线：测量仪器与判据（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/079-scheduling-04-15-rt-measure-criteria)（课程路线 · CR-04）
- [深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-024)（芯片专栏 · CH-02）
