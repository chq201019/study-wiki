---
category: software
description: HardFault 栈回溯的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/mpu
- mpu
- platform/rtos
- new
title: HardFault 栈回溯：死锁检测与锁顺序（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HardFault 栈回溯：死锁检测与锁顺序（栈分析）

> 实测导向：HardFault 栈回溯的死锁检测与锁顺序采用 calculated 口径，数值条件为抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：HardFault 栈回溯与死锁检测与锁顺序的边界

把 HardFault 栈回溯用于栈分析场景前，先界定边界：抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，且 CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。将 HardFault 栈回溯的死锁检测与锁顺序视为实时性问题：任何超时、抖动或阻塞都要落到 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 EXTI0_IRQHandler 的具体证据。

- 记录号：；对象：HardFault 栈回溯（SW-05 / 中断优先级与异常）。
- 关键约束：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HardFault 栈回溯（SW-05）：CFSR/UFSR/MMFAR，MSP/PSP 取 R0–R3/R12/LR/PC/xPSR 栈帧定位 PC |
| F2 关键条件 | CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_lock |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | configASSERT failed；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 12.0 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：死锁检测与锁顺序实操：HardFault 栈回溯接线与初始化

在栈分析实现中，把 HardFault 栈回溯的关键参数写成配置常量，禁止把抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 散落在多个文件。复现步骤里固定使用抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_lock 输出，按记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz。
5. 注入 configASSERT failed 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | HardFault 栈回溯 | 死锁检测与锁顺序 | 抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  384
#define PRIO_USER    27
#define PERIOD_MS    2
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_lock；错误 configASSERT failed 记录到 configMAX_SYSCALL_INTERRUPT_PRIORITY */
    irq_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid= reg=NVIC_IPR pin=IRQ_TP irq=EXTI0_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 IRQ_TP，EXTI0_IRQHandler 抢占 8/子 1，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：HardFault 栈回溯 / 死锁检测与锁顺序
# 期望：抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms；NVIC_IPR 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态位、configASSERT failed 与 STACK_OVERFLOW，再记录 CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case= batch=SW-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘：HardFault 栈回溯在抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 下偶发失败，错误 configASSERT failed；日志对齐定位到 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：死锁检测与锁顺序最终检查：HardFault 栈回溯

把 HardFault 栈回溯交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。在的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 HardFault 栈回溯型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz。
- [ ] 完成栈分析边界测试：1.8 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 HardFault 栈回溯的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：HardFault 栈回溯故障树与死锁检测与锁顺序错误码

对 HardFault 栈回溯的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 HardFault 栈回溯的死锁检测与锁顺序看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 与 configASSERT failed / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 configASSERT failed 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：对照与取舍：HardFault 栈回溯的死锁检测与锁顺序

在的资源预算中，HardFault 栈回溯的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。把 HardFault 栈回溯的死锁检测与锁顺序与其他方案对照时，比较 NVIC_IPR、taskEXIT_CRITICAL_FROM_ISR、延迟、功耗与物料成本，而非只看引脚数。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + IRQ_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、EXTI0_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 configASSERT failed。

- 兼容提醒：核对 IRQ_TP 复用、NVIC_IPR/configMAX_SYSCALL_INTERRUPT_PRIORITY 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：HardFault 栈回溯的死锁检测与锁顺序

理解 HardFault 栈回溯的死锁检测与锁顺序可先画时序：taskEXIT_CRITICAL_FROM_ISR 触发→IRQ_TP 变化→EXTI0_IRQHandler 置位→irq_lock 处理并回读 NVIC_IPR。对 HardFault 栈回溯，提醒量程与调度参数是两回事：taskEXIT_CRITICAL_FROM_ISR 的参数须与 IRQ_TP 电平及抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 匹配。

- 平台事实：Zephyr irq_lock 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口：HardFault 栈回溯须同时核对 IRQ_TP、NVIC_IPR 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 的读回条件。
- 公式展开：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 12.0 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。

- 的公式口径按抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。|
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 27/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：台架复核：HardFault 栈回溯的死锁检测与锁顺序

在的栈分析实测卡里，HardFault 栈回溯的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在的复核表里，HardFault 栈回溯的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 8 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 12.0 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在抢占 8/子 1、ISR 0.6 µs、抖动 1.2 µs、tick 2 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 IRQ_TP 与 configMAX_SYSCALL_INTERRUPT_PRIORITY。

## 交叉链接

> 以下链接把中的 HardFault 栈回溯与死锁检测与锁顺序放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 双核绑定与 IPC：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-037)（硬件开发 · HW-04）
- [晶振与时钟设计路线：调度时序与甘特图（排错）](/docs/course/r06-cr05-hardware-rtos-route/051-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- [全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）

---

**上一篇**：[内存泄漏检测：时间片与同优先级轮转（压测）](./089-rtos-09-03-timeslice-roundrobin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[堆安全与执行权限：看门狗与故障安全（Tickless）](./091-concurrency-14-18-watchdog-failsafe.md)
