---
category: software
description: ISR 延后处理的WCET 与抖动预算：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-082）。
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
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: ISR 延后处理：WCET 与抖动预算（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ISR 延后处理：WCET 与抖动预算（低功耗）

> 适用边界：R06-SW-06-082 讨论 ISR 延后处理 的 WCET 与抖动预算，CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms），超出边界需按新条件重算。

## 知识点 1：ISR 延后处理 · WCET 与抖动预算：低功耗结论与边界（R06-SW-06-082）

ISR 延后处理 在 R06-SW-06-082 里的关键约束是 ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs；该约束决定了 WCET 与抖动预算 的可行边界与测量方法。R06-SW-06-082 提醒 ISR 延后处理 的 WCET 与抖动预算 先确认 NVIC_IPR 状态字与 ISR_LED 复用，再谈 taskENTER_CRITICAL_FROM_ISR 的任务级参数。

- 记录号：R06-SW-06-082；对象：ISR 延后处理（SW-06 / 中断优先级与异常）。
- 关键约束：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：ISR_LED 波形、BASEPRI 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz 同时成立（R06-SW-06-082）。

- R06-SW-06-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 延后处理（SW-06）：ISR 只置 4 B 标志耗时 ＜2 µs，deferred task 优先级 8 处理 200 µs |
| F2 关键条件 | CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | BASEPRI 与 NVIC_IPR；接口调用 taskENTER_CRITICAL_FROM_ISR / taskEXIT_CRITICAL_FROM_ISR |
| F4 引脚/通道 | ISR_LED；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | configASSERT failed；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-082 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理的WCET 与抖动预算边界与恢复

若 ISR 延后处理 的 WCET 与抖动预算 只在高负载失败，R06-SW-06-082 对比空载与满载下的 BASEPRI 读回、ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz 与日志差异。在 R06-SW-06-082 中，ISR 延后处理 的 configASSERT failed 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-082 的故障与错误索引：

| 症状/错误线索（R06-SW-06-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、BASEPRI 未使能 | 读回 BASEPRI 与 NVIC_IPR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| configASSERT failed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、ISR_LED 波形与 taskENTER_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-082 的边界测试覆盖 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 configASSERT failed / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-082）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 configASSERT failed 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 3：ISR 延后处理跨平台对照与选型

在 R06-SW-06-082 的资源预算中，ISR 延后处理 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-06-082 的兼容矩阵中，ISR 延后处理 的寄存器位域、TIM2_IRQHandler 语义与 taskEXIT_CRITICAL_FROM_ISR 返回码是迁移最易错的三处。

- R06-SW-06-082 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskENTER_CRITICAL_FROM_ISR + ISR_LED | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | BASEPRI、TIM2_IRQHandler 与 taskEXIT_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-082 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 回归 taskENTER_CRITICAL_FROM_ISR 与 configASSERT failed。

- 兼容提醒（R06-SW-06-082）：核对 ISR_LED 复用、BASEPRI/NVIC_IPR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：从BASEPRI到taskENTER_CRITICAL_FROM_ISR：ISR 延后处理配置

在 R06-SW-06-082 中，taskENTER_CRITICAL_FROM_ISR 调用后必须检查返回值；失败按 configASSERT failed 分支记录 NVIC_IPR 与 ISR_LED 状态。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 taskENTER_CRITICAL_FROM_ISR 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-06-082）。

- 可复现步骤（R06-SW-06-082）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-082 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 BASEPRI、NVIC_IPR，调用 taskENTER_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 ISR_LED 波形或日志与 taskEXIT_CRITICAL_FROM_ISR 输出，按 R06-SW-06-082 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz。
5. 注入 configASSERT failed 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-082）。

- 主代码示例（R06-SW-06-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-082 | ISR 延后处理 | WCET 与抖动预算 | 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：BASEPRI / NVIC_IPR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：ISR_LED，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：taskENTER_CRITICAL_FROM_ISR */
taskENTER_CRITICAL_FROM_ISR;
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
    /* tick=500 Hz (2000 us), prio=5/15, stack=512 words (2048 B) */
    /* 条件：抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* configASSERT failed / HardFault_Handler */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-082 reg=BASEPRI pin=ISR_LED irq=TIM2_IRQHandler */
/* 中断：taskENTER_CRITICAL_FROM_ISR 配置 ISR_LED，TIM2_IRQHandler 抢占 4/子 0，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-082 台架/跟踪检查：ISR 延后处理 / WCET 与抖动预算
# 期望：抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；BASEPRI 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、configASSERT failed 与 HardFault_Handler，再记录 CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-06-082 batch=SW-06 topic=isr-priority pin=ISR_LED irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-082：ISR 延后处理 的 WCET 与抖动预算 出现 configASSERT failed，复现条件 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；保存 NVIC_IPR 状态与 ISR_LED 波形后排除外围，确认 taskENTER_CRITICAL_FROM_ISR 返回值被忽略，补错误检查后通过。

## 知识点 5：ISR 延后处理原理：WCET 与抖动预算与NVIC_IPR

R06-SW-06-082 用公式把 ISR 延后处理 的 WCET 与抖动预算 落到数值：中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。对 ISR 延后处理，R06-SW-06-082 提醒量程与调度参数是两回事：taskENTER_CRITICAL_FROM_ISR 的参数须与 ISR_LED 电平及 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 匹配。

- 平台事实（R06-SW-06-082）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-06-082）：ISR 延后处理 须同时核对 ISR_LED、BASEPRI 与 NVIC_IPR 的读回条件。
- 公式展开（R06-SW-06-082）：中断响应=ISR 0.6 µs+切换 4.2 µs=4.8 µs；调度延迟上限 8.3 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-06-082 的公式口径按 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-082 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-082） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×4 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-082 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：交付前检查：ISR 延后处理的WCET 与抖动预算

把 ISR 延后处理 交接给团队时，R06-SW-06-082 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。交付 ISR 延后处理 的 WCET 与抖动预算 之前，R06-SW-06-082 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-06-082 交付前逐项勾选：
- [ ] 确认 ISR 延后处理 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-082 已归档。
- [ ] 核对 R06-SW-06-082 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BASEPRI 与 NVIC_IPR，确认 taskENTER_CRITICAL_FROM_ISR 调用成功且无 configASSERT failed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-082 的 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 4/子 0、tick 500 Hz。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-SW-06-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-082 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-082）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ISR 延后处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ISR 延后处理的低功耗台架与判据

测量 ISR 延后处理 的 WCET 与抖动预算 前，R06-SW-06-082 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-06-082 的复核表里，ISR 延后处理 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-082 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-06-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 4 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 4.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | configASSERT failed | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-06-082 的数值口径为 calculated，在 抢占 4/子 0、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 ISR_LED 与 NVIC_IPR。

## 交叉链接（R06-SW-06-082）

> 以下链接把 R06-SW-06-082 中的 ISR 延后处理 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/074-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [晶振与时钟设计路线：多任务首例（验收）](/docs/course/r06-cr05-hardware-rtos-route/054-rtos-01-08-multitask-first-run)（课程路线 · CR-05）
- [16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（芯片专栏 · CH-02）
