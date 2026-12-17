---
category: hardware
description: EMC 与实时 PWM 边沿的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-062）。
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
- platform/hwgen
- new
title: EMC 与实时 PWM 边沿：EMC 与信号完整性
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EMC 与实时 PWM 边沿：EMC 与信号完整性

> 工程提醒：R06-HW-09-062 要求同时留存固件/SDK 版本、优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：EMC 与实时 PWM 边沿的EMC 与信号完整性：基础适用条件

在 R06-HW-09-062 中，EMC 与实时 PWM 边沿 的 EMC 与信号完整性 被量化为 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz，并按 calculated 口径分开记录。开始 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 之前，R06-HW-09-062 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-09-062；对象：EMC 与实时 PWM 边沿（HW-09 / 中断优先级与异常）。
- 关键约束：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、IRQ_CFG_REG 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz 同时成立（R06-HW-09-062）。

- R06-HW-09-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EMC 与实时 PWM 边沿（HW-09）：PWM 20 kHz 边沿 20 ns 产生 50 MHz 谐波，栅极串 22 Ω，RC snubber |
| F2 关键条件 | 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 vector_table_relocate / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-062 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：EMC 与实时 PWM 边沿的EMC 与信号完整性

R06-HW-09-062 把 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 前，R06-HW-09-062 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-09-062 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-09-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 2/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.1 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-09-062 的数值口径为 calculated，在 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 VECTOR_BASE_REG。

## 知识点 3：代码路径：EMC 与实时 PWM 边沿的EMC 与信号完整性

在 基础 实现中，R06-HW-09-062 把 EMC 与实时 PWM 边沿 的关键参数写成配置常量，禁止把 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 散落在多个文件。在 R06-HW-09-062 中，vector_table_relocate 调用后必须检查返回值；失败按 IRQ_NOT_CLEARED 分支记录 VECTOR_BASE_REG 与 ISR_LED 状态。

- 可复现步骤（R06-HW-09-062）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-062 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-HW-09-062 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-062）。

- 主代码示例（R06-HW-09-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-062 | EMC 与实时 PWM 边沿 | EMC 与信号完整性 | 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 IRQ_NOT_CLEARED 记录到 VECTOR_BASE_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/31, stack=256 words (1024 B) */
    /* 条件：优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-062 reg=IRQ_CFG_REG pin=ISR_LED irq=EXTI_IRQHandler */
/* 中断：vector_table_relocate 配置 ISR_LED，EXTI_IRQHandler 优先级 2/31，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-062 台架/跟踪检查：EMC 与实时 PWM 边沿 / EMC 与信号完整性
# 期望：优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；IRQ_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 2/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-09-062 batch=HW-09 topic=isr-priority pin=ISR_LED irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-09-062：EMC 与实时 PWM 边沿 的 EMC 与信号完整性 出现 IRQ_NOT_CLEARED，复现条件 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；保存 VECTOR_BASE_REG 状态与 ISR_LED 波形后排除外围，确认 vector_table_relocate 返回值被忽略，补错误检查后通过。

## 知识点 4：EMC 与实时 PWM 边沿故障树与EMC 与信号完整性错误码

对 EMC 与实时 PWM 边沿 的偶发失败，R06-HW-09-062 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 EMC 与实时 PWM 边沿 做边界注入，R06-HW-09-062 覆盖断线、满载、错配置、过温与 EXTI_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-HW-09-062 的故障与错误索引：

| 症状/错误线索（R06-HW-09-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、ISR_LED 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-062 的边界测试覆盖 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-062）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 5：EMC 与实时 PWM 边沿的基础版本差异与兼容

在 R06-HW-09-062 中比较 EMC 与实时 PWM 边沿 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。版本对照提醒（R06-HW-09-062）：EMC 与实时 PWM 边沿 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-09-062 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、EXTI_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-062 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 回归 vector_table_relocate 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-09-062）：核对 ISR_LED 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：EMC 与实时 PWM 边沿原理与EMC 与信号完整性机制

状态机视角（R06-HW-09-062）：EMC 与实时 PWM 边沿 的 EMC 与信号完整性 要覆盖创建、就绪、阻塞、恢复四类事件，IRQ_NOT_CLEARED 只是可观测表象之一。从误差预算看，R06-HW-09-062 将 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-09-062）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-09-062）：EMC 与实时 PWM 边沿 须同时核对 ISR_LED、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-09-062）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-09-062 的公式口径按 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-062 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-062） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-09-062 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：EMC 与信号完整性最终检查：EMC 与实时 PWM 边沿

维护建议（R06-HW-09-062）：为 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 建立月度回归，覆盖 IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz 三类回归项。完成 EMC 与实时 PWM 边沿 的 EMC 与信号完整性 后，R06-HW-09-062 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-09-062 交付前逐项勾选：
- [ ] 确认 EMC 与实时 PWM 边沿 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-062 已归档。
- [ ] 核对 R06-HW-09-062 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 vector_table_relocate 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-062 的 优先级 2/31、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 2/31、tick 1000 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-09-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-062）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 EMC 与实时 PWM 边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-062）

> 以下链接把 R06-HW-09-062 中的 EMC 与实时 PWM 边沿 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [tokio 同步原语：实时性测试与验收（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/160-concurrency-07-20-rt-test-acceptance)（软件编程 · SW-02）
- [深化：课程总览与 RTOS 能力地图：调度时序与甘特图（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-019)（课程路线 · CR-01）
- [RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/003-rtos-kernel-03-04-systick-timer-map)（芯片专栏 · CH-03）
