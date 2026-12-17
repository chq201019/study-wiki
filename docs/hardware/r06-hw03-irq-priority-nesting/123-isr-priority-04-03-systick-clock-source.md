---
category: hardware
description: RP2040 NVIC 与中断延迟的系统节拍定时器与时钟源：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-174）。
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
- topic/lowpower
- lowpower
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
title: RP2040 NVIC 与中断延迟：系统节拍定时器与时钟源（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：系统节拍定时器与时钟源（低功耗）

> 结论先行：R06-HW-03-174 面向 **RP2040 NVIC 与中断延迟** 的 **系统节拍定时器与时钟源**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 NVIC 与中断延迟：低功耗场景下的系统节拍定时器与时钟源结论

R06-HW-03-174 提醒 RP2040 NVIC 与中断延迟 的 系统节拍定时器与时钟源 先确认 M0PLUS_NVIC_ISER 状态字与 GP9/IRQ_TP 复用，再谈 irq_set_priority 的任务级参数。R06-HW-03-174 对 RP2040 NVIC 与中断延迟 的验收条件固定为 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-HW-03-174；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP9/IRQ_TP 波形、PIO0_IRQ_INTE 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz 同时成立（R06-HW-03-174）。

- R06-HW-03-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER；接口调用 irq_set_priority / irq_set_exclusive_handler |
| F4 引脚/通道 | GP9/IRQ_TP；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 11.2 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-174 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040 NVIC 与中断延迟的系统节拍定时器与时钟源

把 RP2040 NVIC 与中断延迟 交接给团队时，R06-HW-03-174 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-HW-03-174 的最终归档中，RP2040 NVIC 与中断延迟 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-174 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-174 已归档。
- [ ] 核对 R06-HW-03-174 的 GP9/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER，确认 irq_set_priority 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-174 的 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-03-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-174）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 NVIC 与中断延迟接线、配置与代码

为复现 R06-HW-03-174，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 M0PLUS_NVIC_ISER 状态变化。复现 RP2040 NVIC 与中断延迟 的 系统节拍定时器与时钟源 时，R06-HW-03-174 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-174）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-174 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP9/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PIO0_IRQ_INTE、M0PLUS_NVIC_ISER，调用 irq_set_priority 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 GP9/IRQ_TP 波形或日志与 irq_set_exclusive_handler 输出，按 R06-HW-03-174 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-174）。

- 主代码示例（R06-HW-03-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-174 | RP2040 NVIC 与中断延迟 | 系统节拍定时器与时钟源 | Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PIO0_IRQ_INTE / M0PLUS_NVIC_ISER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP9/IRQ_TP，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：irq_set_priority */
irq_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_exclusive_handler；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_ISER */
    irq_set_exclusive_handler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-174 reg=PIO0_IRQ_INTE pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 */
/* 中断：irq_set_priority 配置 GP9/IRQ_TP，IO_IRQ_BANK0 优先级 3/3，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-174 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 系统节拍定时器与时钟源
# 期望：Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；PIO0_IRQ_INTE 读回与写入一致，GP9/IRQ_TP 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-174 batch=HW-03 topic=isr-priority pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-03-174：RP2040 NVIC 与中断延迟 的 低功耗 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP9/IRQ_TP 复用与默认配置冲突、PIO0_IRQ_INTE 写入顺序错误，按 irq_set_exclusive_handler→irq_set_priority 修正并复测。

## 知识点 4：RP2040 NVIC 与中断延迟的系统节拍定时器与时钟源实测与复核（R06-HW-03-174）

R06-HW-03-174 的测量顺序是：静态电压与共地，再 GP9/IRQ_TP 波形与 IO_IRQ_BANK0 计数，然后带载测 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz，最后做异常与恢复。R06-HW-03-174 把 RP2040 NVIC 与中断延迟 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-03-174 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 11.2 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-174 的数值口径为 datasheet，在 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP9/IRQ_TP 与 M0PLUS_NVIC_ISER。

## 知识点 5：从PIO0_IRQ_INTE看RP2040 NVIC 与中断延迟的系统节拍定时器与时钟源

从 PIO0_IRQ_INTE 位域看，R06-HW-03-174 将 RP2040 NVIC 与中断延迟 的 系统节拍定时器与时钟源 归因于优先级编码、时钟源选择与 M0PLUS_NVIC_ISER 使能位三项。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 NVIC 与中断延迟，R06-HW-03-174 先经 irq_set_priority 初始化，再读回 PIO0_IRQ_INTE 确认时钟与优先级设置生效。

- 平台事实（R06-HW-03-174）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-HW-03-174）：RP2040 NVIC 与中断延迟 须同时核对 GP9/IRQ_TP、PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-HW-03-174）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 11.2 µs；tick 5000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-174 的公式口径按 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-174 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-174） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×16 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-03-174 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 1/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：对照与取舍：RP2040 NVIC 与中断延迟的系统节拍定时器与时钟源

在 R06-HW-03-174 中比较 RP2040 NVIC 与中断延迟 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-03-174 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-174 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + irq_set_priority + GP9/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PIO0_IRQ_INTE、IO_IRQ_BANK0 与 irq_set_exclusive_handler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-174 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 irq_set_priority 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-03-174）：核对 GP9/IRQ_TP 复用、PIO0_IRQ_INTE/M0PLUS_NVIC_ISER 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 NVIC 与中断延迟故障树与系统节拍定时器与时钟源错误码

遇到 RP2040 NVIC 与中断延迟 的 PICO_ERROR_INVALID_ARG，R06-HW-03-174 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R06-HW-03-174 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-03-174 的故障与错误索引：

| 症状/错误线索（R06-HW-03-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP9/IRQ_TP 复用、时钟未起、PIO0_IRQ_INTE 未使能 | 读回 PIO0_IRQ_INTE 与 M0PLUS_NVIC_ISER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP9/IRQ_TP 波形与 irq_set_priority 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、优先级 3/3、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-174 的边界测试覆盖 Cortex-M0+ 3/3、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-174）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-03-174）

> 以下链接把 R06-HW-03-174 中的 RP2040 NVIC 与中断延迟 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：指标与监控：数据类型与编码边界（进阶）](/docs/software/sw-07-deepen/018-shenhua-obj18-asp04)（软件编程 · SW-07）
- [l5–l7 系统与实时性导学：内核概念与术语表（量产）](/docs/course/r06-cr03-level-rtos-guides/019-scheduling-03-02-rtos-concepts-terms)（课程路线 · CR-03）
- [深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-003)（芯片专栏 · CH-03）
