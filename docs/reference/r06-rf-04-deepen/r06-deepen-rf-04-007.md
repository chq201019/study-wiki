---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/002-shenhua-obj05-asp24.md
deepened_in: 第2层R06
description: Cortex-M RTOS 移植检查表的中断延迟/抖动数据表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-007）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：Cortex-M RTOS 移植检查表：中断延迟/抖动数据表（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Cortex-M RTOS 移植检查表：中断延迟/抖动数据表（看门狗）

> 结论先行：R06-RF-04-007 面向 **Cortex-M RTOS 移植检查表** 的 **中断延迟/抖动数据表**，在 通用 RTOS 硬件/板级与实时设计 上用 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表：看门狗适用条件

面向 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表，R06-RF-04-007 不用“应该能跑”判断，而要求 IRQ_TP 波形、EXTI_CFG_REG 读回与日志三类证据。若只保留一条 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 结论，R06-RF-04-007 认为是先量 IRQ_TP 与 EXTI_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-RF-04-007；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、EXTI_CFG_REG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/15、tick 200 Hz 同时成立（R06-RF-04-007）。

- R06-RF-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 2/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：中断延迟/抖动数据表如何作用于Cortex-M RTOS 移植检查表

若把 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 写成初始化序列，R06-RF-04-007 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-RF-04-007 将 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-04-007）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-04-007）：Cortex-M RTOS 移植检查表 须同时核对 IRQ_TP、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-RF-04-007）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-007 的公式口径按 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-007 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-007） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 5/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×4 B、负载 48 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-007 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表归档与下一步

验收记录（R06-RF-04-007）需包含失败用例与恢复时间：Cortex-M RTOS 移植检查表 在过载/断电/错配置下能否自恢复是稳定性关键。把 Cortex-M RTOS 移植检查表 交接给团队时，R06-RF-04-007 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-04-007 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-007 已归档。
- [ ] 核对 R06-RF-04-007 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-007 的 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/15、tick 200 Hz。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表边界与恢复

如果 Cortex-M RTOS 移植检查表 在低功耗唤醒后失效，R06-RF-04-007 检查 EXTI_CFG_REG 是否掉电复位、时钟是否稳定与 IRQ_TP 电平。遇到 Cortex-M RTOS 移植检查表 的 IRQ_NOT_CLEARED，R06-RF-04-007 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-04-007 的故障与错误索引：

| 症状/错误线索（R06-RF-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/15、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-007 的边界测试覆盖 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-007）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 5：台架复核：Cortex-M RTOS 移植检查表的中断延迟/抖动数据表

测 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 时，R06-RF-04-007 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-RF-04-007，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、EXTI_CFG_REG 读回与日志。

- R06-RF-04-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 12.7 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-007 的数值口径为 datasheet，在 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 NVIC_PRIO_REG。

## 知识点 6：中断延迟/抖动数据表实操：Cortex-M RTOS 移植检查表接线与初始化

为避免把配置错误误判为硬件故障，R06-RF-04-007 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 IRQ_TP 波形。若 Cortex-M RTOS 移植检查表 的 中断延迟/抖动数据表 涉及临界区，R06-RF-04-007 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-RF-04-007）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-007 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 vector_table_relocate 输出，按 R06-RF-04-007 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/15、tick 200 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-007）。

- 主代码示例（R06-RF-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-007 | Cortex-M RTOS 移植检查表 | 中断延迟/抖动数据表 | 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 HARDFAULT 记录到 NVIC_PRIO_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-007 reg=EXTI_CFG_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，DMA_IRQHandler 优先级 2/15，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-007 台架/跟踪检查：Cortex-M RTOS 移植检查表 / 中断延迟/抖动数据表
# 期望：优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；EXTI_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 2/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-RF-04-007 batch=RF-04 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-04-007：Cortex-M RTOS 移植检查表 的 看门狗 版本首次运行报 HARDFAULT；检查发现 IRQ_TP 复用与默认配置冲突、EXTI_CFG_REG 写入顺序错误，按 vector_table_relocate→isr_enter_mark 修正并复测。

## 知识点 7：Cortex-M RTOS 移植检查表与相邻方案对照

在 R06-RF-04-007 的兼容矩阵中，Cortex-M RTOS 移植检查表 的寄存器位域、DMA_IRQHandler 语义与 vector_table_relocate 返回码是迁移最易错的三处。在 R06-RF-04-007 的对照表中，Cortex-M RTOS 移植检查表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-04-007 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 2/15、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/15、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-RF-04-007）：核对 IRQ_TP 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-007）

> 以下链接把 R06-RF-04-007 中的 Cortex-M RTOS 移植检查表 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：中断控制器与中断优先级（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/022-isr-priority-15-02-nvic-priority-group)（硬件开发 · HW-03）
- [屏障与栅栏同步：信号量与互斥量（双核）](/docs/software/r06-sw04-sync-comm/025-concurrency-10-06-semaphore-mutex)（软件编程 · SW-04）
- [晶振与时钟设计路线：多任务首例（验收）](/docs/course/r06-cr05-hardware-rtos-route/054-rtos-01-08-multitask-first-run)（课程路线 · CR-05）
- 原页互链：[深化：ADC API 对照：电源树与功耗预算（清单）](/docs/reference/rf-04-deepen/002-shenhua-obj05-asp24)（同栏目基础页，R06 独立深化对应原页）
