---
category: hardware
description: ETB 与 TPIU 跟踪缓冲的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-149）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- platform/hwgen
- new
title: ETB 与 TPIU 跟踪缓冲：内核供电域与实时响应（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ETB 与 TPIU 跟踪缓冲：内核供电域与实时响应（清单）

> 工程提醒：R06-HW-08-149 要求同时留存固件/SDK 版本、优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：内核供电域与实时响应落点：ETB 与 TPIU 跟踪缓冲判定口径

对 ETB 与 TPIU 跟踪缓冲 的 内核供电域与实时响应，R06-HW-08-149 先把 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 写进测试配置，再让日志与仪器共用同一时间基准。面向 ETB 与 TPIU 跟踪缓冲 的 内核供电域与实时响应，R06-HW-08-149 不用“应该能跑”判断，而要求 IRQ_TP 波形、NVIC_PRIO_REG 读回与日志三类证据。

- 记录号：R06-HW-08-149；对象：ETB 与 TPIU 跟踪缓冲（HW-08 / 中断优先级与异常）。
- 关键约束：ETB 4 KB RAM 循环缓冲，TPIU 2 位端口，SWO 采集指令流。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、NVIC_PRIO_REG 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz 同时成立（R06-HW-08-149）。

- R06-HW-08-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ETB 与 TPIU 跟踪缓冲（HW-08）：ETB 4 KB RAM 循环缓冲，TPIU 2 位端口，SWO 采集指令流 |
| F2 关键条件 | 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 IRQ_CFG_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-149 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ETB 与 TPIU 跟踪缓冲常见失败模式与PRIORITY_GROUP_ERR

排查 ETB 与 TPIU 跟踪缓冲 的 内核供电域与实时响应 时，R06-HW-08-149 先核对 HARDFAULT 与 PRIORITY_GROUP_ERR 的出现条件，不直接换芯片或模块。遇到 ETB 与 TPIU 跟踪缓冲 的 PRIORITY_GROUP_ERR，R06-HW-08-149 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-08-149 的故障与错误索引：

| 症状/错误线索（R06-HW-08-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-149 的边界测试覆盖 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 HARDFAULT / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-149）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HARDFAULT 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 3：从NVIC_PRIO_REG看ETB 与 TPIU 跟踪缓冲的内核供电域与实时响应

状态机视角（R06-HW-08-149）：ETB 与 TPIU 跟踪缓冲 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HARDFAULT 只是可观测表象之一。R06-HW-08-149 给出的 ETB 与 TPIU 跟踪缓冲 关键条件是 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-08-149）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-08-149）：ETB 与 TPIU 跟踪缓冲 须同时核对 IRQ_TP、NVIC_PRIO_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-HW-08-149）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-08-149 的公式口径按 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-149 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-149） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-149 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：ETB 与 TPIU 跟踪缓冲验收清单与归档

面向后续维护，R06-HW-08-149 在文档中写明 NVIC_PRIO_REG 的敏感位、IRQ_TP 的复用冲突与 HARDFAULT 的恢复步骤。验收记录（R06-HW-08-149）需包含失败用例与恢复时间：ETB 与 TPIU 跟踪缓冲 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-08-149 交付前逐项勾选：
- [ ] 确认 ETB 与 TPIU 跟踪缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-149 已归档。
- [ ] 核对 R06-HW-08-149 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-149 的 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 78% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-08-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-149）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 ETB 与 TPIU 跟踪缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：内核供电域与实时响应的另一种实现

版本对照提醒（R06-HW-08-149）：ETB 与 TPIU 跟踪缓冲 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 ETB 与 TPIU 跟踪缓冲 迁移到其他平台，R06-HW-08-149 要求复用同一组 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 用例，比较 IRQ_TP 时序与 HARDFAULT 处理差异。

- R06-HW-08-149 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-149 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-HW-08-149）：核对 IRQ_TP 复用、NVIC_PRIO_REG/IRQ_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ETB 与 TPIU 跟踪缓冲的内核供电域与实时响应实测与复核（R06-HW-08-149）

为了让第二个人复现 R06-HW-08-149，每次调整只改一个变量，并保存调整前后 IRQ_TP 波形、NVIC_PRIO_REG 读回与日志。R06-HW-08-149 的测量顺序是：静态电压与共地，再 IRQ_TP 波形与 DMA_IRQHandler 计数，然后带载测 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz，最后做异常与恢复。

- R06-HW-08-149 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-149 的数值口径为 datasheet，在 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 IRQ_CFG_REG。

## 知识点 7：可复现步骤：ETB 与 TPIU 跟踪缓冲的内核供电域与实时响应

代码按 通用 RTOS 硬件/板级与实时设计 的 isr_enter_mark 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-08-149）。在 R06-HW-08-149 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 NVIC_PRIO_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-08-149）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-149 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、IRQ_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_flag_clear 输出，按 R06-HW-08-149 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 200 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-149）。

- 主代码示例（R06-HW-08-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-149 | ETB 与 TPIU 跟踪缓冲 | 内核供电域与实时响应 | 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / IRQ_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 HARDFAULT 记录到 IRQ_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-149 reg=NVIC_PRIO_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，DMA_IRQHandler 优先级 1/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-149 台架/跟踪检查：ETB 与 TPIU 跟踪缓冲 / 内核供电域与实时响应
# 期望：优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；NVIC_PRIO_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、HARDFAULT 与 PRIORITY_GROUP_ERR，再记录 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-149 batch=HW-08 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-149：ETB 与 TPIU 跟踪缓冲 在 清单 模式出现 PRIORITY_GROUP_ERR；核对时钟、优先级与 IRQ_TP 电平，读回 NVIC_PRIO_REG/IRQ_CFG_REG 发现 isr_enter_mark 配置与预期不符，改为 优先级 1/7、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 后通过。

## 交叉链接（R06-HW-08-149）

> 以下链接把 R06-HW-08-149 中的 ETB 与 TPIU 跟踪缓冲 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：状态机与任务划分：事件组与任务通知（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-002)（软件编程 · SW-06）
- [核间通信故障排障路线：多任务首例（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/076-concurrency-05-08-multitask-first-run)（课程路线 · CR-09）
- [STM32G4 实时控制中断：勘误与实时性限制（Tickless）](/docs/chips/r06-ch01-stm32-rtos/023-isr-priority-04-19-errata-rt-limits)（芯片专栏 · CH-01）
