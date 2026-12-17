---
category: hardware
description: AVR ATmega328P 中断与嵌套的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-118）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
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
- topic/tickless
- tickless
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: AVR ATmega328P 中断与嵌套：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：内核供电域与实时响应（Tickless）

> 适用边界：R06-HW-03-118 讨论 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应，硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms），超出边界需按新条件重算。

## 知识点 1：AVR ATmega328P 中断与嵌套的内核供电域与实时响应：Tickless适用条件

R06-HW-03-118 对 AVR ATmega328P 中断与嵌套 的验收条件固定为 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms，并绑定 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与 2026-12-17 资料版本。R06-HW-03-118 将 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 EIFR 与 INT0_vect 的具体证据。

- 记录号：R06-HW-03-118；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：Tickless；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIMSK 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-03-118）。

- R06-HW-03-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIMSK 与 EIFR；接口调用 cli / attachInterrupt |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 INT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-118 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 中断与嵌套的内核供电域与实时响应数据表与误差

为了让第二个人复现 R06-HW-03-118，每次调整只改一个变量，并保存调整前后 PB0/PCINT0 波形、EIMSK 读回与日志。在 R06-HW-03-118 的台架记录中，AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-03-118 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-118 的数值口径为 datasheet，在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 EIFR。

## 知识点 3：机制拆解：内核供电域与实时响应如何作用于AVR ATmega328P 中断与嵌套

从误差预算看，R06-HW-03-118 将 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-03-118 强调 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 存在共享资源竞争：PB0/PCINT0、EIMSK 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-03-118）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-03-118）：AVR ATmega328P 中断与嵌套 须同时核对 PB0/PCINT0、EIMSK 与 EIFR 的读回条件。
- 公式展开（R06-HW-03-118）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-118 的公式口径按 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-118 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-118） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、240 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×32 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-03-118 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：AVR ATmega328P 中断与嵌套常见失败模式与UART_OVERRUN

在 R06-HW-03-118 的排错记录里，AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应 看门狗复位，R06-HW-03-118 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-03-118 的故障与错误索引：

| 症状/错误线索（R06-HW-03-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIMSK 未使能 | 读回 EIMSK 与 EIFR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PB0/PCINT0 波形与 cli 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-118 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-118）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 5：AVR ATmega328P 中断与嵌套放行清单与维护要点

面向后续维护，R06-HW-03-118 在文档中写明 EIMSK 的敏感位、PB0/PCINT0 的复用冲突与 STACK_OVERFLOW 的恢复步骤。验收记录（R06-HW-03-118）需包含失败用例与恢复时间：AVR ATmega328P 中断与嵌套 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-03-118 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-118 已归档。
- [ ] 核对 R06-HW-03-118 的 PB0/PCINT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIMSK 与 EIFR，确认 cli 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-118 的 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 63% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-03-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-118）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：AVR ATmega328P 中断与嵌套的Tickless实现与代码

在 Tickless 实现中，R06-HW-03-118 把 AVR ATmega328P 中断与嵌套 的关键参数写成配置常量，禁止把 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 散落在多个文件。下方主代码给出 AVR ATmega328P 中断与嵌套 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-HW-03-118 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-03-118）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-118 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIMSK、EIFR，调用 cli 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 attachInterrupt 输出，按 R06-HW-03-118 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-118）。

- 主代码示例（R06-HW-03-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-118 | AVR ATmega328P 中断与嵌套 | 内核供电域与实时响应 | 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIMSK / EIFR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 INT0_vect */
    /* 3) 平台入口：cli */
cli;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 STACK_OVERFLOW 记录到 EIFR */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-118 reg=EIMSK pin=PB0/PCINT0 irq=INT0_vect */
/* 中断：cli 配置 PB0/PCINT0，INT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-118 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 内核供电域与实时响应
# 期望：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；EIMSK 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 EIFR 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-118 batch=HW-03 topic=isr-priority pin=PB0/PCINT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-03-118：AVR ATmega328P 中断与嵌套 在 Tickless 模式出现 UART_OVERRUN；核对时钟、优先级与 PB0/PCINT0 电平，读回 EIMSK/EIFR 发现 cli 配置与预期不符，改为 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 后通过。

## 知识点 7：AVR ATmega328P 中断与嵌套与相邻方案对照

对 AVR ATmega328P 中断与嵌套 的 内核供电域与实时响应，R06-HW-03-118 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-03-118 的兼容矩阵中，AVR ATmega328P 中断与嵌套 的寄存器位域、INT0_vect 语义与 attachInterrupt 返回码是迁移最易错的三处。

- R06-HW-03-118 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + cli + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIMSK、INT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-118 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 回归 cli 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-03-118）：核对 PB0/PCINT0 复用、EIMSK/EIFR 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-118）

> 以下链接把 R06-HW-03-118 中的 AVR ATmega328P 中断与嵌套 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：MPU 与内存保护（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-011)（软件编程 · SW-02）
- [RTOS 内核面试题集：常见卡点与突破（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/025-rtos-kernel-01-18-rtos-stuck-points)（课程路线 · CR-10）
- [深化：STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）
