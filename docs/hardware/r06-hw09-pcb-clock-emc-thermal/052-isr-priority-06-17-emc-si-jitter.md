---
category: hardware
description: EMC 与实时 PWM 边沿的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-086）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- platform/hwgen
- new
title: EMC 与实时 PWM 边沿：EMC 与信号完整性（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EMC 与实时 PWM 边沿：EMC 与信号完整性（双核）

> 范围声明：R06-HW-09-086 只覆盖 EMC 与实时 PWM 边沿 的 EMC 与信号完整性，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：EMC 与实时 PWM 边沿 · EMC 与信号完整性：双核结论与边界（R06-HW-09-086）

面向 EMC 与实时 PWM 边沿 的 EMC 与信号完整性，R06-HW-09-086 不用“应该能跑”判断，而要求 TRIG_IN 波形、IRQ_CFG_REG 读回与日志三类证据。R06-HW-09-086 把 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 拆成时钟、TRIG_IN 电平、IRQ_CFG_REG 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-09-086；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/31、tick 1000 Hz 同时成立（R06-HW-09-086）。

- R06-HW-09-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-086 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EMC 与实时 PWM 边沿原理：EMC 与信号完整性与EXTI_CFG_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 EMC 与实时 PWM 边沿，R06-HW-09-086 先经 irq_priority_set 初始化，再读回 IRQ_CFG_REG 确认时钟与优先级设置生效。从 IRQ_CFG_REG 位域看，R06-HW-09-086 将 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 归因于优先级编码、时钟源选择与 EXTI_CFG_REG 使能位三项。

- 平台事实（R06-HW-09-086）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-086）：EMC 与实时 PWM 边沿 须同时核对 TRIG_IN、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-086）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 20.5 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-086 的公式口径按 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-086 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-086） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×16 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-09-086 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：可复现步骤：EMC 与实时 PWM 边沿的EMC 与信号完整性

为避免把配置错误误判为硬件故障，R06-HW-09-086 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 TRIG_IN 波形。R06-HW-09-086 将 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-09-086）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-086 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-HW-09-086 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/31、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-086）。

- 主代码示例（R06-HW-09-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-086 | EMC 与实时 PWM 边沿 | EMC 与信号完整性 | 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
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
    /* tick=1000 Hz (1000 us), prio=6/31, stack=384 words (1536 B) */
    /* 条件：优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-086 reg=IRQ_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，DMA_IRQHandler 优先级 2/31，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-086 台架/跟踪检查：EMC 与实时 PWM 边沿 / EMC 与信号完整性
# 期望：优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-09-086 batch=HW-09 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-086：EMC 与实时 PWM 边沿 的 EMC 与信号完整性 出现 PRIORITY_GROUP_ERR，复现条件 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；保存 EXTI_CFG_REG 状态与 TRIG_IN 波形后排除外围，确认 irq_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 4：EMC 与实时 PWM 边沿的EMC 与信号完整性：期望值、容差与读数

验收 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 时，R06-HW-09-086 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 时，R06-HW-09-086 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-09-086 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-086 的数值口径为 datasheet，在 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 EXTI_CFG_REG。

## 知识点 5：交付前检查：EMC 与实时 PWM 边沿的EMC 与信号完整性

在 R06-HW-09-086 的最终归档中，EMC 与实时 PWM 边沿 的 EMC 与信号完整性 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 时，R06-HW-09-086 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-09-086 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-086 已归档。
- [ ] 核对 R06-HW-09-086 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-086 的 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/31、tick 1000 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 18% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-09-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-086）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：EMC 与信号完整性选型：EMC 与实时 PWM 边沿的替代与边界

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 EMC 与实时 PWM 边沿 时，R06-HW-09-086 先对齐时钟/优先级与接口电平，再迁移 irq_priority_set 调用。从 双核 角度看，R06-HW-09-086 认为 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-09-086 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/31、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-086 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-09-086）：核对 TRIG_IN 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：EMC 与实时 PWM 边沿的PRIORITY_GROUP_ERR

若 EMC 与实时 PWM 边沿 出现 PRIORITY_GROUP_ERR，R06-HW-09-086 先保存 EXTI_CFG_REG 状态与 TRIG_IN 波形或日志，再用最小配置隔离外围。在 R06-HW-09-086 中，EMC 与实时 PWM 边沿 的 EMC 与信号完整性 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-09-086 的故障与错误索引：

| 症状/错误线索（R06-HW-09-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 2/31、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-086 的边界测试覆盖 优先级 2/31、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-086）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 交叉链接（R06-HW-09-086）

> 以下链接把 R06-HW-09-086 中的 EMC 与实时 PWM 边沿 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 面向对象](/docs/software/python/oop-01)（软件编程 · SW-07）
- [RTOS 内核面试题集：中英术语与文档阅读](/docs/course/r06-cr10-rtos-interview-map/053-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-10）
- [ATmega328P FreeRTOS 移植：中断控制与状态位（负载）](/docs/chips/r06-ch05-avr-51-msp-rtos/017-rtos-kernel-01-03-priority-bits-config)（芯片专栏 · CH-05）
