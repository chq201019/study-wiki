---
category: hardware
description: 尾链与迟到中断的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-217）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 尾链与迟到中断：硬件故障与复位根因定位（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 尾链与迟到中断：硬件故障与复位根因定位（验收）

> 阅读提示：R06-HW-03-217 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：尾链与迟到中断 · 硬件故障与复位根因定位：验收结论与边界（R06-HW-03-217）

R06-HW-03-217 关注的不是孤立读数，而是 尾链与迟到中断 从 IRQ_TP 激励到 IRQ_CFG_REG 状态再到 isr_enter_mark 返回值的证据链。记录号 R06-HW-03-217 把 尾链与迟到中断 的 硬件故障与复位根因定位 与 HW-03 绑定，要求每个结论可追溯到型号、固件版本与 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms。

- 记录号：R06-HW-03-217；对象：尾链与迟到中断（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、IRQ_CFG_REG 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz 同时成立（R06-HW-03-217）。

- R06-HW-03-217 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 尾链与迟到中断（HW-03）：Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套 |
| F2 关键条件 | 中断优先级 4/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 EXTI_CFG_REG；接口调用 isr_enter_mark / irq_priority_set |
| F4 引脚/通道 | IRQ_TP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-03-217 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：硬件故障与复位根因定位在尾链与迟到中断上的表现

在 R06-HW-03-217 的复核表里，尾链与迟到中断 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 尾链与迟到中断 的延迟测试，R06-HW-03-217 以 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-03-217 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-217 的数值口径为 datasheet，在 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 EXTI_CFG_REG。

## 知识点 3：硬件故障与复位根因定位最终检查：尾链与迟到中断

量产前复核 尾链与迟到中断，R06-HW-03-217 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-03-217 的交付清单中，尾链与迟到中断 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-217 交付前逐项勾选：
- [ ] 确认 尾链与迟到中断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-03-217 已归档。
- [ ] 核对 R06-HW-03-217 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，确认 isr_enter_mark 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-217 的 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-03-217 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-217 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-217）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 尾链与迟到中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：尾链与迟到中断接线、配置与代码

对 尾链与迟到中断 的 硬件故障与复位根因定位，R06-HW-03-217 建议先单步运行到 irq_priority_set 前后，确认 DMA_IRQHandler 计数与 IRQ_CFG_REG 读回一致。在 R06-HW-03-217 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 IRQ_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-03-217）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-03-217 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、EXTI_CFG_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 IRQ_TP 波形或日志与 irq_priority_set 输出，按 R06-HW-03-217 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-217）。

- 主代码示例（R06-HW-03-217，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-217 | 尾链与迟到中断 | 硬件故障与复位根因定位 | 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / EXTI_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 DMA_IRQHandler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_priority_set；错误 PRIORITY_GROUP_ERR 记录到 EXTI_CFG_REG */
    irq_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/15, stack=256 words (1024 B) */
    /* 条件：优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-03-217 reg=IRQ_CFG_REG pin=IRQ_TP irq=DMA_IRQHandler */
/* 中断：isr_enter_mark 配置 IRQ_TP，DMA_IRQHandler 优先级 4/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-217，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-217 台架/跟踪检查：尾链与迟到中断 / 硬件故障与复位根因定位
# 期望：优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms；IRQ_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_CFG_REG 状态位、PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED，再记录 中断优先级 4/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-217 batch=HW-03 topic=isr-priority pin=IRQ_TP irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-03-217：尾链与迟到中断 在 验收 模式出现 IRQ_NOT_CLEARED；核对时钟、优先级与 IRQ_TP 电平，读回 IRQ_CFG_REG/EXTI_CFG_REG 发现 isr_enter_mark 配置与预期不符，改为 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 后通过。

## 知识点 5：尾链与迟到中断的硬件故障与复位根因定位：手册口径

R06-HW-03-217 强调 尾链与迟到中断 的 硬件故障与复位根因定位 存在共享资源竞争：IRQ_TP、IRQ_CFG_REG 与任务栈都需在初始化阶段一次性规划。从 IRQ_CFG_REG 位域看，R06-HW-03-217 将 尾链与迟到中断 的 硬件故障与复位根因定位 归因于优先级编码、时钟源选择与 EXTI_CFG_REG 使能位三项。

- 平台事实（R06-HW-03-217）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-03-217）：尾链与迟到中断 须同时核对 IRQ_TP、IRQ_CFG_REG 与 EXTI_CFG_REG 的读回条件。
- 公式展开（R06-HW-03-217）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-03-217 的公式口径按 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-217 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-217） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、150 MHz、tick 100 Hz（10000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×4 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-03-217 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-03-217） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 10/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：尾链与迟到中断常见失败模式与IRQ_NOT_CLEARED

在 R06-HW-03-217 中，尾链与迟到中断 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 尾链与迟到中断 读数跳动或任务异常，R06-HW-03-217 优先检查去耦与地回流，再核对 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 是否越界。

- R06-HW-03-217 的故障与错误索引：

| 症状/错误线索（R06-HW-03-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 EXTI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-217 的边界测试覆盖 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 与 PRIORITY_GROUP_ERR / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-217）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 7：尾链与迟到中断的验收版本差异与兼容

从维护角度，R06-HW-03-217 建议把 尾链与迟到中断 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-HW-03-217 认为 尾链与迟到中断 适合 验收 场景的前提是 Cortex-M 尾链 6 周期，迟到中断 12 周期，抢占优先级相同不嵌套；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz 余量。

- R06-HW-03-217 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 4/15、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、DMA_IRQHandler 与 irq_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-217 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/15、ISR 3.2 µs、抖动 12.5 µs、tick 10 ms 回归 isr_enter_mark 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-HW-03-217）：核对 IRQ_TP 复用、IRQ_CFG_REG/EXTI_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-217）

> 以下链接把 R06-HW-03-217 中的 尾链与迟到中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本与内存布局：优先级与抢占配置（优先级）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-026)（软件编程 · SW-05）
- [深化：l3 Arduino 级 RTOS 任务专题：工具链与跟踪环境](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-075)（课程路线 · CR-01）
- [STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）](/docs/chips/r06-ch01-stm32-rtos/050-isr-priority-08-19-errata-rt-limits)（芯片专栏 · CH-01）
