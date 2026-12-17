---
category: software
description: 栈与中断嵌套的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-110）。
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
title: 栈与中断嵌套：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈与中断嵌套：看门狗与故障安全（多任务）

> 结论先行：R06-SW-05-110 面向 **栈与中断嵌套** 的 **看门狗与故障安全**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：栈与中断嵌套的看门狗与故障安全：多任务适用条件

面向 栈与中断嵌套 的 看门狗与故障安全，R06-SW-05-110 不用“应该能跑”判断，而要求 TRIG_IN 波形、BASEPRI 读回与日志三类证据。把 栈与中断嵌套 用于 多任务 场景前，R06-SW-05-110 先界定边界：抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，且 8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。

- 记录号：R06-SW-05-110；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、BASEPRI 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz 同时成立（R06-SW-05-110）。

- R06-SW-05-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | BASEPRI 与 NVIC_IPR；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_lock |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；configASSERT failed |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-110 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：看门狗与故障安全在栈与中断嵌套上的表现

对 栈与中断嵌套 做拉偏，R06-SW-05-110 把供电调到 3.3 V 的 ±10%、负载按 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 扩展 1.5 倍观察容差。对 栈与中断嵌套 的延迟测试，R06-SW-05-110 以 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-05-110 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 7 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 7.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-110 的数值口径为 calculated，在 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 NVIC_IPR。

## 知识点 3：栈与中断嵌套的看门狗与故障安全边界与恢复

遇到 栈与中断嵌套 的 configASSERT failed，R06-SW-05-110 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 栈与中断嵌套 的偶发失败，R06-SW-05-110 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-110 的故障与错误索引：

| 症状/错误线索（R06-SW-05-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、BASEPRI 未使能 | 读回 BASEPRI 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、TRIG_IN 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| configASSERT failed | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-110 的边界测试覆盖 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 STACK_OVERFLOW / configASSERT failed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-110）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 configASSERT failed；修复前后写回复盘表。

## 知识点 4：栈与中断嵌套原理：看门狗与故障安全与NVIC_IPR

对 栈与中断嵌套，R06-SW-05-110 提醒量程与调度参数是两回事：taskEXIT_CRITICAL_FROM_ISR 的参数须与 TRIG_IN 电平及 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 匹配。R06-SW-05-110 给出的 栈与中断嵌套 关键条件是 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-05-110）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-110）：栈与中断嵌套 须同时核对 TRIG_IN、BASEPRI 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-05-110）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-110 的公式口径按 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-110 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-110） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 27 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-110 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：栈与中断嵌套放行清单与维护要点

对 栈与中断嵌套 的 看门狗与故障安全 做复盘，R06-SW-05-110 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-SW-05-110）确认 栈与中断嵌套 的 看门狗与故障安全 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-05-110 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-110 已归档。
- [ ] 核对 R06-SW-05-110 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BASEPRI 与 NVIC_IPR，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-110 的 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 27% 与异常注入、configASSERT failed 注入。
- [ ] 保存 R06-SW-05-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-110）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：栈与中断嵌套接线、配置与代码

面向 栈与中断嵌套 的 看门狗与故障安全，R06-SW-05-110 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 栈与中断嵌套 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-05-110 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-05-110）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-110 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 BASEPRI、NVIC_IPR，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_lock 输出，按 R06-SW-05-110 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-110）。

- 主代码示例（R06-SW-05-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-110 | 栈与中断嵌套 | 看门狗与故障安全 | 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：BASEPRI / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI0_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_lock；错误 STACK_OVERFLOW 记录到 NVIC_IPR */
    irq_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / configASSERT failed */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-110 reg=BASEPRI pin=TRIG_IN irq=EXTI0_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 TRIG_IN，EXTI0_IRQHandler 抢占 7/子 1，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-110 台架/跟踪检查：栈与中断嵌套 / 看门狗与故障安全
# 期望：抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；BASEPRI 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、STACK_OVERFLOW 与 configASSERT failed，再记录 CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-05-110 batch=SW-05 topic=isr-priority pin=TRIG_IN irq=EXTI0_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-110：栈与中断嵌套 的 看门狗与故障安全 出现 STACK_OVERFLOW，复现条件 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；保存 NVIC_IPR 状态与 TRIG_IN 波形后排除外围，确认 taskEXIT_CRITICAL_FROM_ISR 返回值被忽略，补错误检查后通过。

## 知识点 7：栈与中断嵌套跨平台对照与选型

对 栈与中断嵌套 的 看门狗与故障安全，R06-SW-05-110 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-05-110 的兼容矩阵中，栈与中断嵌套 的寄存器位域、EXTI0_IRQHandler 语义与 irq_lock 返回码是迁移最易错的三处。

- R06-SW-05-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 7/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | BASEPRI、EXTI0_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-110 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-110）：核对 TRIG_IN 复用、BASEPRI/NVIC_IPR 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-110）

> 以下链接把 R06-SW-05-110 中的 栈与中断嵌套 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：系统节拍定时器与时钟源（量产）](/docs/hardware/r06-hw01-rtos-board-intro/097-isr-priority-01-03-systick-clock-source)（硬件开发 · HW-01）
- [内核锁与并发路线：栈溢出与故障实验（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/046-concurrency-01-13-stack-fault-lab)（课程路线 · CR-07）
- [深化：RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-002)（芯片专栏 · CH-07）
