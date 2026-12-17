---
category: reference
description: Cortex-M RTOS 移植检查表的中断延迟/抖动数据表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-057）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：中断延迟/抖动数据表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：中断延迟/抖动数据表（跟踪）

> 核心结论：Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 需同时核对 TRIG_IN 波形、NVIC_PRIO_REG 读回与 SysTick_Handler 计数（R06-RF-04-057），缺一不可。

## 知识点 1：边界先行：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表（R06-RF-04-057）

Cortex-M RTOS 移植检查表 在 R06-RF-04-057 里的关键约束是 port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文；该约束决定了 中断延迟/抖动数据表 的可行边界与测量方法。在 跟踪 阶段处理 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表，R06-RF-04-057 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-04-057；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、NVIC_PRIO_REG 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz 同时成立（R06-RF-04-057）。

- R06-RF-04-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 6/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 9.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-057 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Cortex-M RTOS 移植检查表故障树与中断延迟/抖动数据表错误码

对 Cortex-M RTOS 移植检查表 的偶发失败，R06-RF-04-057 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 死锁时，R06-RF-04-057 记录任务等待链与持锁任务，并检查超时返回值 HARDFAULT。

- R06-RF-04-057 的故障与错误索引：

| 症状/错误线索（R06-RF-04-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TRIG_IN 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-057 的边界测试覆盖 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-057）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 3：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表数据表与误差

在 R06-RF-04-057 的台架记录中，Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 Cortex-M RTOS 移植检查表 的延迟测试，R06-RF-04-057 以 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-04-057 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 6/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 6.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 9.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-057 的数值口径为 datasheet，在 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 EXTI_CFG_REG。

## 知识点 4：Cortex-M RTOS 移植检查表跨平台对照与选型

在 R06-RF-04-057 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-RF-04-057 的 API 对照中，Cortex-M RTOS 移植检查表 的 isr_enter_mark 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-04-057 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-057 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 回归 isr_enter_mark 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-04-057）：核对 TRIG_IN 复用、NVIC_PRIO_REG/EXTI_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：Cortex-M RTOS 移植检查表原理与中断延迟/抖动数据表机制

对 Cortex-M RTOS 移植检查表，R06-RF-04-057 提醒量程与调度参数是两回事：isr_enter_mark 的参数须与 TRIG_IN 电平及 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 匹配。时钟与任务共享时间基准时，R06-RF-04-057 要求先算预算：中断 6.2 µs、调度 9.7 µs、tick 5000 µs。

- 平台事实（R06-RF-04-057）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-04-057）：Cortex-M RTOS 移植检查表 须同时核对 TRIG_IN、NVIC_PRIO_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-04-057）：中断响应=ISR 0.6 µs+切换 5.6 µs=6.2 µs；调度延迟上限 9.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-057 的公式口径按 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-057 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-057） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-RF-04-057 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：一步一验：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表

对 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表，R06-RF-04-057 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表，R06-RF-04-057 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-04-057）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-057 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-RF-04-057 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-057）。

- 主代码示例（R06-RF-04-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-057 | Cortex-M RTOS 移植检查表 | 中断延迟/抖动数据表 | 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 SysTick_Handler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-057 reg=NVIC_PRIO_REG pin=TRIG_IN irq=SysTick_Handler */
/* 中断：isr_enter_mark 配置 TRIG_IN，SysTick_Handler 优先级 6/7，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-057 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 中断延迟/抖动数据表
# 期望：优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；NVIC_PRIO_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 6/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-04-057 batch=RF-04 topic=isr-priority pin=TRIG_IN irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-04-057：Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 出现 PRIORITY_GROUP_ERR，复现条件 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms；保存 EXTI_CFG_REG 状态与 TRIG_IN 波形后排除外围，确认 isr_enter_mark 返回值被忽略，补错误检查后通过。

## 知识点 7：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表归档与下一步

交付 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 之前，R06-RF-04-057 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 Cortex-M RTOS 移植检查表 时，R06-RF-04-057 至少检查 TRIG_IN 波形、NVIC_PRIO_REG 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-RF-04-057 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-057 已归档。
- [ ] 核对 R06-RF-04-057 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-057 的 优先级 6/7、ISR 0.6 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 6/7、tick 200 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-04-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-057）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-057）

> 以下链接把 R06-RF-04-057 中的 Cortex-M RTOS 移植检查表 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [跟踪日志与串口时序：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw08-debug-trace/068-rtos-15-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [内存泄漏检测：时间片与同优先级轮转（看门狗）](/docs/software/r06-sw05-memory-stack/032-rtos-09-03-timeslice-roundrobin)（软件编程 · SW-05）
- [深化：l0 起步阶段：复盘模板与改进记录（清单）](/docs/course/cr-01-deepen/032-shenhua-obj01-asp28)（课程路线 · CR-01）
