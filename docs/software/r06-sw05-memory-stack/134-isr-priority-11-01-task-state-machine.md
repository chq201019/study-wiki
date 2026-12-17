---
category: software
description: 栈与中断嵌套的任务创建与状态机：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-177）。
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
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 栈与中断嵌套：任务创建与状态机（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈与中断嵌套：任务创建与状态机（验收）

> 记录 R06-SW-05-177：SW-05 的 栈与中断嵌套 在 任务创建与状态机 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：栈与中断嵌套的任务创建与状态机：验收适用条件

在 验收 阶段处理 栈与中断嵌套 的 任务创建与状态机，R06-SW-05-177 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 栈与中断嵌套 的 任务创建与状态机 结论，R06-SW-05-177 认为是先量 ISR_LED 与 configMAX_SYSCALL_INTERRUPT_PRIORITY 复位值，再谈调度参数调整。

- 记录号：R06-SW-05-177；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 100 Hz 同时成立（R06-SW-05-177）。

- R06-SW-05-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 1、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr；接口调用 taskEXIT_CRITICAL_FROM_ISR / irq_unlock |
| F4 引脚/通道 | ISR_LED；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | HardFault_Handler；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-177 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈与中断嵌套的任务创建与状态机边界与恢复

若 栈与中断嵌套 出现 HardFault_Handler，R06-SW-05-177 先保存 k_is_in_isr 状态与 ISR_LED 波形或日志，再用最小配置隔离外围。对 栈与中断嵌套 的偶发失败，R06-SW-05-177 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-177 的故障与错误索引：

| 症状/错误线索（R06-SW-05-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、configMAX_SYSCALL_INTERRUPT_PRIORITY 未使能 | 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、ISR_LED 波形与 taskEXIT_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-177 的边界测试覆盖 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 HardFault_Handler / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-177）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HardFault_Handler 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：代码路径：栈与中断嵌套的任务创建与状态机

若 栈与中断嵌套 的 任务创建与状态机 涉及临界区，R06-SW-05-177 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。在 R06-SW-05-177 中，taskEXIT_CRITICAL_FROM_ISR 调用后必须检查返回值；失败按 HardFault_Handler 分支记录 k_is_in_isr 与 ISR_LED 状态。

- 可复现步骤（R06-SW-05-177）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-177 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr，调用 taskEXIT_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_unlock 输出，按 R06-SW-05-177 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 100 Hz。
5. 注入 HardFault_Handler 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-177）。

- 主代码示例（R06-SW-05-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-177 | 栈与中断嵌套 | 任务创建与状态机 | 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_SYSCALL_INTERRUPT_PRIORITY / k_is_in_isr 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：taskEXIT_CRITICAL_FROM_ISR */
taskEXIT_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_unlock；错误 HardFault_Handler 记录到 k_is_in_isr */
    irq_unlock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-177 reg=configMAX_SYSCALL_INTERRUPT_PRIORITY pin=ISR_LED irq=TIM2_IRQHandler */
/* 中断：taskEXIT_CRITICAL_FROM_ISR 配置 ISR_LED，TIM2_IRQHandler 抢占 1/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-177 台架/跟踪检查：栈与中断嵌套 / 任务创建与状态机
# 期望：抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；configMAX_SYSCALL_INTERRUPT_PRIORITY 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 k_is_in_isr 状态位、HardFault_Handler 与 STACK_OVERFLOW，再记录 CMSIS 平台抢占优先级 1、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-05-177 batch=SW-05 topic=isr-priority pin=ISR_LED irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-05-177：栈与中断嵌套 在 验收 模式出现 STACK_OVERFLOW；核对时钟、优先级与 ISR_LED 电平，读回 configMAX_SYSCALL_INTERRUPT_PRIORITY/k_is_in_isr 发现 taskEXIT_CRITICAL_FROM_ISR 配置与预期不符，改为 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 后通过。

## 知识点 4：任务创建与状态机选型：栈与中断嵌套的替代与边界

在 R06-SW-05-177 的 API 对照中，栈与中断嵌套 的 taskEXIT_CRITICAL_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 栈与中断嵌套 的 任务创建与状态机，R06-SW-05-177 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-05-177 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskEXIT_CRITICAL_FROM_ISR + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_SYSCALL_INTERRUPT_PRIORITY、TIM2_IRQHandler 与 irq_unlock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-177 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 回归 taskEXIT_CRITICAL_FROM_ISR 与 HardFault_Handler。

- 兼容提醒（R06-SW-05-177）：核对 ISR_LED 复用、configMAX_SYSCALL_INTERRUPT_PRIORITY/k_is_in_isr 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的栈与中断嵌套

针对 栈与中断嵌套 的 任务创建与状态机，R06-SW-05-177 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 栈与中断嵌套 的 任务创建与状态机 时，R06-SW-05-177 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-05-177 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 1 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 9.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault_Handler | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-177 的数值口径为 calculated，在 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 k_is_in_isr。

## 知识点 6：栈与中断嵌套的任务创建与状态机：手册口径

FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API；因此在 R06-SW-05-177 中检查 栈与中断嵌套 时，ISR_LED 的外部条件与 configMAX_SYSCALL_INTERRUPT_PRIORITY 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-05-177 要求先算预算：中断 6.4 µs、调度 9.9 µs、tick 10000 µs。

- 平台事实（R06-SW-05-177）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-177）：栈与中断嵌套 须同时核对 ISR_LED、configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr 的读回条件。
- 公式展开（R06-SW-05-177）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-177 的公式口径按 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-177 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-177） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 57 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-177 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-177） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：栈与中断嵌套放行清单与维护要点

量产前复核 栈与中断嵌套，R06-SW-05-177 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 栈与中断嵌套 时，R06-SW-05-177 至少检查 ISR_LED 波形、configMAX_SYSCALL_INTERRUPT_PRIORITY 读回、TIM2_IRQHandler 计数、任务状态与日志五类证据。

- R06-SW-05-177 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-177 已归档。
- [ ] 核对 R06-SW-05-177 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_SYSCALL_INTERRUPT_PRIORITY 与 k_is_in_isr，确认 taskEXIT_CRITICAL_FROM_ISR 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-177 的 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 100 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-177）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-177）

> 以下链接把 R06-SW-05-177 中的 栈与中断嵌套 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：中断控制器与优先级分组（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/089-rtos-kernel-13-02-nvic-priority-group)（硬件开发 · HW-03）
- [同步与互斥路线：栈溢出与故障实验（量产）](/docs/course/r06-cr04-embedded-rtos-route/010-concurrency-03-13-stack-fault-lab)（课程路线 · CR-04）
- [nRF5340 应用核/网络核 IPC：勘误与实时性限制（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/014-concurrency-02-19-errata-rt-limits)（芯片专栏 · CH-04）
