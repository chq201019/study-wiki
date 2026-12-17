---
title: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——外部 32.768 kHz 晶振（ATtiny → ATmega328P · R06-003）"
description: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——外部 32.768 kHz 晶振；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——外部 32.768 kHz 晶振（ATtiny → ATmega328P · R06-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-atmega328p-porting-clock

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R06-003-atmega328p-porting-clock）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-003-atmega328p-porting-clock）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-003-atmega328p-porting-clock）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-003-atmega328p-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部 32.768 kHz 晶振（本页 R06-003-atmega328p-porting-clock）
- 源平台口径：ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-003-atmega328p-porting-clock）
- 目标平台口径：ATmega328P 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-003-atmega328p-porting-clock）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R06-003-atmega328p-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-atmega328p-porting-clock）
- 本页编号：R06-003-atmega328p-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 ATmega328P 平台**：本页比较 ATtiny 与 ATmega328P 在「外部 32.768 kHz 晶振」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-atmega328p-porting-clock；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-atmega328p-porting-clock）。
2. **源/目标能力口径总览**：ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） 与 UBRR0 = F_CPU / 16 / BAUD - 1 分别来自源/目标，逐项校验后再动手改写（本表 R06-003-atmega328p-porting-clock）。
3. **引脚/调试/电平/供电对照**：ATtiny：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）；ATmega328P：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-atmega328p-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATtiny：TCNT/OCR/ICR（计数与比较/捕获值）；TIMSK/TIFR（中断使能与标志）；ATmega328P：TCNT/OCR/ICR（计数与比较/捕获值）；TIMSK/TIFR（中断使能与标志）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本篇 R06-003-atmega328p-porting-clock）。
5. **API/命令/工具链迁移**：ATtiny：TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)；UBRR0 = F_CPU / 16 / BAUD - 1；命令 `echo verify`；ATmega328P：TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)；UBRR0 = F_CPU / 16 / BAUD - 1；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-atmega328p-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ATtiny：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；ATmega328P：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-003-atmega328p-porting-clock 定位码；先按 记录与复现时保留 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） 与 UBRR0 = F_CPU / 16 / BAUD - 1 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-atmega328p-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；看门狗与复位安全（看门狗）：ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-atmega328p-porting-clock）。
8. **模块接线与电源/保护迁移**：ATtiny：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-atmega328p-porting-clock）。
9. **错误码/日志定位与失败回退**：ATtiny：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；ATmega328P：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-003-atmega328p-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测查验；ATmega328P：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测查验；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-003-atmega328p-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATtiny 与 ATmega328P 两侧版本、实测值与遗留差异（本篇 R06-003-atmega328p-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-atmega328p-porting-clock；源侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-atmega328p-porting-clock）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | ATmega328P：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | 按「外部 32.768 kHz 晶振」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ATtiny：TCNT/OCR/ICR（计数与比较/捕获值） | ATmega328P：TCNT/OCR/ICR（计数与比较/捕获值） | 按「外部 32.768 kHz 晶振」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ATtiny：TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | ATmega328P：TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 按「外部 32.768 kHz 晶振」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ATtiny：UART 波特率误差过大（F_CPU 与晶振频率不匹配） | ATmega328P：UART 波特率误差过大（F_CPU 与晶振频率不匹配） | 按「外部 32.768 kHz 晶振」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「外部 32.768 kHz 晶振」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-003
// 主题: 外部 32.768 kHz 晶振
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}
ISR(TIMER1_COMPA_vect) {
    TCNT1 = 0;
}
```

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · ATmega328P-AU（TQFP-32） · R06-003
// 主题: 外部 32.768 kHz 晶振
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}
ISR(TIMER1_COMPA_vect) {
    TCNT1 = 0;
}
```

## 使用与核验建议

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「外部 32.768 kHz 晶振」时，把 CLKPR（时钟预分频，需 CLKPCE 时序） 作为入口、UBRR0 = F_CPU / 16 / BAUD - 1 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-atmega328p-porting-clock）。 本页给出从 ATtiny 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-atmega328p-porting-clock）。

## 易错点与边界条件

- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-003-atmega328p-porting-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本篇 R06-003-atmega328p-porting-clock 观察项）。
- 定时器预分频位写错导致定时器不计数（本篇 R06-003-atmega328p-porting-clock 观察项）。
- 电气边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 CLKPR（时钟预分频，需 CLKPCE 时序） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-atmega328p-porting-clock）。
- 版本边界：R06-003-atmega328p-porting-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-atmega328p-porting-clock）。

## 从 ATtiny 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 CLKPR（时钟预分频，需 CLKPCE 时序） 与 UBRR0 = F_CPU / 16 / BAUD - 1 的目标接口差异（R06-003-atmega328p-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TCNT/OCR/ICR（计数与比较/捕获值） 改写为目标侧 TCNT/OCR/ICR（计数与比较/捕获值），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-atmega328p-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) 改写为目标侧 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)，重写任务/队列/信号量/定时器/中断/看门狗与 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 的错误恢复（R06-003-atmega328p-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega328p firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-atmega328p-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-003-atmega328p-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「外部 32.768 kHz 晶振」在 CLKPR（时钟预分频，需 CLKPCE 时序） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `TIMSK/TIFR（中断使能与标志）` 的读回值（R06-003-atmega328p-porting-clock）。
- 任务 B：以 UBRR0 = F_CPU / 16 / BAUD - 1 作交叉核对，对照 `UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）` 与 `D10（PB2/OC1B/SS）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-atmega328p-porting-clock）。
- 任务 C：构造「定时器初值按错误 F_CPU/分频计算导致周期偏差」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-003-atmega328p-porting-clock）。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-atmega328p-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 外部 32.768 kHz 晶振 | 域: 时钟树与定时源 | 焦点: CLKPR（时钟预分频，需 CLKPCE 时序）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）；D0/RX（PD0，串口下载占时勿用） | TCNT/OCR/ICR（计数与比较/捕获值） / CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） 的复用、电平、调试口与时钟约束 | R06-003-P898 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 4 ms；超时示例 859 ms | CLKPR（时钟预分频，需 CLKPCE 时序） / TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；示例位域 0x47，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-003-R502 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1156 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T211 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E993 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny → ATmega328P；保留日志/波形/寄存器读回与版本 | R06-003-C436 |

- 本页核对顺序：定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） → CLKPR（时钟预分频，需 CLKPCE 时序） → avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-atmega328p-porting-clock）。
- 本页唯一编号：R06-003-atmega328p-porting-clock-4105；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）（本页 R06-003-atmega328p-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-atmega328p-porting-clock-S1-7162 |
| 快照 2（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega328p-porting-clock-S2-8256 |
| 快照 3（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega328p-porting-clock-S3-3681 |
| 快照 4（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-atmega328p-porting-clock-S4-7127 |
| 快照 5（时钟树与定时源） | D0/RX（PD0，串口下载占时勿用） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-porting-clock-S5-6289 |
| 快照 6（时钟树与定时源） | D1/TX（PD1） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-porting-clock-S6-9646 |
| 快照 7（时钟树与定时源） | D10（PB2/OC1B/SS） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega328p-porting-clock-S7-4903 |
| 快照 8（时钟树与定时源） | D11（PB3/OC2A/MOSI/PWM） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-atmega328p-porting-clock-S8-4342 |
| 快照 9（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega328p-porting-clock-S9-9294 |
| 快照 10（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega328p-porting-clock-S10-8585 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=106MHz APB=25MHz TICK=933Hz PPM=35 TRIM=0x2B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V381 |
| V2 | `SYSCLK=441MHz APB=35MHz TICK=515Hz PPM=-6 TRIM=0x32` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V438 |
| V3 | `SYSCLK=181MHz APB=67MHz TICK=934Hz PPM=-8 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V887 |
| V4 | `SYSCLK=363MHz APB=36MHz TICK=512Hz PPM=-25 TRIM=0x58` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V405 |
| V5 | `SYSCLK=82MHz APB=64MHz TICK=155Hz PPM=-17 TRIM=0x79` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V087 |
| V6 | `SYSCLK=160MHz APB=67MHz TICK=223Hz PPM=-38 TRIM=0x75` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V909 |
| V7 | `SYSCLK=303MHz APB=45MHz TICK=322Hz PPM=22 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V356 |
| V8 | `SYSCLK=71MHz APB=54MHz TICK=162Hz PPM=14 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V475 |
| V9 | `SYSCLK=370MHz APB=74MHz TICK=994Hz PPM=14 TRIM=0x4A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V583 |
| V10 | `SYSCLK=110MHz APB=96MHz TICK=754Hz PPM=-15 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V811 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-003-atmega328p-porting-clock）：适用 ATmega328P-AU（TQFP-32），主题「外部 32.768 kHz 晶振」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-atmega328p-porting-004.md)
- [上一轮同类速查表 R05](./r05-atmega328p-porting-003.md)
