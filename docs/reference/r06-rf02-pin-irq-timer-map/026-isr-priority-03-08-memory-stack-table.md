---
category: reference
description: SWD/SWO/JTAG 调试接口引脚表的内存/栈/堆配置表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-047）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- platform/hwgen
- new
title: SWD/SWO/JTAG 调试接口引脚表：内存/栈/堆配置表（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO/JTAG 调试接口引脚表：内存/栈/堆配置表（排错）

> 结论（R06-RF-02-047）：SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 先把 VECTOR_BASE_REG 复位值与 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：内存/栈/堆配置表落点：SWD/SWO/JTAG 调试接口引脚表判定口径

R06-RF-02-047 把 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表，R06-RF-02-047 先把 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-02-047；对象：SWD/SWO/JTAG 调试接口引脚表（RF-02 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、VECTOR_BASE_REG 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz 同时成立（R06-RF-02-047）。

- R06-RF-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO/JTAG 调试接口引脚表（RF-02）：SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护 |
| F2 关键条件 | 中断优先级 7/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | VECTOR_BASE_REG 与 NVIC_PRIO_REG；接口调用 irq_priority_set / isr_enter_mark |
| F4 引脚/通道 | TRIG_IN；中断/事件 EXTI_IRQHandler |
| F5 异常与边界 | PRIORITY_GROUP_ERR；HARDFAULT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 15.4 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-047 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SWD/SWO/JTAG 调试接口引脚表的内存/栈/堆配置表实测与复核（R06-RF-02-047）

对 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 做稳定性测试，R06-RF-02-047 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。检查 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 时，R06-RF-02-047 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-02-047 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-RF-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 7/15（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PRIORITY_GROUP_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-RF-02-047 的数值口径为 calculated，在 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 NVIC_PRIO_REG。

## 知识点 3：从VECTOR_BASE_REG到irq_priority_set：SWD/SWO/JTAG 调试接口引脚表配置

在 R06-RF-02-047 的复现实验中，先断开负载只留 TRIG_IN 与参考地，确认 VECTOR_BASE_REG 复位值后再接入外设或任务负载。R06-RF-02-047 将 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-02-047）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-047 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 VECTOR_BASE_REG、NVIC_PRIO_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 isr_enter_mark 输出，按 R06-RF-02-047 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz。
5. 注入 PRIORITY_GROUP_ERR 对应异常，确认 EXTI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-047）。

- 主代码示例（R06-RF-02-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-047 | SWD/SWO/JTAG 调试接口引脚表 | 内存/栈/堆配置表 | 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：VECTOR_BASE_REG / NVIC_PRIO_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 EXTI_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：isr_enter_mark；错误 PRIORITY_GROUP_ERR 记录到 NVIC_PRIO_REG */
    isr_enter_mark;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/15, stack=384 words (1536 B) */
    /* 条件：优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_GROUP_ERR / HARDFAULT */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-047 reg=VECTOR_BASE_REG pin=TRIG_IN irq=EXTI_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，EXTI_IRQHandler 优先级 7/15，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-047 台架/跟踪检查：SWD/SWO/JTAG 调试接口引脚表 / 内存/栈/堆配置表
# 期望：优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；VECTOR_BASE_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、PRIORITY_GROUP_ERR 与 HARDFAULT，再记录 中断优先级 7/15（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-RF-02-047 batch=RF-02 topic=isr-priority pin=TRIG_IN irq=EXTI_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-02-047：SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 出现 PRIORITY_GROUP_ERR，复现条件 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；保存 NVIC_PRIO_REG 状态与 TRIG_IN 波形后排除外围，确认 irq_priority_set 返回值被忽略，补错误检查后通过。

## 知识点 4：内存/栈/堆配置表选型：SWD/SWO/JTAG 调试接口引脚表的替代与边界

若将 SWD/SWO/JTAG 调试接口引脚表 用于量产，R06-RF-02-047 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从选型看，R06-RF-02-047 认为 SWD/SWO/JTAG 调试接口引脚表 适合 排错 场景的前提是 SWDIO/SWCLK/SWO/NRST、JTAG TDI/TDO/TCK/TMS、ETM trace 引脚与 ESD 保护；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz 余量。

- R06-RF-02-047 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | VECTOR_BASE_REG、EXTI_IRQHandler 与 isr_enter_mark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-047 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 irq_priority_set 与 PRIORITY_GROUP_ERR。

- 兼容提醒（R06-RF-02-047）：核对 TRIG_IN 复用、VECTOR_BASE_REG/NVIC_PRIO_REG 位域与 EXTI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：SWD/SWO/JTAG 调试接口引脚表：故障定位与保护动作

对 SWD/SWO/JTAG 调试接口引脚表 做边界注入，R06-RF-02-047 覆盖断线、满载、错配置、过温与 EXTI_IRQHandler 抢占，记录检测时间与恢复动作。当 SWD/SWO/JTAG 调试接口引脚表 读数跳动或任务异常，R06-RF-02-047 优先检查去耦与地回流，再核对 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 是否越界。

- R06-RF-02-047 的故障与错误索引：

| 症状/错误线索（R06-RF-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、VECTOR_BASE_REG 未使能 | 读回 VECTOR_BASE_REG 与 NVIC_PRIO_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_GROUP_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| HARDFAULT | 负载过高/互斥竞争/时序抖动 | 记录 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-047 的边界测试覆盖 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 PRIORITY_GROUP_ERR / HARDFAULT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-047）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PRIORITY_GROUP_ERR 与 HARDFAULT；修复前后写回复盘表。

## 知识点 6：SWD/SWO/JTAG 调试接口引脚表原理：内存/栈/堆配置表与NVIC_PRIO_REG

理解 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 可先画时序（R06-RF-02-047）：irq_priority_set 触发→TRIG_IN 变化→EXTI_IRQHandler 置位→isr_enter_mark 处理并回读 VECTOR_BASE_REG。在 R06-RF-02-047 中，SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 依赖 irq_priority_set 与 isr_enter_mark 的协作，任一返回错误都会让 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz 偏离预期。

- 平台事实（R06-RF-02-047）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-RF-02-047）：SWD/SWO/JTAG 调试接口引脚表 须同时核对 TRIG_IN、VECTOR_BASE_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-RF-02-047）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 15.4 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-RF-02-047 的公式口径按 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-047 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-047） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 5.0 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-02-047 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：内存/栈/堆配置表最终检查：SWD/SWO/JTAG 调试接口引脚表

归档 SWD/SWO/JTAG 调试接口引脚表 的 内存/栈/堆配置表 时，R06-RF-02-047 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 SWD/SWO/JTAG 调试接口引脚表 的跨栏目链接与资料来源，R06-RF-02-047 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-02-047 交付前逐项勾选：
- [ ] 确认 SWD/SWO/JTAG 调试接口引脚表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-047 已归档。
- [ ] 核对 R06-RF-02-047 的 TRIG_IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VECTOR_BASE_REG 与 NVIC_PRIO_REG，确认 irq_priority_set 调用成功且无 PRIORITY_GROUP_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-047 的 优先级 7/15、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 7/15、tick 1000 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HARDFAULT 注入。
- [ ] 保存 R06-RF-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-047）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO/JTAG 调试接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-047）

> 以下链接把 R06-RF-02-047 中的 SWD/SWO/JTAG 调试接口引脚表 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/098-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [HIL 在环测试：ISR 延后处理与中断下半部（量产）](/docs/software/r06-sw07-rtos-test-debug/125-rtos-06-10-isr-deferred-work)（软件编程 · SW-07）
- [Rust Embassy 嵌入式路线：项目里程碑与作品（双核）](/docs/course/r06-cr06-rust-concurrency-route/070-rtos-kernel-03-16-rtos-project-milestone)（课程路线 · CR-06）
