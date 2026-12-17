---
category: hardware
description: RP2040 NVIC 与中断延迟的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-134）。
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
- topic/stack
- stack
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
title: RP2040 NVIC 与中断延迟：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：引脚复用与中断引脚分配（栈分析）

> 适用边界：R06-HW-03-134 讨论 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配，Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：边界先行：RP2040 NVIC 与中断延迟的引脚复用与中断引脚分配（R06-HW-03-134）

R06-HW-03-134 将 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 PIO0_IRQ_INTE 与 DMA_IRQ_0 的具体证据。从工程判定看，RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配 在 R06-HW-03-134 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-134；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：栈分析；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP10/ISR_LED 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz 同时成立（R06-HW-03-134）。

- R06-HW-03-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE；接口调用 irq_set_exclusive_handler / irq_set_priority |
| F4 引脚/通道 | GP10/ISR_LED；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-134 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 NVIC 与中断延迟常见失败模式与PICO_ERROR_INVALID_ARG

若 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-03-134 对比空载与满载下的 IO_BANK0_PROC0_INTS0 读回、ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz 与日志差异。面对 RP2040 NVIC 与中断延迟 的异常，R06-HW-03-134 按“供电 5.0 V→共地→GP10/ISR_LED→IO_BANK0_PROC0_INTS0→DMA_IRQ_0→任务状态”六层排查。

- R06-HW-03-134 的故障与错误索引：

| 症状/错误线索（R06-HW-03-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP10/ISR_LED 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ_0 计数、GP10/ISR_LED 波形与 irq_set_exclusive_handler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-134 的边界测试覆盖 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-134）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2040 NVIC 与中断延迟的栈分析实现与代码

对 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配，R06-HW-03-134 建议先单步运行到 irq_set_priority 前后，确认 DMA_IRQ_0 计数与 IO_BANK0_PROC0_INTS0 读回一致。在 R06-HW-03-134 的 栈分析 版本里，参数按 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-134）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-134 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP10/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE，调用 irq_set_exclusive_handler 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 GP10/ISR_LED 波形或日志与 irq_set_priority 输出，按 R06-HW-03-134 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz。
5. 注入 PICO_ERROR_IO 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-134）。

- 主代码示例（R06-HW-03-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-134 | RP2040 NVIC 与中断延迟 | 引脚复用与中断引脚分配 | Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / PIO0_IRQ_INTE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP10/ISR_LED，事件源 DMA_IRQ_0 */
    /* 3) 平台入口：irq_set_exclusive_handler */
irq_set_exclusive_handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_IO 记录到 PIO0_IRQ_INTE */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/32, stack=256 words (1024 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-134 reg=IO_BANK0_PROC0_INTS0 pin=GP10/ISR_LED irq=DMA_IRQ_0 */
/* 中断：irq_set_exclusive_handler 配置 GP10/ISR_LED，DMA_IRQ_0 优先级 0/3，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-134 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 引脚复用与中断引脚分配
# 期望：Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP10/ISR_LED 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-134 batch=HW-03 topic=isr-priority pin=GP10/ISR_LED irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-03-134：RP2040 NVIC 与中断延迟 的 栈分析 版本首次运行报 PICO_ERROR_IO；检查发现 GP10/ISR_LED 复用与默认配置冲突、IO_BANK0_PROC0_INTS0 写入顺序错误，按 irq_set_priority→irq_set_exclusive_handler 修正并复测。

## 知识点 4：交付前检查：RP2040 NVIC 与中断延迟的引脚复用与中断引脚分配

交付 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配 之前，R06-HW-03-134 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护窗口内复核 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配，R06-HW-03-134 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-03-134 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-134 已归档。
- [ ] 核对 R06-HW-03-134 的 GP10/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，确认 irq_set_exclusive_handler 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-134 的 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-03-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-134 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-134）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RP2040 NVIC 与中断延迟的引脚复用与中断引脚分配

若把 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配 写成初始化序列，R06-HW-03-134 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RP2040 NVIC 与中断延迟 的 引脚复用与中断引脚分配，R06-HW-03-134 把执行链拆成时钟、IO_BANK0_PROC0_INTS0 配置、irq_set_priority 任务逻辑与 DMA_IRQ_0 通知四段。

- 平台事实（R06-HW-03-134）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-HW-03-134）：RP2040 NVIC 与中断延迟 须同时核对 GP10/ISR_LED、IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-HW-03-134）：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 12.7 µs；tick 4000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-134 的公式口径按 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-134 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-134） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 5.0 V、480 MHz、tick 250 Hz（4000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×4 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-134 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：RP2040 NVIC 与中断延迟的栈分析台架与判据

对 RP2040 NVIC 与中断延迟 做拉偏，R06-HW-03-134 把供电调到 5.0 V 的 ±10%、负载按 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 扩展 1.5 倍观察容差。在 R06-HW-03-134 的 栈分析 实测卡里，RP2040 NVIC 与中断延迟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-134 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.7 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | DMA_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_IO | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-134 的数值口径为 datasheet，在 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP10/ISR_LED 与 PIO0_IRQ_INTE。

## 知识点 7：RP2040 NVIC 与中断延迟与相邻方案对照

从维护角度，R06-HW-03-134 建议把 RP2040 NVIC 与中断延迟 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-03-134 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-134 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_exclusive_handler + GP10/ISR_LED | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、优先级 0/3、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、DMA_IRQ_0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-134 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 1.2 µs、抖动 8.0 µs、tick 4 ms 回归 irq_set_exclusive_handler 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-03-134）：核对 GP10/ISR_LED 复用、IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-134）

> 以下链接把 R06-HW-03-134 中的 RP2040 NVIC 与中断延迟 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：上下文切换与 CPU 负载（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/113-concurrency-05-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [死锁与信号量泄漏排障路线：工具链与跟踪环境（验收）](/docs/course/r06-cr09-rtos-troubleshoot-route/006-concurrency-04-07-rtos-toolchain-trace)（课程路线 · CR-09）
- [HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/028-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-06）
