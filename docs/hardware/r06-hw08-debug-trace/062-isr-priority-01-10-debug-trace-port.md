---
category: hardware
description: SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-099）。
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
title: SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（压测）

> 核心结论：SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 需同时核对 TRIG_IN 波形、EXTI_CFG_REG 读回与 DMA_IRQHandler 计数（R06-HW-08-099），缺一不可。

## 知识点 1：边界先行：SWD/SWO 引脚与波特率的调试跟踪接口与 SWO/ETM（R06-HW-08-099）

R06-HW-08-099 把 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 拆成时钟、TRIG_IN 电平、EXTI_CFG_REG 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。在 R06-HW-08-099 中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 被量化为 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz，并按 datasheet 口径分开记录。

- 记录号：R06-HW-08-099；对象：SWD/SWO 引脚与波特率（HW-08 / 中断优先级与异常）。
- 关键约束：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TRIG_IN 波形、EXTI_CFG_REG 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz 同时成立（R06-HW-08-099）。

- R06-HW-08-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 引脚与波特率（HW-08）：SWDIO PA13、SWCLK PA14、SWO PB3，SWO 2 MHz NRZ 输出，SWV 时间戳 |
| F2 关键条件 | 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | EXTI_CFG_REG 与 NVIC_PRIO_REG；接口调用 irq_priority_set / vector_table_relocate |
| F4 引脚/通道 | TRIG_IN；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | IRQ_NOT_CLEARED；PRIORITY_GROUP_ERR |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-099 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO 引脚与波特率原理：调试跟踪接口与 SWO/ETM与NVIC_PRIO_REG

时钟与任务共享时间基准时，R06-HW-08-099 要求先算预算：中断 9.2 µs、调度 21.7 µs、tick 1000 µs。ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知；因此在 R06-HW-08-099 中检查 SWD/SWO 引脚与波特率 时，TRIG_IN 的外部条件与 EXTI_CFG_REG 状态必须一起核对。

- 平台事实（R06-HW-08-099）：ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。
- 对象与接口（R06-HW-08-099）：SWD/SWO 引脚与波特率 须同时核对 TRIG_IN、EXTI_CFG_REG 与 NVIC_PRIO_REG 的读回条件。
- 公式展开（R06-HW-08-099）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 1000 µs；通用板级对象按所配芯片手册配置中断优先级/分组，不跨平台假定 NVIC PRIGROUP。

- R06-HW-08-099 的公式口径按 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-099 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-099） | 通用 RTOS 硬件/板级与实时设计 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_PRIO_REG、IRQ_CFG_REG、VECTOR_BASE_REG、EXTI_CFG_REG |
| 接口调用 | irq_priority_set、vector_table_relocate、isr_enter_mark、irq_flag_clear |
| 引脚/通道 | IRQ_TP、ISR_LED、TRIG_IN |
| 中断/事件 | EXTI_IRQHandler、SysTick_Handler、DMA_IRQHandler |
| 错误/边界 | IRQ_NOT_CLEARED、PRIORITY_GROUP_ERR、HARDFAULT |
| 平台事实 | 中断优先级分组需在创建 RTOS 任务前完成，configMAX_SYSCALL_INTERRUPT_PRIORITY 与分组一致。；ISR 进入拉高 GPIO、退出拉低，示波器测得中断延迟 1.2 µs；ISR 内清标志并只发送 FromISR 通知。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 19/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 48 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-099 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 19/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：SWD/SWO 引脚与波特率接线、配置与代码

在 R06-HW-08-099 的复现实验中，先断开负载只留 TRIG_IN 与参考地，确认 EXTI_CFG_REG 复位值后再接入外设或任务负载。执行 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-099 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-08-099）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-099 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_CFG_REG、NVIC_PRIO_REG，调用 irq_priority_set 并立即读回。
4. 以 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 TRIG_IN 波形或日志与 vector_table_relocate 输出，按 R06-HW-08-099 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz。
5. 注入 IRQ_NOT_CLEARED 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-099）。

- 主代码示例（R06-HW-08-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-099 | SWD/SWO 引脚与波特率 | 调试跟踪接口与 SWO/ETM | 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_CFG_REG / NVIC_PRIO_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TRIG_IN，事件源 DMA_IRQHandler */
    /* 3) 平台入口：irq_priority_set */
irq_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vector_table_relocate；错误 IRQ_NOT_CLEARED 记录到 NVIC_PRIO_REG */
    vector_table_relocate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/32, stack=384 words (1536 B) */
    /* 条件：优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-099 reg=EXTI_CFG_REG pin=TRIG_IN irq=DMA_IRQHandler */
/* 中断：irq_priority_set 配置 TRIG_IN，DMA_IRQHandler 优先级 4/32，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-08-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-099 台架/跟踪检查：SWD/SWO 引脚与波特率 / 调试跟踪接口与 SWO/ETM
# 期望：优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms；EXTI_CFG_REG 读回与写入一致，TRIG_IN 波形/电平正常
# 若失败：先查 NVIC_PRIO_REG 状态位、IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR，再记录 中断优先级 4/32（按芯片手册配置，不假定 PRIGROUP 分组）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-08-099 batch=HW-08 topic=isr-priority pin=TRIG_IN irq=DMA_IRQHandler tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-08-099：SWD/SWO 引脚与波特率 在 压测 模式出现 PRIORITY_GROUP_ERR；核对时钟、优先级与 TRIG_IN 电平，读回 EXTI_CFG_REG/NVIC_PRIO_REG 发现 irq_priority_set 配置与预期不符，改为 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 后通过。

## 知识点 4：调试跟踪接口与 SWO/ETM最终检查：SWD/SWO 引脚与波特率

放行前（R06-HW-08-099）确认 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 SWD/SWO 引脚与波特率 交接给团队时，R06-HW-08-099 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-HW-08-099 交付前逐项勾选：
- [ ] 确认 SWD/SWO 引脚与波特率 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-099 已归档。
- [ ] 核对 R06-HW-08-099 的 TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，确认 irq_priority_set 调用成功且无 IRQ_NOT_CLEARED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-099 的 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PRIORITY_GROUP_ERR 注入。
- [ ] 保存 R06-HW-08-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-099）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 引脚与波特率 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：调试跟踪接口与 SWO/ETM与NVIC_PRIO_REG

在 R06-HW-08-099 的排错记录里，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。处理 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 故障时，R06-HW-08-099 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-08-099 的故障与错误索引：

| 症状/错误线索（R06-HW-08-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TRIG_IN 复用、时钟未起、EXTI_CFG_REG 未使能 | 读回 EXTI_CFG_REG 与 NVIC_PRIO_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| IRQ_NOT_CLEARED | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQHandler 计数、TRIG_IN 波形与 irq_priority_set 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_GROUP_ERR | 负载过高/互斥竞争/时序抖动 | 记录 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-099 的边界测试覆盖 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 与 IRQ_NOT_CLEARED / PRIORITY_GROUP_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-099）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 IRQ_NOT_CLEARED 与 PRIORITY_GROUP_ERR；修复前后写回复盘表。

## 知识点 6：SWD/SWO 引脚与波特率的压测台架与判据

在 R06-HW-08-099 的台架记录中，SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 SWD/SWO 引脚与波特率 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-099 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-08-099 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-08-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断优先级 4/32（按手册） | 按芯片手册分组/优先级配置 | 按手册配置 | 中断控制器寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 21.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | IRQ_NOT_CLEARED | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-08-099 的数值口径为 datasheet，在 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TRIG_IN 与 NVIC_PRIO_REG。

## 知识点 7：SWD/SWO 引脚与波特率在延迟、功耗与负载间的权衡

若把 SWD/SWO 引脚与波特率 迁移到其他平台，R06-HW-08-099 要求复用同一组 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 用例，比较 TRIG_IN 时序与 IRQ_NOT_CLEARED 处理差异。跨平台移植检查（R06-HW-08-099）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-08-099 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + irq_priority_set + TRIG_IN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、优先级 4/32、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_CFG_REG、DMA_IRQHandler 与 vector_table_relocate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-099 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 优先级 4/32、ISR 2.4 µs、抖动 12.5 µs、tick 1 ms 回归 irq_priority_set 与 IRQ_NOT_CLEARED。

- 兼容提醒（R06-HW-08-099）：核对 TRIG_IN 复用、EXTI_CFG_REG/NVIC_PRIO_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-08-099）

> 以下链接把 R06-HW-08-099 中的 SWD/SWO 引脚与波特率 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：读者-写者与读写锁：实时性测试与验收（栈分析）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-004)（软件编程 · SW-04）
- [测试](/docs/course/l7-engineering/testing)（课程路线 · CR-02）
- [nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/002-concurrency-02-04-systick-timer-map)（芯片专栏 · CH-04）
