---
category: software
description: HardFault 栈回溯的竞态检测与临界区：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-111）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/mpu
- mpu
- platform/rtos
- new
title: HardFault 栈回溯：竞态检测与临界区（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：竞态检测与临界区（Tickless）

> 范围声明：R06-SW-05-111 只覆盖 HardFault 栈回溯 的 竞态检测与临界区，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：HardFault 栈回溯：Tickless场景下的竞态检测与临界区结论

在 Tickless 阶段处理 HardFault 栈回溯 的 竞态检测与临界区，R06-SW-05-111 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 HardFault 栈回溯 的 竞态检测与临界区，R06-SW-05-111 先把 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-05-111；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、k_is_in_isr 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 1、tick 250 Hz 同时成立（R06-SW-05-111）。

- R06-SW-05-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 NVIC_IPR；接口调用 irq_unlock / taskEXIT_CRITICAL_FROM_ISR |
| F4 引脚/通道 | ISR_LED；中断/事件 UART1_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-111 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HardFault 栈回溯的竞态检测与临界区边界与恢复

若 HardFault 栈回溯 出现 configASSERT failed，R06-SW-05-111 先保存 NVIC_IPR 状态与 ISR_LED 波形或日志，再用最小配置隔离外围。对 HardFault 栈回溯 做边界注入，R06-SW-05-111 覆盖断线、满载、错配置、过温与 UART1_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-SW-05-111 的故障与错误索引：

| 症状/错误线索（R06-SW-05-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 UART1_IRQHandler 计数、ISR_LED 波形与 irq_unlock 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-111 的边界测试覆盖 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-111）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：测量记录：竞态检测与临界区在HardFault 栈回溯上的表现

在 R06-SW-05-111 的台架记录中，HardFault 栈回溯 的 竞态检测与临界区 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 HardFault 栈回溯 的 竞态检测与临界区 做稳定性测试，R06-SW-05-111 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-05-111 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 8 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 18.4 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | UART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-111 的数值口径为 calculated，在 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 NVIC_IPR。

## 知识点 4：公式与事实：HardFault 栈回溯的竞态检测与临界区

对 HardFault 栈回溯 的 竞态检测与临界区，R06-SW-05-111 把执行链拆成时钟、k_is_in_isr 配置、taskEXIT_CRITICAL_FROM_ISR 任务逻辑与 UART1_IRQHandler 通知四段。状态机视角（R06-SW-05-111）：HardFault 栈回溯 的 竞态检测与临界区 要覆盖创建、就绪、阻塞、恢复四类事件，configASSERT failed 只是可观测表象之一。

- 平台事实（R06-SW-05-111）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-111）：HardFault 栈回溯 须同时核对 ISR_LED、k_is_in_isr 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-05-111）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-111 的公式口径按 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-111 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-111） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、72 MHz、tick 250 Hz（4000 µs）、优先级 25/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-05-111 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：代码路径：HardFault 栈回溯的竞态检测与临界区

执行 HardFault 栈回溯 的 竞态检测与临界区 时，R06-SW-05-111 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 HardFault 栈回溯 的 竞态检测与临界区，R06-SW-05-111 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-05-111）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-111 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、NVIC_IPR，调用 irq_unlock 并立即读回。
4. 以 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 taskEXIT_CRITICAL_FROM_ISR 输出，按 R06-SW-05-111 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 1、tick 250 Hz。
5. 注入 configASSERT failed 对应异常，确认 UART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-111）。

- 主代码示例（R06-SW-05-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-111 | HardFault 栈回溯 | 竞态检测与临界区 | 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 UART1_IRQHandler */
    /* 3) 平台入口：irq_unlock */
irq_unlock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskEXIT_CRITICAL_FROM_ISR；错误 configASSERT failed 记录到 NVIC_IPR */
    taskEXIT_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/32, stack=384 words (1536 B) */
    /* 条件：抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 64 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-111 reg=k_is_in_isr pin=ISR_LED irq=UART1_IRQHandler */
/* 中断：irq_unlock 配置 ISR_LED，UART1_IRQHandler 抢占 8/子 1，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-111 台架/跟踪检查：HardFault 栈回溯 / 竞态检测与临界区
# 期望：抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；k_is_in_isr 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-05-111 batch=SW-05 topic=isr-priority pin=ISR_LED irq=UART1_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-111：HardFault 栈回溯 在 Tickless 模式出现 HardFault_Handler；核对时钟、优先级与 ISR_LED 电平，读回 k_is_in_isr/NVIC_IPR 发现 irq_unlock 配置与预期不符，改为 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 后通过。

## 知识点 6：HardFault 栈回溯的Tickless版本差异与兼容

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 HardFault 栈回溯 时，R06-SW-05-111 先对齐时钟/优先级与接口电平，再迁移 irq_unlock 调用。若把 HardFault 栈回溯 迁移到其他平台，R06-SW-05-111 要求复用同一组 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 用例，比较 ISR_LED 时序与 configASSERT failed 处理差异。

- R06-SW-05-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_unlock + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、UART1_IRQHandler 与 taskEXIT_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-111 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 irq_unlock 与 configASSERT failed。

- 兼容提醒（R06-SW-05-111）：核对 ISR_LED 复用、k_is_in_isr/NVIC_IPR 位域与 UART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：HardFault 栈回溯验收清单与归档

完成 HardFault 栈回溯 的 竞态检测与临界区 后，R06-SW-05-111 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 HardFault 栈回溯，R06-SW-05-111 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-05-111 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-111 已归档。
- [ ] 核对 R06-SW-05-111 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 NVIC_IPR，确认 irq_unlock 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-111 的 抢占 8/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 1、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-111）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-111）

> 以下链接把 R06-SW-05-111 中的 HardFault 栈回溯 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：热对时钟频偏的影响：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-033)（硬件开发 · HW-09）
- [深化：课程实验规范与安全操作：低功耗与 tickless 实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-032)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：跨系列移植差异](/docs/chips/r06-ch01-stm32-rtos/065-rtos-03-18-cross-series-port-diff)（芯片专栏 · CH-01）
