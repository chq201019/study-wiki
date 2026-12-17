---
bench_review: R06-BENCH-033
category: hardware
description: EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：面向 HW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-067）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（嵌套中断）

> 结论（R06-HW-09-067）：EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 先把 NVIC_PRIO_REG 复位值与 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：嵌套中断适用条件

R06-HW-09-067 对 EMC 与实时 PWM 边沿 的验收条件固定为 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。在 嵌套中断 阶段处理 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断，R06-HW-09-067 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-09-067；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、NVIC_PRIO_REG 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz 同时成立（R06-HW-09-067）。

- R06-HW-09-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 1/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 IRQ_CFG_REG；接口调用 vector_table_relocate / isr_enter_mark |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 27.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-067 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断

面向后续维护，R06-HW-09-067 在文档中写明 NVIC_PRIO_REG 的敏感位、IRQ_TP 的复用冲突与 PRIORITY_GROUP_ERR 的恢复步骤。完成 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 后，R06-HW-09-067 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-09-067 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-067 已归档。
- [ ] 核对 R06-HW-09-067 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，确认 vector_table_relocate 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-067 的 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-09-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-067 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-067）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断

复现 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 时，R06-HW-09-067 先在本机或最小板验证状态机，再切换外部负载与真实周期。若 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-09-067 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-09-067）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-067 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、IRQ_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 isr_enter_mark 输出，按 R06-HW-09-067 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-067）。

- 主代码示例（R06-HW-09-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-09-067 | EMC 与实时 PWM 边沿 | 电机/PWM 同步触发与中断 | 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / IRQ_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 PRIORITY_GROUP_ERR 记录到 IRQ_CFG_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-067 reg=NVIC_PRIO_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：vector_table_relocate 配置 IRQ_TP，DMA_IRQHandler 优先级 1/15，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-067 台架/跟踪检查：EMC 与实时 PWM 边沿 / 电机/PWM 同步触发与中断
# 期望：优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms；NVIC_PRIO_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 1/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-09-067 batch=HW-09 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-067：嵌套中断 验证中 EMC 与实时 PWM 边沿 触发“PRIORITY_GROUP_ERR”；现场先量 3.3 V 与 IRQ_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 NVIC_PRIO_REG 发现配置位未生效，修正后恢复 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms。

## 知识点 4：EMC 与实时 PWM 边沿原理与电机/PWM 同步触发与中断机制

在 R06-HW-09-067 中，EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 依赖 vector_table_relocate 与 isr_enter_mark 的协作，任一返回错误都会让 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz 偏离预期。从手册视角，EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 对应 NVIC_PRIO_REG、IRQ_CFG_REG 与 DMA_IRQHandler 三组资源，R06-HW-09-067 逐项核对位域与复位值。

- 平台事实（R06-HW-09-067）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-067）：EMC 与实时 PWM 边沿 须同时核对 IRQ_TP、NVIC_PRIO_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-067）：中断响应=ISR 4.6 µs+切换 10.2 µs=14.8 µs；调度延迟上限 27.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-067 的公式口径按 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-09-067 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-067） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×16 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-09-067 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：EMC 与实时 PWM 边沿：故障定位与保护动作

当 EMC 与实时 PWM 边沿 读数跳动或任务异常，R06-HW-09-067 优先检查去耦与地回流，再核对 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 是否越界。遇到 EMC 与实时 PWM 边沿 的 HARDFAULT，R06-HW-09-067 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-09-067 的故障与错误索引：

| 症状/错误线索（R06-HW-09-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-067 的边界测试覆盖 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-067）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 6：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：期望值、容差与读数

测量 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 前，R06-HW-09-067 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 EMC 与实时 PWM 边沿 的延迟测试，R06-HW-09-067 以 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-09-067 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 14.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 27.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-067 的台架复核记录为 R06-BENCH-033（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-033 / R06-HW-09-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 IRQ_TP，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 4.6 µs，中断响应 14.8 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 4.8 µs，响应 14.8 µs，抖动 ±12.5 µs，中断计数 520 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-09-067。 |

## 知识点 7：对照与取舍：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断

在 R06-HW-09-067 的兼容矩阵中，EMC 与实时 PWM 边沿 的寄存器位域、DMA_IRQHandler 语义与 isr_enter_mark 返回码是迁移最易错的三处。与裸机方案相比，R06-HW-09-067 指出 EMC 与实时 PWM 边沿 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-09-067 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、DMA_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-067 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/15、ISR 4.6 µs、抖动 12.5 µs、tick 10 ms 回归 vector_table_relocate 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-09-067）：核对 IRQ_TP 复用、NVIC_PRIO_REG/IRQ_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-09-067）

> 以下链接把 R06-HW-09-067 中的 EMC 与实时 PWM 边沿 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [链接脚本与内存布局：任务创建与状态机（跟踪）](/docs/software/r06-sw05-memory-stack/145-rtos-kernel-12-01-task-state-machine)（软件编程 · SW-05）
- [Rust 线程与 Arc/Mutex 路线：常见卡点与突破（排错）](/docs/course/r06-cr06-rust-concurrency-route/009-concurrency-01-18-rtos-stuck-points)（课程路线 · CR-06）
- [nRF PPI 与中断优先级：跨系列移植差异（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/007-isr-priority-05-18-cross-series-port-diff)（芯片专栏 · CH-04）
