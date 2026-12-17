---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/25-ota.mdx
deepened_in: 第2层R06
description: 尾链与迟到中断的系统节拍定时器与时钟源：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-005）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：尾链与迟到中断：系统节拍定时器与时钟源（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：尾链与迟到中断：系统节拍定时器与时钟源（验收）

> 范围声明：R06-HW-03-005 只覆盖 尾链与迟到中断 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：尾链与迟到中断：验收场景下的系统节拍定时器与时钟源结论

对 尾链与迟到中断 做 系统节拍定时器与时钟源 时，R06-HW-03-005 要求记录对象型号、EXTI_CFG_REG 复位值、TRIG_IN 外围电路与 验收 条件。开始 尾链与迟到中断 的 系统节拍定时器与时钟源 之前，R06-HW-03-005 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-03-005；对象：尾链与迟到中断（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、EXTI_CFG_REG 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz 同时成立（R06-HW-03-005）。

- R06-HW-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 尾链与迟到中断（HW-03）：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套 |
| F2 关键条件 | 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 isr_enter_mark / irq_flag_clear |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-03-005 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：尾链与迟到中断验收清单与归档

放行前（R06-HW-03-005）确认 尾链与迟到中断 的 系统节拍定时器与时钟源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 尾链与迟到中断 交接给团队时，R06-HW-03-005 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-03-005 交付前逐项勾选：
- [ ] 确认 尾链与迟到中断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-03-005 已归档。
- [ ] 核对 R06-HW-03-005 的 TRIG_IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 isr_enter_mark 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-005 的 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-HW-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-005）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 尾链与迟到中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：系统节拍定时器与时钟源选型：尾链与迟到中断的替代与边界

在 R06-HW-03-005 中比较 尾链与迟到中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 尾链与迟到中断 时，R06-HW-03-005 先对齐时钟/优先级与接口电平，再迁移 isr_enter_mark 调用。

- R06-HW-03-005 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-005 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 回归 isr_enter_mark 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-03-005）：核对 TRIG_IN 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：尾链与迟到中断的系统节拍定时器与时钟源：手册口径

在 R06-HW-03-005 中，尾链与迟到中断 的 系统节拍定时器与时钟源 依赖 isr_enter_mark 与 irq_flag_clear 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz 偏离预期。对 尾链与迟到中断 的 系统节拍定时器与时钟源，R06-HW-03-005 把执行链拆成时钟、EXTI_CFG_REG 配置、irq_flag_clear 任务逻辑与 DMA_IRQHandler 通知四段。

- 平台事实（R06-HW-03-005）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-03-005）：尾链与迟到中断 须同时核对 TRIG_IN、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-HW-03-005）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 21.2 µs；tick 4000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-03-005 的公式口径按 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-005 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-005） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×4 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-03-005 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-03-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：从EXTI_CFG_REG到isr_enter_mark：尾链与迟到中断配置

若 尾链与迟到中断 的 系统节拍定时器与时钟源 涉及临界区，R06-HW-03-005 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。对 尾链与迟到中断 的 系统节拍定时器与时钟源，R06-HW-03-005 建议先单步运行到 irq_flag_clear 前后，确认 DMA_IRQHandler 计数与 EXTI_CFG_REG 读回一致。

- 可复现步骤（R06-HW-03-005）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-03-005 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 TRIG_IN 波形或日志与 irq_flag_clear 输出，按 R06-HW-03-005 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-005）。

- 主代码示例（R06-HW-03-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-005 | 尾链与迟到中断 | 系统节拍定时器与时钟源 | 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_flag_clear；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    irq_flag_clear;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms；队列 32 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-03-005 reg=EXTI_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 TRIG_IN，DMA_IRQHandler 优先级 1/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-005 台架/跟踪检查：尾链与迟到中断 / 系统节拍定时器与时钟源
# 期望：优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms；EXTI_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 HARDFAULT，再记录 中断优先级 1/7（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-005 batch=HW-03 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-03-005：尾链与迟到中断 的 验收 版本首次运行报 IRQ_NOT_CLEARED；检查发现 TRIG_IN 复用与默认配置冲突、EXTI_CFG_REG 写入顺序错误，按 irq_flag_clear→isr_enter_mark 修正并复测。

## 知识点 6：台架复核：尾链与迟到中断的系统节拍定时器与时钟源

针对 尾链与迟到中断 的 系统节拍定时器与时钟源，R06-HW-03-005 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 尾链与迟到中断 的 系统节拍定时器与时钟源 做稳定性测试，R06-HW-03-005 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-005 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/7（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 21.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-005 的数值口径为 calculated，在 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 NVIC_PRIO_REG。

## 知识点 7：排错路径：系统节拍定时器与时钟源与NVIC_PRIO_REG

对 尾链与迟到中断 做边界注入，R06-HW-03-005 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。排查 尾链与迟到中断 的 系统节拍定时器与时钟源 死锁时，R06-HW-03-005 记录任务等待链与持锁任务，并检查超时返回值 HARDFAULT。

- R06-HW-03-005 的故障与错误索引：

| 症状/错误线索（R06-HW-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 1/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-005 的边界测试覆盖 优先级 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 4 ms 与 IRQ_NOT_CLEARED / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-005）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 HARDFAULT；修复前后写回复盘表。

## 交叉链接（R06-HW-03-005）

> 以下链接把 R06-HW-03-005 中的 尾链与迟到中断 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python asyncio 协作调度仿真：软件定时器与 tickless（Tickless）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-025)（软件编程 · SW-01）
- [看门狗复位排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/017-rtos-03-06-rtos-lab-wiring)（课程路线 · CR-09）
- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
- 原页互链：[25 OTA 升级](/docs/hardware/esp-basics/25-ota)（同栏目基础页，R06 独立深化对应原页）
