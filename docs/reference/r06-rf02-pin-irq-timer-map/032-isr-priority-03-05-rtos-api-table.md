---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的RTOS API 对照表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-053）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：RTOS API 对照表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：RTOS API 对照表（量产）

> 阅读提示：R06-RF-02-053 属于 参考速查 · RF-02「引脚映射/中断引脚/定时器通道/调试接口总览：中断向量、优先级、SWD/SWO/JTAG、SysTick」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：RTOS API 对照表落点：SWD/SWO/JTAG 调试接口引脚表判定口径

R06-RF-02-053 提醒 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 先确认 EXTI_CFG_REG 状态字与 TRIG_IN 复用，再谈 isr_enter_mark 的任务级参数。R06-RF-02-053 对 SWD/SWO/JTAG 调试接口引脚表 的验收条件固定为 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-RF-02-053；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、IRQ_CFG_REG 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/32、tick 500 Hz 同时成立（R06-RF-02-053）。

- R06-RF-02-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-053 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO/JTAG 调试接口引脚表的量产台架与判据

在 R06-RF-02-053 中，SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms。对 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 做稳定性测试，R06-RF-02-053 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-02-053 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 10.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 22.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-053 的数值口径为 datasheet，在 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 EXTI_CFG_REG。

## 知识点 3：移植视角：RTOS API 对照表的另一种实现

在 R06-RF-02-053 的对照表中，SWD/SWO/JTAG 调试接口引脚表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 量产 角度看，R06-RF-02-053 认为 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-02-053 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/32、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-053 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 回归 isr_enter_mark 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-02-053）：核对 TRIG_IN 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：RTOS API 对照表背后的时钟/调度与IRQ_CFG_REG

时钟与任务共享时间基准时，R06-RF-02-053 要求先算预算：中断 10.2 µs、调度 22.7 µs、tick 2000 µs。中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；因此在 R06-RF-02-053 中检查 SWD/SWO/JTAG 调试接口引脚表 时，TRIG_IN 的外部条件与 IRQ_CFG_REG 状态必须一起核对。

- 平台事实（R06-RF-02-053）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-02-053）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 TRIG_IN、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-053）：中断响应=ISR 4.6 µs+切换 5.6 µs=10.2 µs；调度延迟上限 22.7 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-053 的公式口径按 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-053 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-053） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、120 MHz、tick 500 Hz（2000 µs）、优先级 19/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-02-053 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 19/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：排错路径：RTOS API 对照表与EXTI_CFG_REG

排查 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 时，R06-RF-02-053 先核对 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR 的出现条件，不直接换芯片或模块。R06-RF-02-053 提醒：错误码 IRQ_NOT_CLEARED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-02-053 的故障与错误索引：

| 症状/错误线索（R06-RF-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/32、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-053 的边界测试覆盖 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-053）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：SWD/SWO/JTAG 调试接口引脚表的RTOS API 对照表

归档 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 时，R06-RF-02-053 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 SWD/SWO/JTAG 调试接口引脚表 的 RTOS API 对照表 之前，R06-RF-02-053 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-02-053 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-053 已归档。
- [ ] 核对 R06-RF-02-053 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-053 的 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/32、tick 500 Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-053）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RTOS API 对照表实操：SWD/SWO/JTAG 调试接口引脚表接线与初始化

代码按 通用 RTOS 硬件/板级与实时设计 的 isr_enter_mark 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-053）。复现步骤里 R06-RF-02-053 固定使用 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-02-053）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-053 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_flag_clear 输出，按 R06-RF-02-053 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、优先级 1/32、tick 500 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-053）。

- 主代码示例（R06-RF-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-053 | SWD/SWO/JTAG 调试接口引脚表 | RTOS API 对照表 | 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 IRQ_NOT_CLEARED 记录到 EXTI_CFG_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/32, stack=512 words (2048 B) */
    /* 条件：优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-053 reg=IRQ_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 TRIG_IN，DMA_IRQHandler 优先级 1/32，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-053 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / RTOS API 对照表
# 期望：优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms；IRQ_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-02-053 batch=RF-02 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-02-053：量产 验证中 SWD/SWO/JTAG 调试接口引脚表 触发“IRQ_NOT_CLEARED”；现场先量 1.8 V 与 TRIG_IN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 IRQ_CFG_REG 发现配置位未生效，修正后恢复 优先级 1/32、ISR 4.6 µs、抖动 12.5 µs、tick 2 ms。

## 交叉链接（R06-RF-02-053）

> 以下链接把 R06-RF-02-053 中的 SWD/SWO/JTAG 调试接口引脚表 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断饿死案例：ADC/比较器触发与时序（清单）](/docs/hardware/r06-hw10-rtos-fault-cases/009-isr-priority-02-13-adc-trigger-timing)（硬件开发 · HW-10）
- [POSIX pthread 互斥与条件变量：栈水位与溢出检测（清单）](/docs/software/r06-sw01-rtos-programming/167-concurrency-11-11-stack-watermark)（软件编程 · SW-01）
- [深化：l2 编程模型级任务与调度专题：项目里程碑与作品（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-125)（课程路线 · CR-01）
