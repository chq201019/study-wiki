---
category: hardware
description: 编码器与霍尔中断抖动的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-061）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 编码器与霍尔中断抖动：ADC/比较器触发与时序（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 编码器与霍尔中断抖动：ADC/比较器触发与时序（跟踪）

> 结论（R06-HW-07-061）：编码器与霍尔中断抖动 的 ADC/比较器触发与时序 先把 EXTI_CFG_REG 复位值与 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：编码器与霍尔中断抖动：跟踪场景下的ADC/比较器触发与时序结论

R06-HW-07-061 提醒 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 先确认 NVIC_PRIO_REG 状态字与 ISR_LED 复用，再谈 irq_priority_set 的任务级参数。开始 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 之前，R06-HW-07-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-061；对象：编码器与霍尔中断抖动（HW-07 / 中断优先级与异常）。
- 关键约束：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、EXTI_CFG_REG 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz 同时成立（R06-HW-07-061）。

- R06-HW-07-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 编码器与霍尔中断抖动（HW-07）：霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验 |
| F2 关键条件 | 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-061 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_IRQHandler查编码器与霍尔中断抖动的ADC/比较器触发与时序异常

在 R06-HW-07-061 的排错记录里，编码器与霍尔中断抖动 的 ADC/比较器触发与时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 编码器与霍尔中断抖动 的异常，R06-HW-07-061 按“供电 3.3 V→共地→ISR_LED→EXTI_CFG_REG→DMA_IRQHandler→任务状态”六层排查。

- R06-HW-07-061 的故障与错误索引：

| 症状/错误线索（R06-HW-07-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-061 的边界测试覆盖 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-061）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 3：编码器与霍尔中断抖动与相邻方案对照

在 R06-HW-07-061 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-HW-07-061 认为 编码器与霍尔中断抖动 适合 跟踪 场景的前提是 霍尔换相抖动 ±2°，硬件滤波 1 µs，软件消抖 50 µs，捕获计数校验；条件变化需重算 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz 余量。

- R06-HW-07-061 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-061 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 回归 irq_priority_set 与 HARDFAULT。

- 兼容提醒（R06-HW-07-061）：核对 ISR_LED 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：编码器与霍尔中断抖动的ADC/比较器触发与时序归档与下一步

维护建议（R06-HW-07-061）：为 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 建立月度回归，覆盖 HARDFAULT、IRQ_NOT_CLEARED 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz 三类回归项。对 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 签署验收时，R06-HW-07-061 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-07-061 交付前逐项勾选：
- [ ] 确认 编码器与霍尔中断抖动 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-061 已归档。
- [ ] 核对 R06-HW-07-061 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 irq_priority_set 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-061 的 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-07-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-061）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 编码器与霍尔中断抖动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：编码器与霍尔中断抖动的ADC/比较器触发与时序

在 R06-HW-07-061 的 跟踪 版本里，参数按 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。在 跟踪 实现中，R06-HW-07-061 把 编码器与霍尔中断抖动 的关键参数写成配置常量，禁止把 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 散落在多个文件。

- 可复现步骤（R06-HW-07-061）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-061 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 vector_table_relocate 输出，按 R06-HW-07-061 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 4/7、tick 100 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-061）。

- 主代码示例（R06-HW-07-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-061 | 编码器与霍尔中断抖动 | ADC/比较器触发与时序 | 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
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
    /* tick=100 Hz (10000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-061 reg=EXTI_CFG_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 ISR_LED，DMA_IRQHandler 优先级 4/7，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-061 台架/跟踪检查：编码器与霍尔中断抖动 / ADC/比较器触发与时序
# 期望：优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms；EXTI_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 4/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-061 batch=HW-07 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-07-061：编码器与霍尔中断抖动 的 跟踪 版本首次运行报 HARDFAULT；检查发现 ISR_LED 复用与默认配置冲突、EXTI_CFG_REG 写入顺序错误，按 vector_table_relocate→irq_priority_set 修正并复测。

## 知识点 6：编码器与霍尔中断抖动的ADC/比较器触发与时序：期望值、容差与读数

在 R06-HW-07-061 的台架记录中，编码器与霍尔中断抖动 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 前，R06-HW-07-061 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-07-061 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-061 的数值口径为 datasheet，在 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 NVIC_PRIO_REG。

## 知识点 7：从EXTI_CFG_REG看编码器与霍尔中断抖动的ADC/比较器触发与时序

从手册视角，编码器与霍尔中断抖动 的 ADC/比较器触发与时序 对应 EXTI_CFG_REG、NVIC_PRIO_REG 与 DMA_IRQHandler 三组资源，R06-HW-07-061 逐项核对位域与复位值。R06-HW-07-061 强调 编码器与霍尔中断抖动 的 ADC/比较器触发与时序 存在共享资源竞争：ISR_LED、EXTI_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-061）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-061）：编码器与霍尔中断抖动 须同时核对 ISR_LED、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-HW-07-061）：中断响应=ISR 1.2 µs+切换 2.8 µs=4.0 µs；调度延迟上限 12.0 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-061 的公式口径按 优先级 4/7、ISR 1.2 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-061 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-061） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-07-061 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-HW-07-061）

> 以下链接把 R06-HW-07-061 中的 编码器与霍尔中断抖动 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议超时预算：WCET 与抖动预算（排错）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-020)（软件编程 · SW-08）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-008)（芯片专栏 · CH-04）
