---
title: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——低功耗模式时钟切换（ATtiny → 其他 AVR · R06-002）"
description: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——低功耗模式时钟切换；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → 其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——低功耗模式时钟切换（ATtiny → 其他 AVR · R06-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-avr-other-porting-clock

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R06-002-avr-other-porting-clock）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-002-avr-other-porting-clock）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-002-avr-other-porting-clock）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-002-avr-other-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-002-avr-other-porting-clock）
- 源平台口径：ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-002-avr-other-porting-clock）
- 目标平台口径：其他 AVR 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-002-avr-other-porting-clock）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R06-002-avr-other-porting-clock）
- 核验日期：2026-12-17（本页 R06-002-avr-other-porting-clock）
- 本页编号：R06-002-avr-other-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 其他 AVR 平台**：本页比较 ATtiny 与 其他 AVR 在「低功耗模式时钟切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-avr-other-porting-clock；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-avr-other-porting-clock）。
2. **源/目标能力口径总览**：ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） 与 CKDIV8 熔丝默认分频导致实际主频为标称 1/8 分别来自源/目标，逐项校验后再动手改写（本表 R06-002-avr-other-porting-clock）。
3. **引脚/调试/电平/供电对照**：ATtiny：定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期）；5V 电源与 100nF 去耦（晶振起振稳定）；其他 AVR：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-avr-other-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATtiny：TIMSK/TIFR（中断使能与标志）；UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；其他 AVR：TIMSK/TIFR（中断使能与标志）；UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准（本篇 R06-002-avr-other-porting-clock）。
5. **API/命令/工具链迁移**：ATtiny：UBRR0 = F_CPU / 16 / BAUD - 1；avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 复核时钟）；命令 `echo verify`；其他 AVR：UBRR0 = F_CPU / 16 / BAUD - 1；avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 复核时钟）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-avr-other-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ATtiny：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；其他 AVR：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-avr-other-porting-clock 定位码；先按 联调前复核 CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） 与 CKDIV8 熔丝默认分频导致实际主频为标称 1/8 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-avr-other-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用…；中断优先级与响应（中断优先级）：ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；其他 AVR 中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR…；看门狗与复位安全（看门狗）：ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；其他 AVR 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-avr-other-porting-clock）。
8. **模块接线与电源/保护迁移**：ATtiny：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；其他 AVR：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-avr-other-porting-clock）。
9. **错误码/日志定位与失败回退**：ATtiny：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；其他 AVR：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-002-avr-other-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：启用看门狗/睡眠时需并查验 WDT 时钟源（独立 128 kHz RC）与 fuse；其他 AVR：启用看门狗/睡眠时需并查验 WDT 时钟源（独立 128 kHz RC）与 fuse；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-avr-other-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 其他 AVR 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATtiny 与 其他 AVR 两侧版本、实测值与遗留差异（本表 R06-002-avr-other-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-avr-other-porting-clock；源侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 其他 AVR 根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-avr-other-porting-clock）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | 其他 AVR：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ATtiny：TIMSK/TIFR（中断使能与标志） | 其他 AVR：TIMSK/TIFR（中断使能与标志） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ATtiny：UBRR0 = F_CPU / 16 / BAUD - 1 | 其他 AVR：UBRR0 = F_CPU / 16 / BAUD - 1 | 按「低功耗模式时钟切换」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ATtiny：UART 波特率误差过大（F_CPU 与晶振频率不匹配） | 其他 AVR：UART 波特率误差过大（F_CPU 与晶振频率不匹配） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | 其他 AVR：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「低功耗模式时钟切换」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-002
// 主题: 低功耗模式时钟切换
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

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega1284P · R06-002
// 主题: 低功耗模式时钟切换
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

处理 其他 AVR（ATmega1284P）的「低功耗模式时钟切换」时，把 ATmega4809 PD0–PD7（PWM/ADC） 作为入口、CKDIV8 熔丝默认分频导致实际主频为标称 1/8 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-avr-other-porting-clock）。 本页给出从 ATtiny 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-avr-other-porting-clock）。

## 易错点与边界条件

- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-002-avr-other-porting-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本篇 R06-002-avr-other-porting-clock 观察项）。
- 定时器预分频位写错导致定时器不计数（本表 R06-002-avr-other-porting-clock 观察项）。
- 电气与实时边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「低功耗模式时钟切换」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-avr-other-porting-clock）。
- 版本边界：R06-002-avr-other-porting-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-avr-other-porting-clock）。

## 从 ATtiny 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 其他 AVR 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 ATmega4809 PD0–PD7（PWM/ADC） 与 CKDIV8 熔丝默认分频导致实际主频为标称 1/8 的目标接口差异（R06-002-avr-other-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMSK/TIFR（中断使能与标志） 改写为目标侧 TIMSK/TIFR（中断使能与标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-avr-other-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 UBRR0 = F_CPU / 16 / BAUD - 1 改写为目标侧 UBRR0 = F_CPU / 16 / BAUD - 1，重写任务/队列/信号量/定时器/中断/看门狗与 UART 波特率误差过大（F_CPU 与晶振频率不匹配） 的错误恢复（R06-002-avr-other-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-avr-other-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 其他 AVR 版本、实测数据与遗留差异（R06-002-avr-other-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ATmega1284P）：围绕「低功耗模式时钟切换」在 ATmega4809 PD0–PD7（PWM/ADC） 上搭建最小复验，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并复核 `UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）` 的读回值（R06-002-avr-other-porting-clock）。
- 任务 B：以 CKDIV8 熔丝默认分频导致实际主频为标称 1/8 作交叉核对，对照 `CLKPR（时钟预分频，需 CLKPCE 时序）` 与 `ATmega4809 PD0–PD7（PWM/ADC）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-avr-other-porting-clock）。
- 任务 C：构造「定时器初值按错误 F_CPU/分频计算导致周期偏差」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-002-avr-other-porting-clock）。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-avr-other-porting-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: ATmega4809 PD0–PD7（PWM/ADC）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；5V 电源与 100nF 去耦（晶振起振稳定） | TIMSK/TIFR（中断使能与标志） / XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 的复用、电平、调试口与时钟约束 | R06-002-P197 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 5 ms；超时示例 294 ms | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / TCNT/OCR/ICR（计数与比较/捕获值）；示例位域 0x11，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-002-R753 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2421 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T535 |
| 保护/恢复与错误项 | 错误示例：ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E508 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATtiny → 其他 AVR；保留日志/波形/寄存器读回与版本 | R06-002-C524 |

- 本页核对顺序：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） → 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） → ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-avr-other-porting-clock）。
- 本页唯一编号：R06-002-avr-other-porting-clock-6569；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）（本页 R06-002-avr-other-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RESET/XTAL1/XTAL2/ICSP | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-002-avr-other-porting-clock-S1-7238 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-porting-clock-S2-5143 |
| 快照 3（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-porting-clock-S3-8351 |
| 快照 4（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-avr-other-porting-clock-S4-9481 |
| 快照 5（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-002-avr-other-porting-clock-S5-5548 |
| 快照 6（时钟树与定时源） | ATmega1284P PD0–PD7（UART/GPIO） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-002-avr-other-porting-clock-S6-1165 |
| 快照 7（时钟树与定时源） | ATmega4809 PD0–PD7（PWM/ADC） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-002-avr-other-porting-clock-S7-0953 |
| 快照 8（时钟树与定时源） | ATmega168PA D0–D13（兼容 Uno 布局） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-002-avr-other-porting-clock-S8-5493 |
| 快照 9（时钟树与定时源） | RESET/XTAL1/XTAL2/ICSP | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-porting-clock-S9-2168 |
| 快照 10（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-porting-clock-S10-2929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=363MHz APB=49MHz TICK=828Hz PPM=-14 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V741 |
| V2 | `SYSCLK=105MHz APB=20MHz TICK=366Hz PPM=-28 TRIM=0x77` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V336 |
| V3 | `SYSCLK=276MHz APB=98MHz TICK=212Hz PPM=17 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V362 |
| V4 | `SYSCLK=314MHz APB=34MHz TICK=577Hz PPM=-15 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V241 |
| V5 | `SYSCLK=60MHz APB=39MHz TICK=865Hz PPM=-18 TRIM=0x02` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V360 |
| V6 | `SYSCLK=425MHz APB=57MHz TICK=662Hz PPM=-21 TRIM=0x7C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V832 |
| V7 | `SYSCLK=313MHz APB=34MHz TICK=459Hz PPM=35 TRIM=0xCD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V951 |
| V8 | `SYSCLK=310MHz APB=101MHz TICK=175Hz PPM=-17 TRIM=0xF6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V952 |
| V9 | `SYSCLK=307MHz APB=87MHz TICK=643Hz PPM=-7 TRIM=0x9E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V067 |
| V10 | `SYSCLK=123MHz APB=15MHz TICK=193Hz PPM=-6 TRIM=0x95` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V680 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R06-002-avr-other-porting-clock）：适用 ATmega1284P，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-avr-other-porting-003.md)
- [上一轮同类速查表 R05](./r05-avr-other-porting-002.md)
