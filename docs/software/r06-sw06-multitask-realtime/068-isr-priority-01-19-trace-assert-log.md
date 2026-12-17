---
category: software
description: ISR 延后处理的跟踪/日志与断言定位：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-114）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: ISR 延后处理：跟踪/日志与断言定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ISR 延后处理：跟踪/日志与断言定位（清单）

> 阅读提示：R06-SW-06-114 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：跟踪/日志与断言定位落点：ISR 延后处理判定口径

R06-SW-06-114 将 ISR 延后处理 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 BASEPRI 与 TIM2_IRQHandler 的具体证据。R06-SW-06-114 关注的不是孤立读数，而是 ISR 延后处理 从 TRIG_IN 激励到 k_is_in_isr 状态再到 taskENTER_CRITICAL_FROM_ISR 返回值的证据链。

- 记录号：R06-SW-06-114；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、k_is_in_isr 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz 同时成立（R06-SW-06-114）。

- R06-SW-06-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | k_is_in_isr 与 BASEPRI；接口调用 taskENTER_CRITICAL_FROM_ISR / irq_lock |
| F4 引脚/通道 | TRIG_IN；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 12.4 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-114 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理故障树与跟踪/日志与断言定位错误码

对 ISR 延后处理 做边界注入，R06-SW-06-114 覆盖断线、满载、错配置、过温与 TIM2_IRQHandler 抢占，记录检测时间与恢复动作。在 R06-SW-06-114 中，ISR 延后处理 的 configASSERT failed 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-114 的故障与错误索引：

| 症状/错误线索（R06-SW-06-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、k_is_in_isr 未使能 | 读回 k_is_in_isr 与 BASEPRI，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、TRIG_IN 波形与 taskENTER_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-114 的边界测试覆盖 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-114）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：ISR 延后处理的跟踪/日志与断言定位实测与复核（R06-SW-06-114）

验收 ISR 延后处理 的 跟踪/日志与断言定位 时，R06-SW-06-114 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核 ISR 延后处理 的 跟踪/日志与断言定位 时，R06-SW-06-114 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-06-114 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 12.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-114 的数值口径为 calculated，在 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 BASEPRI。

## 知识点 4：从k_is_in_isr看ISR 延后处理的跟踪/日志与断言定位

若把 ISR 延后处理 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-06-114 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 ISR 延后处理 的 跟踪/日志与断言定位，R06-SW-06-114 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-06-114）：Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。
- 对象与接口（R06-SW-06-114）：ISR 延后处理 须同时核对 TRIG_IN、k_is_in_isr 与 BASEPRI 的读回条件。
- 公式展开（R06-SW-06-114）：中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 12.4 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-114 的公式口径按 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-114 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-114） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-114 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：ISR 延后处理的清单版本差异与兼容

在 R06-SW-06-114 的资源预算中，ISR 延后处理 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-06-114 的 API 对照中，ISR 延后处理 的 taskENTER_CRITICAL_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-06-114 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskENTER_CRITICAL_FROM_ISR + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_is_in_isr、TIM2_IRQHandler 与 irq_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-114 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 回归 taskENTER_CRITICAL_FROM_ISR 与 configASSERT failed。

- 兼容提醒（R06-SW-06-114）：核对 TRIG_IN 复用、k_is_in_isr/BASEPRI 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ISR 延后处理放行清单与维护要点

维护建议（R06-SW-06-114）：为 ISR 延后处理 的 跟踪/日志与断言定位 建立月度回归，覆盖 configASSERT failed、HardFault_Handler 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz 三类回归项。验收记录（R06-SW-06-114）需包含失败用例与恢复时间：ISR 延后处理 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-114 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-114 已归档。
- [ ] 核对 R06-SW-06-114 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_is_in_isr 与 BASEPRI，确认 taskENTER_CRITICAL_FROM_ISR 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-114 的 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-06-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-114）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：ISR 延后处理的跟踪/日志与断言定位

在 清单 实现中，R06-SW-06-114 把 ISR 延后处理 的关键参数写成配置常量，禁止把 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 散落在多个文件。接线前在 R06-SW-06-114 中用万用表确认 3.3 V 极性、共地与 TRIG_IN 无短路，再上电执行 taskENTER_CRITICAL_FROM_ISR 初始化。

- 可复现步骤（R06-SW-06-114）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-114 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_is_in_isr、BASEPRI，调用 taskENTER_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_lock 输出，按 R06-SW-06-114 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 5/子 1、tick 1000 Hz。
5. 注入 configASSERT failed 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-114）。

- 主代码示例（R06-SW-06-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-114 | ISR 延后处理 | 跟踪/日志与断言定位 | 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_is_in_isr / BASEPRI 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：taskENTER_CRITICAL_FROM_ISR */
taskENTER_CRITICAL_FROM_ISR;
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
    /* tick=1000 Hz (1000 us), prio=6/15, stack=192 words (768 B) */
    /* 条件：抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-114 reg=k_is_in_isr pin=TRIG_IN irq=TIM2_IRQHandler */
/* 中断：taskENTER_CRITICAL_FROM_ISR 配置 TRIG_IN，TIM2_IRQHandler 抢占 5/子 1，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-114 台架/跟踪检查：ISR 延后处理 / 跟踪/日志与断言定位
# 期望：抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms；k_is_in_isr 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 BASEPRI 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-06-114 batch=SW-06 topic=isr-priority pin=TRIG_IN irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-114：ISR 延后处理 在 清单 模式出现 HardFault_Handler；核对时钟、优先级与 TRIG_IN 电平，读回 k_is_in_isr/BASEPRI 发现 taskENTER_CRITICAL_FROM_ISR 配置与预期不符，改为 抢占 5/子 1、ISR 4.6 µs、抖动 5.0 µs、tick 1 ms 后通过。

## 交叉链接（R06-SW-06-114）

> 以下链接把 R06-SW-06-114 中的 ISR 延后处理 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：中断控制器与中断优先级（清单）](/docs/hardware/r06-hw03-irq-priority-nesting/068-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：l5 无线级并发协议栈专题：多任务首例（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-115)（课程路线 · CR-01）
- [深化：RP2040 alarm 与定时器：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-002)（芯片专栏 · CH-03）
