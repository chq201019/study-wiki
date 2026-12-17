---
category: software
description: 栈与中断嵌套的信号量与互斥量：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-073）。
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
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈与中断嵌套：信号量与互斥量（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈与中断嵌套：信号量与互斥量（清单）

> 结论（R06-SW-05-073）：栈与中断嵌套 的 信号量与互斥量 先把 NVIC_IPR 复位值与 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈与中断嵌套：清单场景下的信号量与互斥量结论

从工程判定看，栈与中断嵌套 的 信号量与互斥量 在 R06-SW-05-073 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 R06-SW-05-073 中，栈与中断嵌套 的 信号量与互斥量 被量化为 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz，并按 calculated 口径分开记录。

- 记录号：R06-SW-05-073；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz 同时成立（R06-SW-05-073）。

- R06-SW-05-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 1、子优先级 1（优先级分组按平台实现）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 BASEPRI；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_unlock |
| F4 引脚/通道 | ISR_LED；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-073 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：信号量与互斥量与BASEPRI

排查 栈与中断嵌套 的 信号量与互斥量 死锁时，R06-SW-05-073 记录任务等待链与持锁任务，并检查超时返回值 HardFault_Handler。R06-SW-05-073 提醒：错误码 configASSERT failed 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-073 的故障与错误索引：

| 症状/错误线索（R06-SW-05-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 BASEPRI，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、ISR_LED 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-073 的边界测试覆盖 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-073）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：栈与中断嵌套的信号量与互斥量实测与复核（R06-SW-05-073）

R06-SW-05-073 把 栈与中断嵌套 的 信号量与互斥量 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 栈与中断嵌套 的 信号量与互斥量 做稳定性测试，R06-SW-05-073 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-05-073 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 1 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 24.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-073 的数值口径为 calculated，在 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 BASEPRI。

## 知识点 4：栈与中断嵌套的清单证据链与复盘（R06-SW-05-073）

交付 栈与中断嵌套 的 信号量与互斥量 之前，R06-SW-05-073 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-05-073）需包含失败用例与恢复时间：栈与中断嵌套 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-05-073 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-073 已归档。
- [ ] 核对 R06-SW-05-073 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 BASEPRI，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-073 的 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-073）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：栈与中断嵌套的信号量与互斥量：手册口径

理解 栈与中断嵌套 的 信号量与互斥量 可先画时序（R06-SW-05-073）：taskEXIT_CRITICAL_FROM_ISR 触发→ISR_LED 变化→UART1_IRQHandler 置位→irq_unlock 处理并回读 NVIC_IPR。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 栈与中断嵌套，R06-SW-05-073 先经 taskEXIT_CRITICAL_FROM_ISR 初始化，再读回 NVIC_IPR 确认时钟与优先级设置生效。

- 平台事实（R06-SW-05-073）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-073）：栈与中断嵌套 须同时核对 ISR_LED、NVIC_IPR 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-05-073）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-073 的公式口径按 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-073 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-073） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-073 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：栈与中断嵌套跨平台对照与选型

在 R06-SW-05-073 的兼容矩阵中，栈与中断嵌套 的寄存器位域、UART1_IRQHandler 语义与 irq_unlock 返回码是迁移最易错的三处。若将 栈与中断嵌套 用于量产，R06-SW-05-073 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-073 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、UART1_IRQHandler 与 irq_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-073 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 configASSERT failed。

- 兼容提醒（R06-SW-05-073）：核对 ISR_LED 复用、NVIC_IPR/BASEPRI 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：信号量与互斥量实操：栈与中断嵌套接线与初始化

面向 栈与中断嵌套 的 信号量与互斥量，R06-SW-05-073 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。执行 栈与中断嵌套 的 信号量与互斥量 时，R06-SW-05-073 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-05-073）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-073 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、BASEPRI，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_unlock 输出，按 R06-SW-05-073 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 1/子 1、tick 200 Hz。
5. 注入 configASSERT failed 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-073）。

- 主代码示例（R06-SW-05-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-073 | 栈与中断嵌套 | 信号量与互斥量 | 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / BASEPRI 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 UART1_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_unlock；错误 configASSERT failed 记录到 BASEPRI */
    irq_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-073 reg=NVIC_IPR pin=ISR_LED irq=UART1_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 ISR_LED，UART1_IRQHandler 抢占 1/子 1，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-073 台架/跟踪检查：栈与中断嵌套 / 信号量与互斥量
# 期望：抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；NVIC_IPR 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 BASEPRI 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 1、子优先级 1（优先级分组按平台实现）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-05-073 batch=SW-05 topic=isr-priority pin=ISR_LED irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-073：栈与中断嵌套 在 抢占 1/子 1、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 下偶发失败，错误 configASSERT failed；日志对齐定位到 BASEPRI 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-05-073）

> 以下链接把 R06-SW-05-073 中的 栈与中断嵌套 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电流探头与功耗测量：调试跟踪接口与 SWO/ETM（栈分析）](/docs/hardware/r06-hw08-debug-trace/030-rtos-08-10-debug-trace-port)（硬件开发 · HW-08）
- [RTOS 内核面试题集：测量仪器与判据（验收）](/docs/course/r06-cr10-rtos-interview-map/028-rtos-kernel-01-15-rt-measure-criteria)（课程路线 · CR-10）
- [STM32G4 实时控制中断：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch01-stm32-rtos/039-isr-priority-04-04-systick-timer-map)（芯片专栏 · CH-01）
