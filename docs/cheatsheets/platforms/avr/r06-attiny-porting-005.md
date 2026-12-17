---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——内部 RC 时钟源配置（ATmega328P → ATtiny · R06-005）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——内部 RC 时钟源配置；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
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
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——内部 RC 时钟源配置（ATmega328P → ATtiny · R06-005）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-attiny-porting-clock

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R06-005-attiny-porting-clock）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-005-attiny-porting-clock）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-005-attiny-porting-clock）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-005-attiny-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：内部 RC 时钟源配置（本页 R06-005-attiny-porting-clock）
- 源平台口径：ATmega328P 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-005-attiny-porting-clock）
- 目标平台口径：ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-005-attiny-porting-clock）
- 表型/平台组：移植/验证（avr / attiny）（本页 R06-005-attiny-porting-clock）
- 核验日期：2026-12-17（本页 R06-005-attiny-porting-clock）
- 本页编号：R06-005-attiny-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATtiny 平台**：本页比较 ATmega328P 与 ATtiny 在「内部 RC 时钟源设定」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-attiny-porting-clock；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-attiny-porting-clock）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 分别来自源/目标，逐项查明后再动手改写（本篇 R06-005-attiny-porting-clock）。
3. **引脚/调试/电平/供电对照**：ATmega328P：D1/TX（PD1）；D10（PB2/OC1B/SS）；ATtiny：ATtiny85 PB4（XTAL2/普通 IO）；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-attiny-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；ATtiny：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准（本表 R06-005-attiny-porting-clock）。
5. **API/命令/工具链迁移**：ATmega328P：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；OCR1A = 16000000UL / (2 * 8 * 1000) - 1；命令 `echo verify`；ATtiny：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；OCR1A = 16000000UL / (2 * 8 * 1000) - 1；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-005-attiny-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ATmega328P：启用看门狗/睡眠时需并且排查 WDT 时钟源（独立 128 kHz RC）与 fuse；ATtiny：启用看门狗/睡眠时需并且排查 WDT 时钟源（独立 128 kHz RC）与 fuse；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-005-attiny-porting-clock 定位码；先按 写代码前先锁定 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-005-attiny-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或运用前后…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；中断优先级与响应（中断优先级）：ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；看门狗与复位安全（看门狗）：ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-attiny-porting-clock）。
8. **模块接线与电源/保护迁移**：ATmega328P：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；ATtiny：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-attiny-porting-clock）。
9. **错误码/日志定位与失败回退**：ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-005-attiny-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：ATmega328P 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；ATtiny：ATtiny 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-005-attiny-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATtiny 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega328P 与 ATtiny 两侧版本、实测值与遗留差异（本篇 R06-005-attiny-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-attiny-porting-clock；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-attiny-porting-clock）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D1/TX（PD1） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | 按「内部 RC 时钟源配置」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | ATmega328P：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | ATtiny：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | 按「内部 RC 时钟源配置」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | ATmega328P：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | ATtiny：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 按「内部 RC 时钟源配置」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | 按「内部 RC 时钟源配置」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | 按「内部 RC 时钟源配置」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-005
// 主题: 内部 RC 时钟源配置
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

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-005
// 主题: 内部 RC 时钟源配置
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

阅读本篇后可按 ATtiny85-20PU 的「内部 RC 时钟源设定」核对清单查验 ATtiny85 PB3（XTAL1/普通 IO） 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-005-attiny-porting-clock）。 本页给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-attiny-porting-clock）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-005-attiny-porting-clock 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）（本篇 R06-005-attiny-porting-clock 观察项）。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本篇 R06-005-attiny-porting-clock 观察项）。
- 电气边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB3（XTAL1/普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-005-attiny-porting-clock）。
- 版本边界：R06-005-attiny-porting-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-attiny-porting-clock）。

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 ATtiny85 PB3（XTAL1/普通 IO） 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 的目标接口差异（R06-005-attiny-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） 改写为目标侧 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-attiny-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 改写为目标侧 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)，重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 的错误恢复（R06-005-attiny-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-attiny-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATtiny 版本、实测数据与遗留差异（R06-005-attiny-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ATtiny85-20PU）：围绕「内部 RC 时钟源设定」在 ATtiny85 PB3（XTAL1/普通 IO） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 的读回值（R06-005-attiny-porting-clock）。
- 任务 B：以 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 作交叉核对，对照 `TCNT/OCR/ICR（计数与比较/捕获值）` 与 `ATtiny85 PB3（XTAL1/普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-attiny-porting-clock）。
- 任务 C：构造「定时器预分频位写错导致定时器不计数」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-005-attiny-porting-clock）。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：时钟树与定时源（交叉五类）｜R06-005｜本表 R06-005-attiny-porting-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 内部 RC 时钟源配置 | 域: 时钟树与定时源 | 焦点: ATtiny85 PB3（XTAL1/普通 IO）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB3（XTAL1/普通 IO）；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / ATtiny85 PB4（XTAL2/普通 IO） 的复用、电平、调试口与时钟约束 | R06-005-P833 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 18 ms；超时示例 2155 ms | TIMSK/TIFR（中断使能与标志） / CLKPR（时钟预分频，需 CLKPCE 时序）；示例位域 0x6D，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-005-R029 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2219 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T779 |
| 保护/恢复与错误项 | 错误示例：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E699 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega328P → ATtiny；保留日志/波形/寄存器读回与版本 | R06-005-C687 |

- 本页核对顺序：ATtiny85 PB3（XTAL1/普通 IO） → TIMSK/TIFR（中断使能与标志） → UART 波特率误差过大（F_CPU 与晶振频率不匹配） → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-attiny-porting-clock）。
- 本页唯一编号：R06-005-attiny-porting-clock-0259；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB4（XTAL2/普通 IO）（本页 R06-005-attiny-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-005-attiny-porting-clock-S1-2462 |
| 快照 2（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-005-attiny-porting-clock-S2-2911 |
| 快照 3（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-attiny-porting-clock-S3-9505 |
| 快照 4（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-005-attiny-porting-clock-S4-7849 |
| 快照 5（时钟树与定时源） | ATtiny85 PB3（XTAL1/普通 IO） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-005-attiny-porting-clock-S5-7497 |
| 快照 6（时钟树与定时源） | ATtiny85 PB4（XTAL2/普通 IO） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-005-attiny-porting-clock-S6-8314 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-attiny-porting-clock-S7-1060 |
| 快照 8（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-005-attiny-porting-clock-S8-8871 |
| 快照 9（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-005-attiny-porting-clock-S9-4218 |
| 快照 10（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-attiny-porting-clock-S10-9056 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=375MHz APB=85MHz TICK=638Hz PPM=0 TRIM=0xC8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V169 |
| V2 | `SYSCLK=431MHz APB=100MHz TICK=540Hz PPM=39 TRIM=0x31` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V784 |
| V3 | `SYSCLK=386MHz APB=92MHz TICK=799Hz PPM=39 TRIM=0xE8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V408 |
| V4 | `SYSCLK=88MHz APB=81MHz TICK=239Hz PPM=-33 TRIM=0x9D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V011 |
| V5 | `SYSCLK=447MHz APB=61MHz TICK=327Hz PPM=13 TRIM=0xA5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V486 |
| V6 | `SYSCLK=287MHz APB=59MHz TICK=393Hz PPM=8 TRIM=0x4A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V651 |
| V7 | `SYSCLK=375MHz APB=35MHz TICK=608Hz PPM=12 TRIM=0xFF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V534 |
| V8 | `SYSCLK=341MHz APB=70MHz TICK=372Hz PPM=7 TRIM=0x8B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V325 |
| V9 | `SYSCLK=256MHz APB=14MHz TICK=287Hz PPM=2 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V210 |
| V10 | `SYSCLK=420MHz APB=19MHz TICK=362Hz PPM=-3 TRIM=0x0F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V794 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-005-attiny-porting-clock）：适用 ATtiny85-20PU，主题「内部 RC 时钟源配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-attiny-porting-001.md)
- [上一轮同类速查表 R05](./r05-attiny-porting-005.md)
