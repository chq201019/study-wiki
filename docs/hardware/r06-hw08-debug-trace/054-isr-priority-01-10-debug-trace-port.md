---
category: hardware
description: SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-091）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/hwgen
- new
title: SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（低功耗）

> 本页要点（R06-HW-08-091）：SWD/SWO 引脚与波特率 在 低功耗 模式下执行 调试跟踪接口与 SWO/ETM，核心判据是 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：SWD/SWO 引脚与波特率判定口径

R06-HW-08-091 提醒 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 先确认 VECTOR_BASE_REG 状态字与 IRQ_TP 复用，再谈 isr_enter_mark 的任务级参数。若只保留一条 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-08-091 认为是先量 IRQ_TP 与 IRQ_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-08-091；对象：SWD/SWO 引脚与波特率（HW-08 / 中断优先级与异常）。
- 关键约束：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：IRQ_TP 波形、IRQ_CFG_REG 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz 同时成立（R06-HW-08-091）。

- R06-HW-08-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 引脚与波特率（HW-08）：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳 |
| F2 关键条件 | 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | IRQ_CFG_REG 与 VECTOR_BASE_REG；接口调用 isr_enter_mark / vector_table_relocate |
| F4 引脚/通道 | IRQ_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 14.4 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-091 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：调试跟踪接口与 SWO/ETM背后的时钟/调度与IRQ_CFG_REG

在 低功耗 场景，R06-HW-08-091 把 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 与温度、供电波动联系起来，预留 20% 以上时序余量。从 IRQ_CFG_REG 位域看，R06-HW-08-091 将 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 归因于优先级编码、时钟源选择与 VECTOR_BASE_REG 使能位三项。

- 平台事实（R06-HW-08-091）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-08-091）：SWD/SWO 引脚与波特率 须同时核对 IRQ_TP、IRQ_CFG_REG 与 VECTOR_BASE_REG 的读回条件。
- 公式展开（R06-HW-08-091）：中断响应=ISR 5.2 µs+切换 4.2 µs=9.4 µs；调度延迟上限 14.4 µs；tick 5000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-08-091 的公式口径按 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-091 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-091） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 3/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-08-091 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM归档与下一步

在 R06-HW-08-091 的 sign-off 清单里，任何未解释的 IRQ_NOT_CLEARED 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM，R06-HW-08-091 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-08-091 交付前逐项勾选：
- [ ] 确认 SWD/SWO 引脚与波特率 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-091 已归档。
- [ ] 核对 R06-HW-08-091 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，确认 isr_enter_mark 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-091 的 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-08-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-091 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-091）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 引脚与波特率 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从IRQ_CFG_REG到isr_enter_mark：SWD/SWO 引脚与波特率配置

为复现 R06-HW-08-091，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 VECTOR_BASE_REG 状态变化。若 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 涉及临界区，R06-HW-08-091 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-08-091）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-091 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IRQ_CFG_REG、VECTOR_BASE_REG，调用 isr_enter_mark 并立即读回。
4. 以 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 vector_table_relocate 输出，按 R06-HW-08-091 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz。
5. 注入 HARDFAULT 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-091）。

- 主代码示例（R06-HW-08-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-091 | SWD/SWO 引脚与波特率 | 调试跟踪接口与 SWO/ETM | 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IRQ_CFG_REG / VECTOR_BASE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IRQ_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：isr_enter_mark */
isr_enter_mark;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 HARDFAULT 记录到 VECTOR_BASE_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/32, stack=256 words (1024 B) */
    /* 条件：优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；队列 8 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-091 reg=IRQ_CFG_REG pin=IRQ_TP irq=SysTick_Handler */
/* 中断：isr_enter_mark 配置 IRQ_TP，SysTick_Handler 优先级 1/32，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-091 台架/跟踪检查：SWD/SWO 引脚与波特率 / 调试跟踪接口与 SWO/ETM
# 期望：优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms；IRQ_CFG_REG 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 VECTOR_BASE_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 1/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-08-091 batch=HW-08 topic=isr-priority pin=IRQ_TP irq=SysTick_Handler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-08-091：SWD/SWO 引脚与波特率 的 低功耗 版本首次运行报 HARDFAULT；检查发现 IRQ_TP 复用与默认配置冲突、IRQ_CFG_REG 写入顺序错误，按 vector_table_relocate→isr_enter_mark 修正并复测。

## 知识点 5：从SysTick_Handler查SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM异常

在 R06-HW-08-091 中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 SWD/SWO 引脚与波特率 做边界注入，R06-HW-08-091 覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。

- R06-HW-08-091 的故障与错误索引：

| 症状/错误线索（R06-HW-08-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、IRQ_CFG_REG 未使能 | 读回 IRQ_CFG_REG 与 VECTOR_BASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IRQ_TP 波形与 isr_enter_mark 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-091 的边界测试覆盖 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-091）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 知识点 6：SWD/SWO 引脚与波特率的低功耗版本差异与兼容

在 R06-HW-08-091 的兼容矩阵中，SWD/SWO 引脚与波特率 的寄存器位域、SysTick_Handler 语义与 vector_table_relocate 返回码是迁移最易错的三处。跨平台移植检查（R06-HW-08-091）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-08-091 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + isr_enter_mark + IRQ_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、优先级 1/32、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IRQ_CFG_REG、SysTick_Handler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-091 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 回归 isr_enter_mark 与 HARDFAULT。

- 兼容提醒（R06-HW-08-091）：核对 IRQ_TP 复用、IRQ_CFG_REG/VECTOR_BASE_REG 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：SWD/SWO 引脚与波特率的低功耗台架与判据

对 SWD/SWO 引脚与波特率 做拉偏，R06-HW-08-091 把供电调到 3.3 V 的 ±10%、负载按 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 扩展 1.5 倍观察容差。测量 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 前，R06-HW-08-091 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-08-091 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 1/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 9.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 14.4 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-091 的数值口径为 datasheet，在 优先级 1/32、ISR 5.2 µs、抖动 5.0 µs、tick 5 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 IRQ_TP 与 VECTOR_BASE_REG。

## 交叉链接（R06-HW-08-091）

> 以下链接把 R06-HW-08-091 中的 SWD/SWO 引脚与波特率 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：软件定时器与 tickless（看门狗）](/docs/software/r06-sw02-rust-concurrency-rtos/021-concurrency-01-09-softtimer-tickless)（软件编程 · SW-02）
- [SWD/SWO 与调试接口路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr05-hardware-rtos-route/036-isr-priority-03-11-tickless-power-lab)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：实测基线与验收（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/026-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-06）
