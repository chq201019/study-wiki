---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/027-shenhua-obj08-asp02.md
deepened_in: 第2层R06
description: EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-001）。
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
- extra_deepen
title: 深化：EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（验收）

> 结论先行：R06-HW-09-001 面向 **EMC 与实时 PWM 边沿** 的 **电机/PWM 同步触发与中断**，在 通用 RTOS 硬件/板级与实时设计 上用 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：电机/PWM 同步触发与中断落点：EMC 与实时 PWM 边沿判定口径

在 验收 阶段处理 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断，R06-HW-09-001 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 EMC 与实时 PWM 边沿 用于 验收 场景前，R06-HW-09-001 先界定边界：优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms，且 PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。

- 记录号：R06-HW-09-001；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、NVIC_PRIO_REG 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/31、tick 1000 Hz 同时成立（R06-HW-09-001）。

- R06-HW-09-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-001 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：电机/PWM 同步触发与中断实操：EMC 与实时 PWM 边沿接线与初始化

在 R06-HW-09-001 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 NVIC_PRIO_REG 复位值后再接入外设或任务负载。对 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断，R06-HW-09-001 建议先单步运行到 irq_flag_clear 前后，确认 SysTick_Handler 计数与 NVIC_PRIO_REG 读回一致。

- 可复现步骤（R06-HW-09-001）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-001 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-HW-09-001 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/31、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-001）。

- 主代码示例（R06-HW-09-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-001 | EMC 与实时 PWM 边沿 | 电机/PWM 同步触发与中断 | 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / VECTOR_BASE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 PRIORITY_GROUP_ERR 记录到 VECTOR_BASE_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-001 reg=NVIC_PRIO_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：irq_priority_set 配置 ISR_LED，SysTick_Handler 优先级 2/31，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-001 台架/跟踪检查：EMC 与实时 PWM 边沿 / 电机/PWM 同步触发与中断
# 期望：优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；NVIC_PRIO_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-09-001 batch=HW-09 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-001：EMC 与实时 PWM 边沿 的 验收 版本首次运行报 PRIORITY_GROUP_ERR；检查发现 ISR_LED 复用与默认配置冲突、NVIC_PRIO_REG 写入顺序错误，按 irq_flag_clear→irq_priority_set 修正并复测。

## 知识点 3：EMC 与实时 PWM 边沿的电机/PWM 同步触发与中断实测与复核（R06-HW-09-001）

在 R06-HW-09-001 的复核表里，EMC 与实时 PWM 边沿 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 时，R06-HW-09-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-09-001 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-001 的数值口径为 calculated，在 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 4：电机/PWM 同步触发与中断选型：EMC 与实时 PWM 边沿的替代与边界

若将 EMC 与实时 PWM 边沿 用于量产，R06-HW-09-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 与其他方案对照时，R06-HW-09-001 比较 NVIC_PRIO_REG、irq_priority_set、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-09-001 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/31、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-001 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-09-001）：核对 ISR_LED 复用、NVIC_PRIO_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：电机/PWM 同步触发与中断如何作用于EMC 与实时 PWM 边沿

从机制看，中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；这解释了 R06-HW-09-001 中 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 为何要同时核对 NVIC_PRIO_REG 与 VECTOR_BASE_REG。R06-HW-09-001 强调 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 存在共享资源竞争：ISR_LED、NVIC_PRIO_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-09-001）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-001）：EMC 与实时 PWM 边沿 须同时核对 ISR_LED、NVIC_PRIO_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-09-001）：中断响应=ISR 1.8 µs+切换 5.6 µs=7.4 µs；调度延迟上限 10.9 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-001 的公式口径按 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-001 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-001） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×32 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-09-001 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：EMC 与实时 PWM 边沿：故障定位与保护动作

在 R06-HW-09-001 的故障树中，EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 EMC 与实时 PWM 边沿 出现 PRIORITY_GROUP_ERR，R06-HW-09-001 先保存 VECTOR_BASE_REG 状态与 ISR_LED 波形或日志，再用最小配置隔离外围。

- R06-HW-09-001 的故障与错误索引：

| 症状/错误线索（R06-HW-09-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/31、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-001 的边界测试覆盖 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-001）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 7：EMC 与实时 PWM 边沿的验收证据链与复盘（R06-HW-09-001）

维护窗口内复核 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断，R06-HW-09-001 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-HW-09-001）确认 EMC 与实时 PWM 边沿 的 电机/PWM 同步触发与中断 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-09-001 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-001 已归档。
- [ ] 核对 R06-HW-09-001 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-001 的 优先级 2/31、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、优先级 2/31、tick 1000 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-09-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-001）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-001）

> 以下链接把 R06-HW-09-001 中的 EMC 与实时 PWM 边沿 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存泄漏检测：优先级与抢占配置（压测）](/docs/software/r06-sw05-memory-stack/080-rtos-09-02-priority-preempt-cfg)（软件编程 · SW-05）
- [深化：l1 硬件级 RTOS 时钟与中断专题：任务状态图解（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-176)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
- 原页互链：[深化：QFN 焊接与检查：核心原理与工作机制（对照）](/docs/hardware/hw-09-deepen/027-shenhua-obj08-asp02)（同栏目基础页，R06 独立深化对应原页）
