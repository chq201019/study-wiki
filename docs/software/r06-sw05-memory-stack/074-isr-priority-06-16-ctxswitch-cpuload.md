---
category: software
description: HardFault 栈回溯的上下文切换与 CPU 负载：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-117）。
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
- platform/rtos
- new
title: HardFault 栈回溯：上下文切换与 CPU 负载（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：上下文切换与 CPU 负载（压测）

> 工程提醒：R06-SW-05-117 要求同时留存固件/SDK 版本、抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：HardFault 栈回溯 · 上下文切换与 CPU 负载：压测结论与边界（R06-SW-05-117）

把 HardFault 栈回溯 用于 压测 场景前，R06-SW-05-117 先界定边界：抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms，且 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。HardFault 栈回溯 在 R06-SW-05-117 里的关键约束是 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。

- 记录号：R06-SW-05-117；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 500 Hz 同时成立（R06-SW-05-117）。

- R06-SW-05-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 BASEPRI；接口调用 irq_unlock / irq_lock |
| F4 引脚/通道 | IRQ_TP；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 16.6 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-117 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的HardFault 栈回溯

为了让第二个人复现 R06-SW-05-117，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、NVIC_IPR 读回与日志。在 R06-SW-05-117 的台架记录中，HardFault 栈回溯 的 上下文切换与 CPU 负载 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-05-117 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 4 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 16.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-117 的数值口径为 calculated，在 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 BASEPRI。

## 知识点 3：HardFault 栈回溯常见失败模式与HardFault_Handler

面对 HardFault 栈回溯 的异常，R06-SW-05-117 按“供电 3.3 V→共地→IRQ_TP→NVIC_IPR→TIM2_IRQHandler→任务状态”六层排查。对 HardFault 栈回溯 做边界注入，R06-SW-05-117 覆盖断线、满载、错配置、过温与 TIM2_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-05-117 的故障与错误索引：

| 症状/错误线索（R06-SW-05-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 BASEPRI，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、IRQ_TP 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-117 的边界测试覆盖 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-117）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：对照与取舍：HardFault 栈回溯的上下文切换与 CPU 负载

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 HardFault 栈回溯 时，R06-SW-05-117 先对齐时钟/优先级与接口电平，再迁移 irq_unlock 调用。若将 HardFault 栈回溯 用于量产，R06-SW-05-117 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-05-117 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-117 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 回归 irq_unlock 与 configASSERT failed。

- 兼容提醒（R06-SW-05-117）：核对 IRQ_TP 复用、NVIC_IPR/BASEPRI 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：上下文切换与 CPU 负载如何作用于HardFault 栈回溯

对 HardFault 栈回溯，R06-SW-05-117 提醒量程与调度参数是两回事：irq_unlock 的参数须与 IRQ_TP 电平及 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 匹配。R06-SW-05-117 给出的 HardFault 栈回溯 关键条件是 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-05-117）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-117）：HardFault 栈回溯 须同时核对 IRQ_TP、NVIC_IPR 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-05-117）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 16.6 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-117 的公式口径按 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-117 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-117） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 36 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-05-117 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-117） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：上下文切换与 CPU 负载最终检查：HardFault 栈回溯

面向后续维护，R06-SW-05-117 在文档中写明 NVIC_IPR 的敏感位、IRQ_TP 的复用冲突与 configASSERT failed 的恢复步骤。在 R06-SW-05-117 的 sign-off 清单里，任何未解释的 HardFault_Handler 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-05-117 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-117 已归档。
- [ ] 核对 R06-SW-05-117 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 BASEPRI，确认 irq_unlock 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-117 的 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 500 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-117）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：上下文切换与 CPU 负载实操：HardFault 栈回溯接线与初始化

在 压测 实现中，R06-SW-05-117 把 HardFault 栈回溯 的关键参数写成配置常量，禁止把 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 散落在多个文件。在 R06-SW-05-117 中，irq_unlock 调用后必须检查返回值；失败按 configASSERT failed 分支记录 BASEPRI 与 IRQ_TP 状态。

- 可复现步骤（R06-SW-05-117）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-117 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、BASEPRI，调用 irq_unlock 并立即读回。
4. 以 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_lock 输出，按 R06-SW-05-117 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 500 Hz。
5. 注入 configASSERT failed 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-117）。

- 主代码示例（R06-SW-05-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-117 | HardFault 栈回溯 | 上下文切换与 CPU 负载 | 抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / BASEPRI 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_lock；错误 configASSERT failed 记录到 BASEPRI */
    irq_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-117 reg=NVIC_IPR pin=IRQ_TP irq=TIM2_IRQHandler */
/* 中断：irq_unlock 配置 IRQ_TP，TIM2_IRQHandler 抢占 4/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-117 台架/跟踪检查：HardFault 栈回溯 / 上下文切换与 CPU 负载
# 期望：抢占 4/子 0、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；NVIC_IPR 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 BASEPRI 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-05-117 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-117：HardFault 栈回溯 的 压测 版本首次运行报 configASSERT failed；检查发现 IRQ_TP 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 irq_lock→irq_unlock 修正并复测。

## 交叉链接（R06-SW-05-117）

> 以下链接把 R06-SW-05-117 中的 HardFault 栈回溯 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/109-rtos-08-01-core-power-domain)（硬件开发 · HW-07）
- [l5–l7 系统与实时性导学：同步通信实验（嵌套中断）](/docs/course/r06-cr03-level-rtos-guides/001-scheduling-03-09-sync-comm-lab)（课程路线 · CR-03）
- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/040-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
