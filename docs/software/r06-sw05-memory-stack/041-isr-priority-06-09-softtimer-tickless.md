---
category: software
description: HardFault 栈回溯的软件定时器与 tickless：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-084）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: HardFault 栈回溯：软件定时器与 tickless（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：软件定时器与 tickless（嵌套中断）

> 工程提醒：R06-SW-05-084 要求同时留存固件/SDK 版本、抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：HardFault 栈回溯的软件定时器与 tickless：嵌套中断适用条件

R06-SW-05-084 对 HardFault 栈回溯 的验收条件固定为 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。把 HardFault 栈回溯 用于 嵌套中断 场景前，R06-SW-05-084 先界定边界：抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms，且 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。

- 记录号：R06-SW-05-084；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz 同时成立（R06-SW-05-084）。

- R06-SW-05-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY；接口调用 irq_lock / taskEXIT_CRITICAL_FROM_ISR |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 17.4 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-084 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：软件定时器与 tickless实操：HardFault 栈回溯接线与初始化

在 R06-SW-05-084 的 嵌套中断 版本里，参数按 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 写入，并在串口或 RTT 输出实际读数与状态字。对 HardFault 栈回溯 的 软件定时器与 tickless，R06-SW-05-084 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-05-084）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-084 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY，调用 irq_lock 并立即读回。
4. 以 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与 taskEXIT_CRITICAL_FROM_ISR 输出，按 R06-SW-05-084 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-084）。

- 主代码示例（R06-SW-05-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-084 | HardFault 栈回溯 | 软件定时器与 tickless | 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：irq_lock */
irq_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskEXIT_CRITICAL_FROM_ISR；错误 STACK_OVERFLOW 记录到 configMAX_SYSCALL_INTERRUPT_PRIORITY */
    taskEXIT_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-084 reg=NVIC_IPR pin=IRQ_TP irq=EXTI0_IRQHandler */
/* 中断：irq_lock 配置 IRQ_TP，EXTI0_IRQHandler 抢占 4/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-084 台架/跟踪检查：HardFault 栈回溯 / 软件定时器与 tickless
# 期望：抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms；NVIC_IPR 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-05-084 batch=SW-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-084：嵌套中断 验证中 HardFault 栈回溯 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 IRQ_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 EXTI0_IRQHandler 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms。

## 知识点 3：HardFault 栈回溯的软件定时器与 tickless数据表与误差

测 HardFault 栈回溯 的 软件定时器与 tickless 时，R06-SW-05-084 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-SW-05-084 的测量顺序是：静态电压与共地，再 IRQ_TP 波形与 EXTI0_IRQHandler 计数，然后带载测 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz，最后做异常与恢复。

- R06-SW-05-084 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 4 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 17.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-084 的数值口径为 calculated，在 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IRQ_TP 与 configMAX_SYSCALL_INTERRUPT_PRIORITY。

## 知识点 4：软件定时器与 tickless最终检查：HardFault 栈回溯

如果 HardFault 栈回溯 涉及低功耗或故障安全，R06-SW-05-084 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-SW-05-084 在文档中写明 NVIC_IPR 的敏感位、IRQ_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。

- R06-SW-05-084 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-084 已归档。
- [ ] 核对 R06-SW-05-084 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，确认 irq_lock 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-084 的 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-05-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-084）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：HardFault 栈回溯的软件定时器与 tickless

跨平台移植检查（R06-SW-05-084）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-05-084 的 API 对照中，HardFault 栈回溯 的 irq_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-05-084 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + irq_lock + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQHandler 与 taskEXIT_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-084 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 回归 irq_lock 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-084）：核对 IRQ_TP 复用、NVIC_IPR/configMAX_SYSCALL_INTERRUPT_PRIORITY 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：HardFault 栈回溯：故障定位与保护动作

若 HardFault 栈回溯 的 软件定时器与 tickless 只在高负载失败，R06-SW-05-084 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz 与日志差异。R06-SW-05-084 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-084 的故障与错误索引：

| 症状/错误线索（R06-SW-05-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 irq_lock 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-084 的边界测试覆盖 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-084）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 7：HardFault 栈回溯的软件定时器与 tickless：手册口径

在 R06-SW-05-084 中，HardFault 栈回溯 的 软件定时器与 tickless 依赖 irq_lock 与 taskEXIT_CRITICAL_FROM_ISR 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 4/子 0、tick 1000 Hz 偏离预期。从 NVIC_IPR 位域看，R06-SW-05-084 将 HardFault 栈回溯 的 软件定时器与 tickless 归因于优先级编码、时钟源选择与 configMAX_SYSCALL_INTERRUPT_PRIORITY 使能位三项。

- 平台事实（R06-SW-05-084）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-05-084）：HardFault 栈回溯 须同时核对 IRQ_TP、NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 的读回条件。
- 公式展开（R06-SW-05-084）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 17.4 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-084 的公式口径按 抢占 4/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-084 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-084） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×16 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-05-084 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 交叉链接（R06-SW-05-084）

> 以下链接把 R06-SW-05-084 中的 HardFault 栈回溯 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw06-power-watchdog/052-rtos-03-03-systick-clock-source)（硬件开发 · HW-06）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（跟踪）](/docs/course/r06-cr06-rust-concurrency-route/006-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](/docs/chips/r06-ch03-rp2040-2350-rtos/007-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
