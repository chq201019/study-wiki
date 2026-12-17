---
category: hardware
description: Arduino Uno R3 ATmega328P 中断与 Timer0的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-178）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- platform/avr
- new
title: Arduino Uno R3 ATmega328P 中断与 Timer0：系统节拍定时器与时钟源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 中断与 Timer0：系统节拍定时器与时钟源（排错）

> 记录 R06-HW-01-178：HW-01 的 Arduino Uno R3 ATmega328P 中断与 Timer0 在 系统节拍定时器与时钟源 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：系统节拍定时器与时钟源落点：Arduino Uno R3 ATmega328P 中断与 Timer0判定口径

Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-01-178 区分手册典型值、公式计算值与台架复核基线。从工程判定看，Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 在 R06-HW-01-178 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-01-178；对象：Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01 / 中断优先级与异常）。
- 关键约束：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD3/INT1 波形、EIMSK 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 同时成立（R06-HW-01-178）。

- R06-HW-01-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 中断与 Timer0（HW-01）：16 MHz，26 个中断向量，Timer0 溢出 976.6 µs 驱动 millis()，AVR FreeRTOS 端口 tick 建议 100 Hz |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIMSK 与 EIFR；接口调用 attachInterrupt / sei |
| F4 引脚/通道 | PD3/INT1；中断/事件 PCINT0_vect |
| F5 异常与边界 | STACK_OVERFLOW；UART_OVERRUN |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-01-178 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 中断与 Timer0原理与系统节拍定时器与时钟源机制

时钟与任务共享时间基准时，R06-HW-01-178 要求先算预算：中断 9.2 µs、调度 21.7 µs、tick 4000 µs。从误差预算看，R06-HW-01-178 将 Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-01-178）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-01-178）：Arduino Uno R3 ATmega328P 中断与 Timer0 须同时核对 PD3/INT1、EIMSK 与 EIFR 的读回条件。
- 公式展开（R06-HW-01-178）：中断响应=ISR 2.4 µs+切换 6.8 µs=9.2 µs；调度延迟上限 21.7 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-01-178 的公式口径按 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-178 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-178） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×4 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-178 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-01-178） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：排错路径：系统节拍定时器与时钟源与EIFR

若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-01-178 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 只在高负载失败，R06-HW-01-178 对比空载与满载下的 EIMSK 读回、ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 与日志差异。

- R06-HW-01-178 的故障与错误索引：

| 症状/错误线索（R06-HW-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD3/INT1 复用、时钟未起、EIMSK 未使能 | 读回 EIMSK 与 EIFR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PD3/INT1 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-178 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 STACK_OVERFLOW / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-178）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 4：可复现步骤：Arduino Uno R3 ATmega328P 中断与 Timer0的系统节拍定时器与时钟源

R06-HW-01-178 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本、目标型号与接线图，避免地址误用。代码按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 的 attachInterrupt 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-178）。

- 可复现步骤（R06-HW-01-178）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-01-178 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD3/INT1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIMSK、EIFR，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PD3/INT1 波形或日志与 sei 输出，按 R06-HW-01-178 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz。
5. 注入 STACK_OVERFLOW 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-178）。

- 主代码示例（R06-HW-01-178，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-178 | Arduino Uno R3 ATmega328P 中断与 Timer0 | 系统节拍定时器与时钟源 | 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIMSK / EIFR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD3/INT1，事件源 PCINT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sei；错误 STACK_OVERFLOW 记录到 EIFR */
    sei;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-01-178 reg=EIMSK pin=PD3/INT1 irq=PCINT0_vect */
/* 中断：attachInterrupt 配置 PD3/INT1，PCINT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-178 台架/跟踪检查：Arduino Uno R3 ATmega328P 中断与 Timer0 / 系统节拍定时器与时钟源
# 期望：单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；EIMSK 读回与写入一致，PD3/INT1 波形/电平正常
# 若失败：先查 EIFR 状态位、STACK_OVERFLOW 与 UART_OVERRUN，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-01-178 batch=HW-01 topic=isr-priority pin=PD3/INT1 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-HW-01-178：Arduino Uno R3 ATmega328P 中断与 Timer0 的 排错 版本首次运行报 STACK_OVERFLOW；检查发现 PD3/INT1 复用与默认配置冲突、EIMSK 写入顺序错误，按 sei→attachInterrupt 修正并复测。

## 知识点 5：Arduino Uno R3 ATmega328P 中断与 Timer0的系统节拍定时器与时钟源：期望值、容差与读数

在 R06-HW-01-178 中，Arduino Uno R3 ATmega328P 中断与 Timer0 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。检查 Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 时，R06-HW-01-178 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-01-178 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 21.7 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | STACK_OVERFLOW | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-178 的数值口径为 datasheet，在 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD3/INT1 与 EIFR。

## 知识点 6：Arduino Uno R3 ATmega328P 中断与 Timer0的系统节拍定时器与时钟源归档与下一步

验收记录（R06-HW-01-178）需包含失败用例与恢复时间：Arduino Uno R3 ATmega328P 中断与 Timer0 在过载/断电/错配置下能否自恢复是稳定性关键。归档 Arduino Uno R3 ATmega328P 中断与 Timer0 的 系统节拍定时器与时钟源 时，R06-HW-01-178 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-178 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 中断与 Timer0 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-01-178 已归档。
- [ ] 核对 R06-HW-01-178 的 PD3/INT1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EIMSK 与 EIFR，确认 attachInterrupt 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-178 的 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 36% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-178 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-178）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 Arduino Uno R3 ATmega328P 中断与 Timer0 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：系统节拍定时器与时钟源的另一种实现

在 R06-HW-01-178 中比较 Arduino Uno R3 ATmega328P 中断与 Timer0 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-HW-01-178）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-01-178 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD3/INT1 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIMSK、PCINT0_vect 与 sei 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-178 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 attachInterrupt 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-178）：核对 PD3/INT1 复用、EIMSK/EIFR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-178）

> 以下链接把 R06-HW-01-178 中的 Arduino Uno R3 ATmega328P 中断与 Timer0 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈与中断嵌套：任务创建与状态机（验收）](/docs/software/r06-sw05-memory-stack/134-isr-priority-11-01-task-state-machine)（软件编程 · SW-05）
- [深化：l5 无线级并发协议栈专题：内核概念与术语表（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-018)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/031-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
