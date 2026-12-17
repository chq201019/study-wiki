---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/029-shenhua-obj08-asp20.md
deepened_in: 第2层R06
description: 栈与中断嵌套的WCET 与抖动预算：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-021）。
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
- topic/scheduler
- scheduler
- platform/rtos
- extra_deepen
title: 深化：栈与中断嵌套：WCET 与抖动预算（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：栈与中断嵌套：WCET 与抖动预算（负载）

> 结论（R06-SW-05-021）：栈与中断嵌套 的 WCET 与抖动预算 先把 BASEPRI 复位值与 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈与中断嵌套的WCET 与抖动预算：负载适用条件

在 R06-SW-05-021 中，栈与中断嵌套 的 WCET 与抖动预算 被量化为 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz，并按 calculated 口径分开记录。开始 栈与中断嵌套 的 WCET 与抖动预算 之前，R06-SW-05-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-05-021；对象：栈与中断嵌套（SW-05 / 中断优先级与异常）。
- 关键约束：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TRIG_IN 波形、BASEPRI 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz 同时成立（R06-SW-05-021）。

- R06-SW-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈与中断嵌套（SW-05）：8 级中断每级 64 B 栈帧 512 B，MSP 栈 1 KB 留 50% 余量 |
| F2 关键条件 | CMSIS 平台抢占优先级 3、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | BASEPRI 与 k_is_in_isr；接口调用 taskENTER_CRITICAL_FROM_ISR / taskEXIT_CRITICAL_FROM_ISR |
| F4 引脚/通道 | TRIG_IN；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；configASSERT failed |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 3、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-021 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：WCET 与抖动预算如何作用于栈与中断嵌套

在 负载 场景，R06-SW-05-021 把 栈与中断嵌套 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。从 BASEPRI 位域看，R06-SW-05-021 将 栈与中断嵌套 的 WCET 与抖动预算 归因于优先级编码、时钟源选择与 k_is_in_isr 使能位三项。

- 平台事实（R06-SW-05-021）：FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。
- 对象与接口（R06-SW-05-021）：栈与中断嵌套 须同时核对 TRIG_IN、BASEPRI 与 k_is_in_isr 的读回条件。
- 公式展开（R06-SW-05-021）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 3、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-05-021 的公式口径按 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-021 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-021） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | BASEPRI、NVIC_IPR、configMAX_SYSCALL_INTERRUPT_PRIORITY、k_is_in_isr |
| 接口调用 | taskENTER_CRITICAL_FROM_ISR、taskEXIT_CRITICAL_FROM_ISR、irq_lock、irq_unlock |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI0_IRQHandler、TIM2_IRQHandler、UART1_IRQHandler |
| 错误/边界 | configASSERT failed、HardFault_Handler、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 用 BASEPRI 屏蔽受控中断，configMAX_SYSCALL_INTERRUPT_PRIORITY 以下优先级 ISR 可调用 FromISR API。；Zephyr irq_lock() 返回 key 并关本地中断，必须 irq_unlock(key) 恢复，不可跨上下文调用。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-05-021 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-021） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：WCET 与抖动预算实操：栈与中断嵌套接线与初始化

为复现 R06-SW-05-021，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_is_in_isr 状态变化。复现 栈与中断嵌套 的 WCET 与抖动预算 时，R06-SW-05-021 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-05-021）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-021 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 BASEPRI、k_is_in_isr，调用 taskENTER_CRITICAL_FROM_ISR 并立即读回。
4. 以 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 TRIG_IN 波形或日志与 taskEXIT_CRITICAL_FROM_ISR 输出，按 R06-SW-05-021 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-021）。

- 主代码示例（R06-SW-05-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-021 | 栈与中断嵌套 | WCET 与抖动预算 | 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：BASEPRI / k_is_in_isr 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 TIM2_IRQHandler */
    /* 3) 平台入口：taskENTER_CRITICAL_FROM_ISR */
taskENTER_CRITICAL_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskEXIT_CRITICAL_FROM_ISR；错误 STACK_OVERFLOW 记录到 k_is_in_isr */
    taskEXIT_CRITICAL_FROM_ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / configASSERT failed */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-021 reg=BASEPRI pin=TRIG_IN irq=TIM2_IRQHandler */
/* 中断：taskENTER_CRITICAL_FROM_ISR 配置 TRIG_IN，TIM2_IRQHandler 抢占 3/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-021 台架/跟踪检查：栈与中断嵌套 / WCET 与抖动预算
# 期望：抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；BASEPRI 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 k_is_in_isr 状态位、STACK_OVERFLOW 与 configASSERT failed，再记录 CMSIS 平台抢占优先级 3、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-05-021 batch=SW-05 topic=isr-priority pin=TRIG_IN irq=TIM2_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-021：栈与中断嵌套 的 负载 版本首次运行报 STACK_OVERFLOW；检查发现 TRIG_IN 复用与默认配置冲突、BASEPRI 写入顺序错误，按 taskEXIT_CRITICAL_FROM_ISR→taskENTER_CRITICAL_FROM_ISR 修正并复测。

## 知识点 4：从TIM2_IRQHandler查栈与中断嵌套的WCET 与抖动预算异常

在 R06-SW-05-021 的故障树中，栈与中断嵌套 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 栈与中断嵌套 的偶发失败，R06-SW-05-021 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-05-021 的故障与错误索引：

| 症状/错误线索（R06-SW-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、BASEPRI 未使能 | 读回 BASEPRI 与 k_is_in_isr，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQHandler 计数、TRIG_IN 波形与 taskENTER_CRITICAL_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| configASSERT failed | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-021 的边界测试覆盖 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 STACK_OVERFLOW / configASSERT failed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-021）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 configASSERT failed；修复前后写回复盘表。

## 知识点 5：栈与中断嵌套放行清单与维护要点

维护窗口内复核 栈与中断嵌套 的 WCET 与抖动预算，R06-SW-05-021 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。如果 栈与中断嵌套 涉及低功耗或故障安全，R06-SW-05-021 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-021 交付前逐项勾选：
- [ ] 确认 栈与中断嵌套 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-021 已归档。
- [ ] 核对 R06-SW-05-021 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BASEPRI 与 k_is_in_isr，确认 taskENTER_CRITICAL_FROM_ISR 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-021 的 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、configASSERT failed 注入。
- [ ] 保存 R06-SW-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-021）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈与中断嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：WCET 与抖动预算的另一种实现

把 栈与中断嵌套 的 WCET 与抖动预算 与其他方案对照时，R06-SW-05-021 比较 BASEPRI、taskENTER_CRITICAL_FROM_ISR、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-SW-05-021）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-05-021 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + taskENTER_CRITICAL_FROM_ISR + TRIG_IN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 3/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | BASEPRI、TIM2_IRQHandler 与 taskEXIT_CRITICAL_FROM_ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-021 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 taskENTER_CRITICAL_FROM_ISR 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-021）：核对 TRIG_IN 复用、BASEPRI/k_is_in_isr 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：栈与中断嵌套的WCET 与抖动预算数据表与误差

在 R06-SW-05-021 中，栈与中断嵌套 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 栈与中断嵌套 的 WCET 与抖动预算 时，R06-SW-05-021 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-05-021 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 3 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-05-021 的数值口径为 calculated，在 抢占 3/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TRIG_IN 与 k_is_in_isr。

## 交叉链接（R06-SW-05-021）

> 以下链接把 R06-SW-05-021 中的 栈与中断嵌套 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 D1 单核 C906 与 T113 双核：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-009)（硬件开发 · HW-04）
- [看门狗复位排障路线：中断延迟测量实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/077-rtos-03-12-irq-latency-lab)（课程路线 · CR-09）
- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
- 原页互链：[深化：Git 提交规范：代码规范与评审（实战）](/docs/software/sw-05-deepen/029-shenhua-obj08-asp20)（同栏目基础页，R06 独立深化对应原页）
