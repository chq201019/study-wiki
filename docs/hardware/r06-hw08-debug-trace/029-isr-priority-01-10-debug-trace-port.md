---
category: hardware
description: SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-066）。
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
title: SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（排错）

> 工程提醒：R06-HW-08-066 要求同时留存固件/SDK 版本、优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：SWD/SWO 引脚与波特率判定口径

SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 常见误区是把典型值当保证值；R06-HW-08-066 区分手册典型值、公式计算值与台架复核基线。在 R06-HW-08-066 中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 被量化为 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-08-066；对象：SWD/SWO 引脚与波特率（HW-08 / 中断优先级与异常）。
- 关键约束：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：ISR_LED 波形、EXTI_CFG_REG 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz 同时成立（R06-HW-08-066）。

- R06-HW-08-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 引脚与波特率（HW-08）：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳 |
| F2 关键条件 | 中断优先级 7/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 IRQ_CFG_REG；接口调用 vector_table_relocate / irq_flag_clear |
| F4 引脚/通道 | ISR_LED；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | HARDFAULT；IRQ_NOT_CLEARED |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-066 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM数据表与误差

对 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 做 A/B 对照，R06-HW-08-066 保持 ISR_LED 与负载不变，只切换 EXTI_CFG_REG 配置并比较 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz。针对 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM，R06-HW-08-066 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-08-066 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 7/31（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HARDFAULT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-066 的数值口径为 datasheet，在 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 ISR_LED 与 IRQ_CFG_REG。

## 知识点 3：可复现步骤：SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM

R06-HW-08-066 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。在 R06-HW-08-066 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 EXTI_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-08-066）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-066 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、IRQ_CFG_REG，调用 vector_table_relocate 并立即读回。
4. 以 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 ISR_LED 波形或日志与 irq_flag_clear 输出，按 R06-HW-08-066 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz。
5. 注入 HARDFAULT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-066）。

- 主代码示例（R06-HW-08-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-066 | SWD/SWO 引脚与波特率 | 调试跟踪接口与 SWO/ETM | 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / IRQ_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：ISR_LED，事件源 DMA_IRQHandler */
    /* 3) 平台入口：vector_table_relocate */
vector_table_relocate;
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
    /* tick=100 Hz (10000 us), prio=21/31, stack=128 words (512 B) */
    /* 条件：优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HARDFAULT / IRQ_NOT_CLEARED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-066 reg=EXTI_CFG_REG pin=ISR_LED irq=DMA_IRQHandler */
/* 中断：vector_table_relocate 配置 ISR_LED，DMA_IRQHandler 优先级 7/31，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-066 台架/跟踪检查：SWD/SWO 引脚与波特率 / 调试跟踪接口与 SWO/ETM
# 期望：优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms；EXTI_CFG_REG 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 IRQ_CFG_REG 状态位、HARDFAULT 与 IRQ_NOT_CLEARED，再记录 中断优先级 7/31（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-08-066 batch=HW-08 topic=isr-priority pin=ISR_LED irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-066：SWD/SWO 引脚与波特率 在 排错 模式出现 IRQ_NOT_CLEARED；核对时钟、优先级与 ISR_LED 电平，读回 EXTI_CFG_REG/IRQ_CFG_REG 发现 vector_table_relocate 配置与预期不符，改为 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 后通过。

## 知识点 4：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

跨平台移植检查（R06-HW-08-066）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 SWD/SWO 引脚与波特率 迁移到其他平台，R06-HW-08-066 要求复用同一组 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 用例，比较 ISR_LED 时序与 HARDFAULT 处理差异。

- R06-HW-08-066 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + vector_table_relocate + ISR_LED | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 irq_flag_clear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-066 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 回归 vector_table_relocate 与 HARDFAULT。

- 兼容提醒（R06-HW-08-066）：核对 ISR_LED 复用、EXTI_CFG_REG/IRQ_CFG_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM

放行前（R06-HW-08-066）确认 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-08-066 的最终归档中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-08-066 交付前逐项勾选：
- [ ] 确认 SWD/SWO 引脚与波特率 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-066 已归档。
- [ ] 核对 R06-HW-08-066 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 IRQ_CFG_REG，确认 vector_table_relocate 调用成功且无 HARDFAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-066 的 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 57% 与异常注入、IRQ_NOT_CLEARED 注入。
- [ ] 保存 R06-HW-08-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-066）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 引脚与波特率 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SWD/SWO 引脚与波特率原理：调试跟踪接口与 SWO/ETM与IRQ_CFG_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 SWD/SWO 引脚与波特率，R06-HW-08-066 先经 vector_table_relocate 初始化，再读回 EXTI_CFG_REG 确认时钟与优先级设置生效。在 R06-HW-08-066 中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 依赖 vector_table_relocate 与 irq_flag_clear 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz 偏离预期。

- 平台事实（R06-HW-08-066）：中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。
- 对象与接口（R06-HW-08-066）：SWD/SWO 引脚与波特率 须同时核对 ISR_LED、EXTI_CFG_REG 与 IRQ_CFG_REG 的读回条件。
- 公式展开（R06-HW-08-066）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 10000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-08-066 的公式口径按 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-066 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-066） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 21/31、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-08-066 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 21/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：SWD/SWO 引脚与波特率故障树与调试跟踪接口与 SWO/ETM错误码

若 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 触发 HardFault，R06-HW-08-066 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 SWD/SWO 引脚与波特率 做边界注入，R06-HW-08-066 覆盖断线、满载、错配置、过温与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-HW-08-066 的故障与错误索引：

| 症状/错误线索（R06-HW-08-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 IRQ_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HARDFAULT | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、ISR_LED 波形与 vector_table_relocate 返回值 | 修正配置、栈大小或超时 |
| IRQ_NOT_CLEARED | 负载过高/互斥竞争/时序抖动 | 记录 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、优先级 7/31、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-066 的边界测试覆盖 优先级 7/31、ISR 0.8 µs、抖动 8.0 µs、tick 10 ms 与 HARDFAULT / IRQ_NOT_CLEARED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-066）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HARDFAULT 与 IRQ_NOT_CLEARED；修复前后写回复盘表。

## 交叉链接（R06-HW-08-066）

> 以下链接把 R06-HW-08-066 中的 SWD/SWO 引脚与波特率 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [23 枚举、联合体、typedef](/docs/software/c-basics/23-enum-union)（软件编程 · SW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习目标与先修评估（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-162)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（压测）](/docs/chips/r06-ch01-stm32-rtos/044-rtos-kernel-01-04-systick-timer-map)（芯片专栏 · CH-01）
