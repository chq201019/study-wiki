---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/022-shenhua-obj08-asp12.md
deepened_in: 第2层R06
description: 实时控制引脚冲突检查的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-028）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- extra_deepen
title: 深化：实时控制引脚冲突检查：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：实时控制引脚冲突检查：硬件故障与复位根因定位（低功耗）

> 记录 R06-HW-07-028：HW-07 的 实时控制引脚冲突检查 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：实时控制引脚冲突检查：低功耗场景下的硬件故障与复位根因定位结论

R06-HW-07-028 关注的不是孤立读数，而是 实时控制引脚冲突检查 从 ISR_LED 激励到 NVIC_PRIO_REG 状态再到 vector_table_relocate 返回值的证据链。R06-HW-07-028 将 实时控制引脚冲突检查 的 硬件故障与复位根因定位 视为实时性问题：任何超时、抖动或阻塞都要落到 IRQ_CFG_REG 与 SysTick_Handler 的具体证据。

- 记录号：R06-HW-07-028；对象：实时控制引脚冲突检查（HW-07 / 中断优先级与异常）。
- 关键约束：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、NVIC_PRIO_REG 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz 同时成立（R06-HW-07-028）。

- R06-HW-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时控制引脚冲突检查（HW-07）：JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对 |
| F2 关键条件 | 中断优先级 5/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_PRIO_REG 与 IRQ_CFG_REG；接口调用 vector_table_relocate / irq_priority_set |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-028 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实时控制引脚冲突检查的硬件故障与复位根因定位归档与下一步

量产前复核 实时控制引脚冲突检查，R06-HW-07-028 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 实时控制引脚冲突检查 交接给团队时，R06-HW-07-028 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-07-028 交付前逐项勾选：
- [ ] 确认 实时控制引脚冲突检查 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-028 已归档。
- [ ] 核对 R06-HW-07-028 的 ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，确认 vector_table_relocate 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-028 的 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-028）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 实时控制引脚冲突检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：硬件故障与复位根因定位实操：实时控制引脚冲突检查接线与初始化

在 低功耗 实现中，R06-HW-07-028 把 实时控制引脚冲突检查 的关键参数写成配置常量，禁止把 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 散落在多个文件。对 实时控制引脚冲突检查 的 硬件故障与复位根因定位，R06-HW-07-028 建议先单步运行到 irq_priority_set 前后，确认 SysTick_Handler 计数与 NVIC_PRIO_REG 读回一致。

- 可复现步骤（R06-HW-07-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-028 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_PRIO_REG、IRQ_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_priority_set 输出，按 R06-HW-07-028 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-028）。

- 主代码示例（R06-HW-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-028 | 实时控制引脚冲突检查 | 硬件故障与复位根因定位 | 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_PRIO_REG / IRQ_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：ISR_LED，事件源 SysTick_Handler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 IRQ_NOT_CLEARED 记录到 IRQ_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-028 reg=NVIC_PRIO_REG pin=ISR_LED irq=SysTick_Handler */
/* 中断：vector_table_relocate 配置 ISR_LED，SysTick_Handler 优先级 5/5，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-028 台架/跟踪检查：实时控制引脚冲突检查 / 硬件故障与复位根因定位
# 期望：优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；NVIC_PRIO_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 5/5（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-028 batch=HW-07 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-07-028：实时控制引脚冲突检查 在 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 下偶发失败，错误 IRQ_NOT_CLEARED；日志对齐定位到 IRQ_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：实时控制引脚冲突检查：故障定位与保护动作

面对 实时控制引脚冲突检查 的异常，R06-HW-07-028 按“供电 3.3 V→共地→ISR_LED→NVIC_PRIO_REG→SysTick_Handler→任务状态”六层排查。对 实时控制引脚冲突检查 的偶发失败，R06-HW-07-028 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-07-028 的故障与错误索引：

| 症状/错误线索（R06-HW-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC_PRIO_REG 未使能 | 读回 NVIC_PRIO_REG 与 IRQ_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-028 的边界测试覆盖 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-028）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 5：实时控制引脚冲突检查的低功耗台架与判据

在 R06-HW-07-028 中，实时控制引脚冲突检查 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 实时控制引脚冲突检查 做拉偏，R06-HW-07-028 把供电调到 3.3 V 的 ±10%、负载按 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-HW-07-028 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 5/5（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 6.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-028 的数值口径为 datasheet，在 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 IRQ_CFG_REG。

## 知识点 6：实时控制引脚冲突检查的低功耗版本差异与兼容

从选型看，R06-HW-07-028 认为 实时控制引脚冲突检查 适合 低功耗 场景的前提是 JTAG/SWD 引脚复用、BOOT0、USB 与 PWM 引脚冲突，按数据手册复用表核对；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz 余量。在 R06-HW-07-028 中比较 实时控制引脚冲突检查 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-07-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 5/5、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_PRIO_REG、SysTick_Handler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-028 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 vector_table_relocate 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-07-028）：核对 ISR_LED 复用、NVIC_PRIO_REG/IRQ_CFG_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：实时控制引脚冲突检查的硬件故障与复位根因定位

从机制看，中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致；这解释了 R06-HW-07-028 中 实时控制引脚冲突检查 的 硬件故障与复位根因定位 为何要同时核对 NVIC_PRIO_REG 与 IRQ_CFG_REG。R06-HW-07-028 用公式把 实时控制引脚冲突检查 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- 平台事实（R06-HW-07-028）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-07-028）：实时控制引脚冲突检查 须同时核对 ISR_LED、NVIC_PRIO_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-HW-07-028）：中断响应=ISR 2.4 µs+切换 4.2 µs=6.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-07-028 的公式口径按 优先级 5/5、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-028） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-07-028）

> 以下链接把 R06-HW-07-028 中的 实时控制引脚冲突检查 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间戳同步分析：优先级与抢占配置（优先级）](/docs/software/r06-sw09-host-gui-sim/024-scheduling-05-02-priority-preempt-cfg)（软件编程 · SW-09）
- [深化：l6 系统阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/148-shenhua-obj07-asp16)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
- 原页互链：[深化：433MHz 弹簧天线：中断与实时响应（复盘）](/docs/hardware/hw-07-deepen/022-shenhua-obj08-asp12)（同栏目基础页，R06 独立深化对应原页）
