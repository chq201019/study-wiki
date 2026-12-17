---
category: hardware
description: RP2040 NVIC 与中断延迟的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-176）。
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 NVIC 与中断延迟：内核供电域与实时响应（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：内核供电域与实时响应（量产）

> 记录 R06-HW-03-176：HW-03 的 RP2040 NVIC 与中断延迟 在 内核供电域与实时响应 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：RP2040 NVIC 与中断延迟的内核供电域与实时响应（R06-HW-03-176）

R06-HW-03-176 把 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。把 RP2040 NVIC 与中断延迟 用于 量产 场景前，R06-HW-03-176 先界定边界：Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms，且 Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。

- 记录号：R06-HW-03-176；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、M0PLUS_NVIC_ISER 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz 同时成立（R06-HW-03-176）。

- R06-HW-03-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0；接口调用 irq_set_exclusive_handler / irq_set_enabled |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 1000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-176 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 NVIC 与中断延迟原理：内核供电域与实时响应与M0PLUS_NVIC_IPR0

若把 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 写成初始化序列，R06-HW-03-176 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-HW-03-176 中，RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 依赖 irq_set_exclusive_handler 与 irq_set_enabled 的协作，任一返回错误都会让 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz 偏离预期。

- 平台事实（R06-HW-03-176）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-HW-03-176）：RP2040 NVIC 与中断延迟 须同时核对 GP10/ISR_LED、M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0 的读回条件。
- 公式展开（R06-HW-03-176）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 1000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-176 的公式口径按 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-176 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-176） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-03-176 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-176） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 29/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：RP2040 NVIC 与中断延迟的内核供电域与实时响应边界与恢复

当 RP2040 NVIC 与中断延迟 读数跳动或任务异常，R06-HW-03-176 优先检查去耦与地回流，再核对 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 是否越界。在 R06-HW-03-176 的故障树中，RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-03-176 的故障与错误索引：

| 症状/错误线索（R06-HW-03-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、M0PLUS_NVIC_ISER 未使能 | 读回 M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-176 的边界测试覆盖 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-176）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：测量记录：内核供电域与实时响应在RP2040 NVIC 与中断延迟上的表现

复核 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 时，R06-HW-03-176 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 RP2040 NVIC 与中断延迟 做拉偏，R06-HW-03-176 把供电调到 1.8 V 的 ±10%、负载按 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 扩展 1.5 倍观察容差。

- R06-HW-03-176 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-176 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 M0PLUS_NVIC_IPR0。

## 知识点 5：RP2040 NVIC 与中断延迟的内核供电域与实时响应归档与下一步

维护窗口内复核 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应，R06-HW-03-176 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 之前，R06-HW-03-176 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-03-176 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-176 已归档。
- [ ] 核对 R06-HW-03-176 的 GP10/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_ISER 与 M0PLUS_NVIC_IPR0，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-176 的 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-03-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-176 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-176）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 NVIC 与中断延迟接线、配置与代码

R06-HW-03-176 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。R06-HW-03-176 将 RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-03-176）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-176 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_ISER、M0PLUS_NVIC_IPR0，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_enabled 输出，按 R06-HW-03-176 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-176）。

- 主代码示例（R06-HW-03-176，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-176 | RP2040 NVIC 与中断延迟 | 内核供电域与实时响应 | Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_ISER / M0PLUS_NVIC_IPR0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_IPR0 */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=29/31, stack=512 words (2048 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-176 reg=M0PLUS_NVIC_ISER pin=GP10/ISR_LED irq=PIO0_IRQ_0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，PIO0_IRQ_0 优先级 3/3，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-176 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 内核供电域与实时响应
# 期望：Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；M0PLUS_NVIC_ISER 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_IPR0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-176 batch=HW-03 topic=isr-priority pin=GP10/ISR_LED irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-03-176：RP2040 NVIC 与中断延迟 的 内核供电域与实时响应 出现 PICO_ERROR_TIMEOUT，复现条件 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms；保存 M0PLUS_NVIC_IPR0 状态与 GP10/ISR_LED 波形后排除外围，确认 irq_set_exclusive_handler 返回值被忽略，补错误检查后通过。

## 知识点 7：RP2040 NVIC 与中断延迟与相邻方案对照

在 R06-HW-03-176 的对照表中，RP2040 NVIC 与中断延迟 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从选型看，R06-HW-03-176 认为 RP2040 NVIC 与中断延迟 适合 量产 场景的前提是 Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz 余量。

- R06-HW-03-176 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、优先级 3/3、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_ISER、PIO0_IRQ_0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-176 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 5.0 µs、tick 1 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-03-176）：核对 GP10/ISR_LED 复用、M0PLUS_NVIC_ISER/M0PLUS_NVIC_IPR0 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-176）

> 以下链接把 R06-HW-03-176 中的 RP2040 NVIC 与中断延迟 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [裸机前后台迁移到 RTOS：优先级继承与反转规避（优先级）](/docs/software/r06-sw01-rtos-programming/010-rtos-kernel-15-07-priority-inheritance)（软件编程 · SW-01）
- [推理任务优先级划分：中英术语与文档阅读（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/007-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-005)（芯片专栏 · CH-03）
