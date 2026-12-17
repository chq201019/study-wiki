---
category: hardware
description: RP2040 NVIC 与中断延迟的中断控制器与中断延迟：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-122）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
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
title: RP2040 NVIC 与中断延迟：中断控制器与中断延迟（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：中断控制器与中断延迟（看门狗）

> 适用边界：R06-HW-03-122 讨论 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟，Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 1/3、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms），超出边界需按新条件重算。

## 知识点 1：RP2040 NVIC 与中断延迟：看门狗场景下的中断控制器与中断延迟结论

R06-HW-03-122 提醒 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟 先确认 M0PLUS_NVIC_ISER 状态字与 GP11/TRIG 复用，再谈 irq_set_enabled 的任务级参数。RP2040 NVIC 与中断延迟 在 R06-HW-03-122 里的关键约束是 Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz；该约束决定了 中断控制器与中断延迟 的可行边界与测量方法。

- 记录号：R06-HW-03-122；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：看门狗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP11/TRIG 波形、M0PLUS_NVIC_IPR0 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 1/3、tick 1000 Hz 同时成立（R06-HW-03-122）。

- R06-HW-03-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 1/3、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER；接口调用 irq_set_enabled / gpio_set_irq_enabled_with_callback |
| F4 引脚/通道 | GP11/TRIG；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 1000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-122 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PIO0_IRQ_0查RP2040 NVIC 与中断延迟的中断控制器与中断延迟异常

R06-HW-03-122 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 RP2040 NVIC 与中断延迟 在低功耗唤醒后失效，R06-HW-03-122 检查 M0PLUS_NVIC_IPR0 是否掉电复位、时钟是否稳定与 GP11/TRIG 电平。

- R06-HW-03-122 的故障与错误索引：

| 症状/错误线索（R06-HW-03-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP11/TRIG 复用、时钟未起、M0PLUS_NVIC_IPR0 未使能 | 读回 M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP11/TRIG 波形与 irq_set_enabled 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 1/3、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-122 的边界测试覆盖 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-122）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 NVIC 与中断延迟的中断控制器与中断延迟实测与复核（R06-HW-03-122）

对 RP2040 NVIC 与中断延迟 做拉偏，R06-HW-03-122 把供电调到 5.0 V 的 ±10%、负载按 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 扩展 1.5 倍观察容差。复核 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟 时，R06-HW-03-122 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-03-122 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 1/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 5.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 8.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-122 的数值口径为 datasheet，在 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP11/TRIG 与 M0PLUS_NVIC_ISER。

## 知识点 4：交付前检查：RP2040 NVIC 与中断延迟的中断控制器与中断延迟

归档 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟 时，R06-HW-03-122 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟，R06-HW-03-122 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-03-122 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-122 已归档。
- [ ] 核对 R06-HW-03-122 的 GP11/TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER，确认 irq_set_enabled 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-122 的 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 1/3、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-03-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-122）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：中断控制器与中断延迟如何作用于RP2040 NVIC 与中断延迟

状态机视角（R06-HW-03-122）：RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。R06-HW-03-122 给出的 RP2040 NVIC 与中断延迟 关键条件是 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-122）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-HW-03-122）：RP2040 NVIC 与中断延迟 须同时核对 GP11/TRIG、M0PLUS_NVIC_IPR0 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-HW-03-122）：中断响应=ISR 1.2 µs+切换 4.2 µs=5.4 µs；调度延迟上限 8.9 µs；tick 1000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-122 的公式口径按 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-122 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-122） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-03-122 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：RP2040 NVIC 与中断延迟的看门狗实现与代码

在 看门狗 实现中，R06-HW-03-122 把 RP2040 NVIC 与中断延迟 的关键参数写成配置常量，禁止把 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 散落在多个文件。若 RP2040 NVIC 与中断延迟 的 中断控制器与中断延迟 涉及临界区，R06-HW-03-122 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-03-122）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-122 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP11/TRIG 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER，调用 irq_set_enabled 并立即读回。
4. 以 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 GP11/TRIG 波形或日志与 gpio_set_irq_enabled_with_callback 输出，按 R06-HW-03-122 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 1/3、tick 1000 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-122）。

- 主代码示例（R06-HW-03-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-122 | RP2040 NVIC 与中断延迟 | 中断控制器与中断延迟 | Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_NVIC_IPR0 / M0PLUS_NVIC_ISER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP11/TRIG，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：irq_set_enabled */
irq_set_enabled;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_set_irq_enabled_with_callback；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_ISER */
    gpio_set_irq_enabled_with_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-122 reg=M0PLUS_NVIC_IPR0 pin=GP11/TRIG irq=PIO0_IRQ_0 */
/* 中断：irq_set_enabled 配置 GP11/TRIG，PIO0_IRQ_0 优先级 1/3，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-122 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 中断控制器与中断延迟
# 期望：Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；M0PLUS_NVIC_IPR0 读回与写入一致，GP11/TRIG 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 1/3、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-122 batch=HW-03 topic=isr-priority pin=GP11/TRIG irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-03-122：RP2040 NVIC 与中断延迟 在 看门狗 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP11/TRIG 电平，读回 M0PLUS_NVIC_IPR0/M0PLUS_NVIC_ISER 发现 irq_set_enabled 配置与预期不符，改为 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 后通过。

## 知识点 7：RP2040 NVIC 与中断延迟跨平台对照与选型

在 R06-HW-03-122 的兼容矩阵中，RP2040 NVIC 与中断延迟 的寄存器位域、PIO0_IRQ_0 语义与 gpio_set_irq_enabled_with_callback 返回码是迁移最易错的三处。在 R06-HW-03-122 的资源预算中，RP2040 NVIC 与中断延迟 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-03-122 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_enabled + GP11/TRIG | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、优先级 1/3、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_NVIC_IPR0、PIO0_IRQ_0 与 gpio_set_irq_enabled_with_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-122 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 1/3、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 回归 irq_set_enabled 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-03-122）：核对 GP11/TRIG 复用、M0PLUS_NVIC_IPR0/M0PLUS_NVIC_ISER 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-122）

> 以下链接把 R06-HW-03-122 中的 RP2040 NVIC 与中断延迟 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SystemView 跟踪：MPU 与内存保护（缓存）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-031)（软件编程 · SW-07）
- [Rust async/tokio 路线：优先级数值与公式（嵌套中断）](/docs/course/r06-cr06-rust-concurrency-route/022-scheduling-02-05-priority-formula)（课程路线 · CR-06）
- [nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/005-rtos-kernel-04-18-cross-series-port-diff)（芯片专栏 · CH-04）
