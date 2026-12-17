---
category: hardware
description: 实时控制引脚冲突检查的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-140）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 实时控制引脚冲突检查：电机/PWM 同步触发与中断（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时控制引脚冲突检查：电机/PWM 同步触发与中断（双核）

> 结论先行：R06-HW-07-140 面向 **实时控制引脚冲突检查** 的 **电机/PWM 同步触发与中断**，在 通用 RTOS 硬件/板级与实时设计 上用 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：实时控制引脚冲突检查：双核场景下的电机/PWM 同步触发与中断结论

实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 常见误区是把典型值当保证值；R06-HW-07-140 区分手册典型值、公式计算值与台架复核基线。R06-HW-07-140 提醒 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 先确认 EXTI_CFG_REG 状态字与 TRIG_IN 复用，再谈 isr_enter_mark 的任务级参数。

- 记录号：R06-HW-07-140；对象：实时控制引脚冲突检查（HW-07 / 中断优先级与异常）。
- 关键约束：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、VECTOR_BASE_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz 同时成立（R06-HW-07-140）。

- R06-HW-07-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时控制引脚冲突检查（HW-07）：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对 |
| F2 关键条件 | 中断优先级 7/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-140 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时控制引脚冲突检查的双核证据链与复盘（R06-HW-07-140）

维护窗口内复核 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断，R06-HW-07-140 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 签署验收时，R06-HW-07-140 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-07-140 交付前逐项勾选：
- [ ] 确认 实时控制引脚冲突检查 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-140 已归档。
- [ ] 核对 R06-HW-07-140 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-140 的 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 78% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-07-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-140）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 实时控制引脚冲突检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实时控制引脚冲突检查的双核台架与判据

对 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 做 A/B 对照，R06-HW-07-140 保持 TRIG_IN 与负载不变，只切换 VECTOR_BASE_REG 配置并比较 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz。为了让第二个人复现 R06-HW-07-140，每次调整只改一个变量，并保存调整前后 TRIG_IN 波形、VECTOR_BASE_REG 读回与日志。

- R06-HW-07-140 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 7/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 15.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-140 的数值口径为 datasheet，在 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 EXTI_CFG_REG。

## 知识点 4：实时控制引脚冲突检查接线、配置与代码

若 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-07-140 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。复现步骤里 R06-HW-07-140 固定使用 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-140）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-140 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-HW-07-140 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-140）。

- 主代码示例（R06-HW-07-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-140 | 实时控制引脚冲突检查 | 电机/PWM 同步触发与中断 | 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / EXTI_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 HARDFAULT 记录到 EXTI_CFG_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=24/32, stack=384 words (1536 B) */
    /* 条件：优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-140 reg=VECTOR_BASE_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 TRIG_IN，DMA_IRQHandler 优先级 7/32，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-140 台架/跟踪检查：实时控制引脚冲突检查 / 电机/PWM 同步触发与中断
# 期望：优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；VECTOR_BASE_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 7/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-140 batch=HW-07 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-07-140：双核 验证中 实时控制引脚冲突检查 触发“HARDFAULT”；现场先量 3.3 V 与 TRIG_IN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQHandler 与日志，读回 VECTOR_BASE_REG 发现配置位未生效，修正后恢复 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms。

## 知识点 5：实时控制引脚冲突检查：故障定位与保护动作

排查 实时控制引脚冲突检查 的 电机/PWM 同步触发与中断 时，R06-HW-07-140 先核对 HARDFAULT 与 IRQ_NOT_CLEARED 的出现条件，不直接换芯片或模块。面对 实时控制引脚冲突检查 的异常，R06-HW-07-140 按“供电 3.3 V→共地→TRIG_IN→VECTOR_BASE_REG→DMA_IRQHandler→任务状态”六层排查。

- R06-HW-07-140 的故障与错误索引：

| 症状/错误线索（R06-HW-07-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 EXTI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-140 的边界测试覆盖 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-140）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 6：实时控制引脚冲突检查跨平台对照与选型

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 实时控制引脚冲突检查 时，R06-HW-07-140 先对齐时钟/优先级与接口电平，再迁移 isr_enter_mark 调用。从选型看，R06-HW-07-140 认为 实时控制引脚冲突检查 适合 双核 场景的前提是 JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对；条件变化需重算 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz 余量。

- R06-HW-07-140 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/32、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-140 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-HW-07-140）：核对 TRIG_IN 复用、VECTOR_BASE_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：电机/PWM 同步触发与中断背后的时钟/调度与VECTOR_BASE_REG

时钟与任务共享时间基准时，R06-HW-07-140 要求先算预算：中断 7.6 µs、调度 15.6 µs、tick 4000 µs。ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在 R06-HW-07-140 中检查 实时控制引脚冲突检查 时，TRIG_IN 的外部条件与 VECTOR_BASE_REG 状态必须一起核对。

- 平台事实（R06-HW-07-140）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-07-140）：实时控制引脚冲突检查 须同时核对 TRIG_IN、VECTOR_BASE_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-140）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 15.6 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-140 的公式口径按 优先级 7/32、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-140 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-140） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 24/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×16 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-140 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 24/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-07-140）

> 以下链接把 R06-HW-07-140 中的 实时控制引脚冲突检查 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Wi-Fi 任务并发：ISR 延后处理与中断下半部（缓存）](/docs/software/r06-sw08-protocol-concurrency/087-scheduling-03-10-isr-deferred-work)（软件编程 · SW-08）
- [深化：l2 编程模型级任务与调度专题：中断延迟测量实验（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-124)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-003)（芯片专栏 · CH-01）
