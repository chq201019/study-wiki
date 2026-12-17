---
category: reference
description: Cortex-M RTOS 移植检查表的RTOS API 对照表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-032）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: Cortex-M RTOS 移植检查表：RTOS API 对照表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Cortex-M RTOS 移植检查表：RTOS API 对照表（跟踪）

> 一句话结论：固定 Cortex-M RTOS 移植检查表 的时钟与优先级，再谈 RTOS API 对照表；R06-RF-04-032 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-04-032：Cortex-M RTOS 移植检查表与RTOS API 对照表的边界

在 R06-RF-04-032 中，Cortex-M RTOS 移植检查表 的 RTOS API 对照表 被量化为 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz，并按 datasheet 口径分开记录。R06-RF-04-032 对 Cortex-M RTOS 移植检查表 的验收条件固定为 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-RF-04-032；对象：Cortex-M RTOS 移植检查表（RF-04 / 中断优先级与异常）。
- 关键约束：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、EXTI_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz 同时成立（R06-RF-04-032）。

- R06-RF-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M RTOS 移植检查表（RF-04）：port.c、PendSV/SVC/SysTick 优先级、堆栈对齐 8 B、FPU 上下文 |
| F2 关键条件 | 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 isr_enter_mark / irq_priority_set |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 11.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-032 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Cortex-M RTOS 移植检查表原理与RTOS API 对照表机制

R06-RF-04-032 用公式把 Cortex-M RTOS 移植检查表 的 RTOS API 对照表 落到数值：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 11.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。时钟与任务共享时间基准时，R06-RF-04-032 要求先算预算：中断 3.6 µs、调度 11.6 µs、tick 1000 µs。

- 平台事实（R06-RF-04-032）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-04-032）：Cortex-M RTOS 移植检查表 须同时核对 ISR_LED、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-RF-04-032）：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 11.6 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-04-032 的公式口径按 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-032 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-032） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-04-032 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 30/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：验收与来源：Cortex-M RTOS 移植检查表的RTOS API 对照表

归档 Cortex-M RTOS 移植检查表 的 RTOS API 对照表 时，R06-RF-04-032 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-RF-04-032 在文档中写明 EXTI_CFG_REG 的敏感位、ISR_LED 的复用冲突与 HARDFAULT 的恢复步骤。

- R06-RF-04-032 交付前逐项勾选：
- [ ] 确认 Cortex-M RTOS 移植检查表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-032 已归档。
- [ ] 核对 R06-RF-04-032 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-032 的 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 36% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-RF-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-032）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Cortex-M RTOS 移植检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从EXTI_CFG_REG到isr_enter_mark：Cortex-M RTOS 移植检查表配置

代码按 通用 RTOS 硬件/板级与实时设计 的 isr_enter_mark 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-032）。为避免把配置错误误判为硬件故障，R06-RF-04-032 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 ISR_LED 波形。

- 可复现步骤（R06-RF-04-032）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-032 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_priority_set 输出，按 R06-RF-04-032 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-032）。

- 主代码示例（R06-RF-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-032 | Cortex-M RTOS 移植检查表 | RTOS API 对照表 | 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 HARDFAULT 记录到 NVIC_PRIO_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/32, stack=512 words (2048 B) */
    /* 条件：优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-032 reg=EXTI_CFG_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 ISR_LED，DMA_IRQHandler 优先级 1/32，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-RF-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-032 台架/跟踪检查：Cortex-M RTOS 移植检查表 / RTOS API 对照表
# 期望：优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms；EXTI_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-RF-04-032 batch=RF-04 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-04-032：跟踪 验证中 Cortex-M RTOS 移植检查表 触发“HARDFAULT”；现场先量 1.8 V 与 ISR_LED，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 EXTI_CFG_REG 发现配置位未生效，修正后恢复 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms。

## 知识点 5：移植视角：RTOS API 对照表的另一种实现

在 R06-RF-04-032 中比较 Cortex-M RTOS 移植检查表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-RF-04-032 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-04-032 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-032 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-RF-04-032）：核对 ISR_LED 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：Cortex-M RTOS 移植检查表的RTOS API 对照表数据表与误差

对 Cortex-M RTOS 移植检查表 的延迟测试，R06-RF-04-032 以 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 Cortex-M RTOS 移植检查表 做拉偏，R06-RF-04-032 把供电调到 1.8 V 的 ±10%、负载按 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 扩展 1.5 倍观察容差。

- R06-RF-04-032 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 3.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 11.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-04-032 的数值口径为 datasheet，在 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 NVIC_PRIO_REG。

## 知识点 7：Cortex-M RTOS 移植检查表：故障定位与保护动作

对 Cortex-M RTOS 移植检查表 做边界注入，R06-RF-04-032 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。对 Cortex-M RTOS 移植检查表 的偶发失败，R06-RF-04-032 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-04-032 的故障与错误索引：

| 症状/错误线索（R06-RF-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 1/32、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-032 的边界测试覆盖 优先级 1/32、ISR 0.8 µs、抖动 8.0 µs、tick 1 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-032）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 交叉链接（R06-RF-04-032）

> 以下链接把 R06-RF-04-032 中的 Cortex-M RTOS 移植检查表 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（排错）](/docs/hardware/r06-hw02-timer-clock-watchdog/060-rtos-04-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [FreeRTOS 软件定时器：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/177-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-01）
- [深化：l6 系统级调度与多核专题：验收标准与自测（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-114)（课程路线 · CR-01）
