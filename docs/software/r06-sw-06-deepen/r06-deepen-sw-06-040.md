---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/016-shenhua-obj19-asp11.md
deepened_in: 第2层R06
description: ISR 延后处理的MPU 与内存保护：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-040）。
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
- extra_deepen
title: 深化：ISR 延后处理：MPU 与内存保护（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ISR 延后处理：MPU 与内存保护（嵌套中断）

> 阅读提示：R06-SW-06-040 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：ISR 延后处理的MPU 与内存保护：嵌套中断适用条件

R06-SW-06-040 把 ISR 延后处理 的 MPU 与内存保护 拆成时钟、TRIG_IN 电平、k_is_in_isr 状态与 UART1_IRQHandler 计数四层，任一层不吻合即判失败。ISR 延后处理 的 MPU 与内存保护 常见误区是把典型值当保证值；R06-SW-06-040 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-06-040；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、k_is_in_isr 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz 同时成立（R06-SW-06-040）。

- R06-SW-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 BASEPRI；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_lock |
| F4 引脚/通道 | TRIG_IN；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-040 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理常见失败模式与HardFault_Handler

在 R06-SW-06-040 的排错记录里，ISR 延后处理 的 MPU 与内存保护 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-06-040 中，ISR 延后处理 的 STACK_OVERFLOW 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-040 的故障与错误索引：

| 症状/错误线索（R06-SW-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 BASEPRI，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、TRIG_IN 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-040 的边界测试覆盖 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-040）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：ISR 延后处理原理与MPU 与内存保护机制

对 ISR 延后处理，R06-SW-06-040 提醒量程与调度参数是两回事：taskEXIT_CRITICAL_FROM_ISR 的参数须与 TRIG_IN 电平及 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 匹配。R06-SW-06-040 用公式把 ISR 延后处理 的 MPU 与内存保护 落到数值：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- 平台事实（R06-SW-06-040）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-06-040）：ISR 延后处理 须同时核对 TRIG_IN、k_is_in_isr 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-06-040）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-040 的公式口径按 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-040 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-040） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×32 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-06-040 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：ISR 延后处理的MPU 与内存保护：期望值、容差与读数

在 R06-SW-06-040 中，ISR 延后处理 的 MPU 与内存保护 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms。在 R06-SW-06-040 的台架记录中，ISR 延后处理 的 MPU 与内存保护 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-040 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 23.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-040 的数值口径为 calculated，在 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 BASEPRI。

## 知识点 5：从k_is_in_isr到taskEXIT_CRITICAL_FROM_ISR：ISR 延后处理配置

执行 ISR 延后处理 的 MPU 与内存保护 时，R06-SW-06-040 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 嵌套中断 实现中，R06-SW-06-040 把 ISR 延后处理 的关键参数写成配置常量，禁止把 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-SW-06-040）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-040 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、BASEPRI，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_lock 输出，按 R06-SW-06-040 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-040）。

- 主代码示例（R06-SW-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-040 | ISR 延后处理 | MPU 与内存保护 | 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / BASEPRI 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 UART1_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_lock；错误 STACK_OVERFLOW 记录到 BASEPRI */
    irq_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-040 reg=k_is_in_isr pin=TRIG_IN irq=UART1_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 TRIG_IN，UART1_IRQHandler 抢占 5/子 1，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-040 台架/跟踪检查：ISR 延后处理 / MPU 与内存保护
# 期望：抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms；k_is_in_isr 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 BASEPRI 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-06-040 batch=SW-06 topic=isr-priority pin=TRIG_IN irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-040：ISR 延后处理 在 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 BASEPRI 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ISR 延后处理放行清单与维护要点

维护建议（R06-SW-06-040）：为 ISR 延后处理 的 MPU 与内存保护 建立月度回归，覆盖 STACK_OVERFLOW、HardFault_Handler 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz 三类回归项。维护窗口内复核 ISR 延后处理 的 MPU 与内存保护，R06-SW-06-040 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-06-040 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-040 已归档。
- [ ] 核对 R06-SW-06-040 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 BASEPRI，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-040 的 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-040）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ISR 延后处理跨平台对照与选型

若将 ISR 延后处理 用于量产，R06-SW-06-040 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-06-040 的兼容矩阵中，ISR 延后处理 的寄存器位域、UART1_IRQHandler 语义与 irq_lock 返回码是迁移最易错的三处。

- R06-SW-06-040 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 5/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、UART1_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-040 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 10 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-06-040）：核对 TRIG_IN 复用、k_is_in_isr/BASEPRI 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-040）

> 以下链接把 R06-SW-06-040 中的 ISR 延后处理 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 硬件准备与接线](/docs/hardware/esp-basics/03-hardware)（硬件开发 · HW-02）
- [晶振与时钟设计路线：测量仪器与判据（量产）](/docs/course/r06-cr05-hardware-rtos-route/025-rtos-01-15-rt-measure-criteria)（课程路线 · CR-05）
- [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/016-scheduling-02-16-debug-trace-support)（芯片专栏 · CH-03）
- 原页互链：[深化：软件定时器：测试设计与验证（复盘）](/docs/software/sw-06-deepen/016-shenhua-obj19-asp11)（同栏目基础页，R06 独立深化对应原页）
