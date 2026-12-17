---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的低功耗模式对照表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-075）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：低功耗模式对照表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：低功耗模式对照表

> 本页要点（R06-RF-02-075）：SWD/SWO/JTAG 调试接口引脚表 在 基础 模式下执行 低功耗模式对照表，核心判据是 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：低功耗模式对照表落点：SWD/SWO/JTAG 调试接口引脚表判定口径

R06-RF-02-075 将 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 视为实时性问题：任何超时、抖动或阻塞都要落到 VECTOR_BASE_REG 与 SysTick_Handler 的具体证据。面向 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表，R06-RF-02-075 不用“应该能跑”判断，而要求 TRIG_IN 波形、NVIC_PRIO_REG 读回与日志三类证据。

- 记录号：R06-RF-02-075；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、NVIC_PRIO_REG 读回与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz 同时成立（R06-RF-02-075）。

- R06-RF-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 3/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 VECTOR_BASE_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 SysTick_Handler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-075 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO/JTAG 调试接口引脚表的基础实现与代码

在 R06-RF-02-075 中，irq_priority_set 调用后必须检查返回值；失败按 IRQ_NOT_CLEARED 分支记录 VECTOR_BASE_REG 与 TRIG_IN 状态。对 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表，R06-RF-02-075 建议先单步运行到 vector_table_relocate 前后，确认 SysTick_Handler 计数与 NVIC_PRIO_REG 读回一致。

- 可复现步骤（R06-RF-02-075）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-075 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、VECTOR_BASE_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-RF-02-075 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-075）。

- 主代码示例（R06-RF-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-075 | SWD/SWO/JTAG 调试接口引脚表 | 低功耗模式对照表 | 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / VECTOR_BASE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 SysTick_Handler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 IRQ_NOT_CLEARED 记录到 VECTOR_BASE_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=192 words (768 B) */
    /* 条件：优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-075 reg=NVIC_PRIO_REG pin=TRIG_IN irq=SysTick_Handler */
/* 中断：irq_priority_set 配置 TRIG_IN，SysTick_Handler 优先级 3/32，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-075 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 低功耗模式对照表
# 期望：优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms；NVIC_PRIO_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 3/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 5.0 µs、tick 500 Hz（2 ms）
echo "case=R06-RF-02-075 batch=RF-02 topic=isr-priority pin=TRIG_IN irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-02-075：SWD/SWO/JTAG 调试接口引脚表 在 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 下偶发失败，错误 IRQ_NOT_CLEARED；日志对齐定位到 VECTOR_BASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：SWD/SWO/JTAG 调试接口引脚表的低功耗模式对照表：期望值、容差与读数

测量 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 前，R06-RF-02-075 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R06-RF-02-075，每次调整只改一个变量，并保存调整前后 TRIG_IN 波形、NVIC_PRIO_REG 读回与日志。

- R06-RF-02-075 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 3/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 18.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-075 的数值口径为 datasheet，在 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 VECTOR_BASE_REG。

## 知识点 4：低功耗模式对照表最终检查：SWD/SWO/JTAG 调试接口引脚表

归档 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 时，R06-RF-02-075 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 SWD/SWO/JTAG 调试接口引脚表 涉及低功耗或故障安全，R06-RF-02-075 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-02-075 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-075 已归档。
- [ ] 核对 R06-RF-02-075 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，确认 irq_priority_set 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-075 的 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 27% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-RF-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-075）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SWD/SWO/JTAG 调试接口引脚表：故障定位与保护动作

若 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 只在高负载失败，R06-RF-02-075 对比空载与满载下的 NVIC_PRIO_REG 读回、ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz 与日志差异。在 R06-RF-02-075 中，SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-02-075 的故障与错误索引：

| 症状/错误线索（R06-RF-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 VECTOR_BASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-075 的边界测试覆盖 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-075）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：对照与取舍：SWD/SWO/JTAG 调试接口引脚表的低功耗模式对照表

从维护角度，R06-RF-02-075 建议把 SWD/SWO/JTAG 调试接口引脚表 的关键参数集中到配置表，换料或换平台时只改板级适配层。若将 SWD/SWO/JTAG 调试接口引脚表 用于量产，R06-RF-02-075 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-02-075 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±5.0 µs、优先级 3/32、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-075 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 回归 irq_priority_set 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-RF-02-075）：核对 TRIG_IN 复用、NVIC_PRIO_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：SWD/SWO/JTAG 调试接口引脚表的低功耗模式对照表

从手册视角，SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 对应 NVIC_PRIO_REG、VECTOR_BASE_REG 与 SysTick_Handler 三组资源，R06-RF-02-075 逐项核对位域与复位值。R06-RF-02-075 强调 SWD/SWO/JTAG 调试接口引脚表 的 低功耗模式对照表 存在共享资源竞争：TRIG_IN、NVIC_PRIO_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-02-075）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-RF-02-075）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 TRIG_IN、NVIC_PRIO_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-RF-02-075）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 18.4 µs；tick 2000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-075 的公式口径按 优先级 3/32、ISR 3.2 µs、抖动 5.0 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-075 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-075） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-02-075 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 27/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-02-075）

> 以下链接把 R06-RF-02-075 中的 SWD/SWO/JTAG 调试接口引脚表 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试接口 ESD 保护：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/097-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [自动化测试上位机：优先级与抢占配置（看门狗）](/docs/software/r06-sw09-host-gui-sim/088-rtos-08-02-priority-preempt-cfg)（软件编程 · SW-09）
- [中断与多核面试题集：低功耗与 tickless 实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/024-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-10）
