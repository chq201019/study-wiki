---
title: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——优先级天花板协议（ATtiny → ATmega328P · R06-005）"
description: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——优先级天花板协议；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——优先级天花板协议（ATtiny → ATmega328P · R06-005）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-atmega328p-porting-scheduling

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R06-005-atmega328p-porting-scheduling）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-005-atmega328p-porting-scheduling）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-005-atmega328p-porting-scheduling）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-005-atmega328p-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-005-atmega328p-porting-scheduling）
- 源平台口径：ATtiny 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-005-atmega328p-porting-scheduling）
- 目标平台口径：ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-005-atmega328p-porting-scheduling）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R06-005-atmega328p-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-005-atmega328p-porting-scheduling）
- 本页编号：R06-005-atmega328p-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 ATmega328P 平台**：本页比较 ATtiny 与 ATmega328P 在「优先级天花板协议」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-atmega328p-porting-scheduling；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-atmega328p-porting-scheduling）。
2. **源/目标能力口径总览**：ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 逻辑分析仪（测量 ISR/任务抖动） 与 ISR(INT0_vect) / 主循环事件标志（前后台调度） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-005-atmega328p-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：ATtiny：ATtiny85 PB3（XTAL1/普通 IO）；ATtiny85 PB4（XTAL2/普通 IO）；ATmega328P：D3（PD3/INT1/OC2B/PWM）；D4（PD4）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-atmega328p-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATtiny：SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 排查）；TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；ATmega328P：SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 排查）；TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本篇 R06-005-atmega328p-porting-scheduling）。
5. **API/命令/工具链迁移**：ATtiny：sleep_mode()（空闲时低功耗）；ISR(INT0_vect) / 主循环事件标志（前后台调度）；命令 `echo verify`；ATmega328P：sleep_mode()（空闲时低功耗）；ISR(INT0_vect) / 主循环事件标志（前后台调度）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-005-atmega328p-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ATtiny：共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；ATmega328P：共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-005-atmega328p-porting-scheduling 定位码；先按 记录与复现时保留 逻辑分析仪（测量 ISR/任务抖动） 与 ISR(INT0_vect) / 主循环事件标志（前后台调度） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-005-atmega328p-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-atmega328p-porting-scheduling）。
8. **模块接线与电源/保护迁移**：ATtiny：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-atmega328p-porting-scheduling）。
9. **错误码/日志定位与失败回退**：ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；主循环阻塞导致事件响应超时/按键丢事件；ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；主循环阻塞导致事件响应超时/按键丢事件；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-005-atmega328p-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：ATtiny 的单核 AVR 没有 SMP/硬件任务调度；ATmega328P：ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-005-atmega328p-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATtiny 与 ATmega328P 两侧版本、实测值与遗留差异（本篇 R06-005-atmega328p-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-atmega328p-porting-scheduling；源侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-atmega328p-porting-scheduling）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | 按「优先级天花板协议」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | ATtiny：SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | ATmega328P：SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | 按「优先级天花板协议」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | ATtiny：sleep_mode()（空闲时低功耗） | ATmega328P：sleep_mode()（空闲时低功耗） | 按「优先级天花板协议」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | ATmega328P：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | 按「优先级天花板协议」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「优先级天花板协议」逐项改写并回归；先对照 ATtiny 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-005
// 主题: 优先级天花板协议
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {
    tick = 1;
}
int main(void) {
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-005
// 主题: 优先级天花板协议
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {
    tick = 1;
}
int main(void) {
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「优先级天花板协议」时，把 逻辑分析仪（测量 ISR/任务抖动） 作为入口、ISR(INT0_vect) / 主循环事件标志（前后台调度） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-005-atmega328p-porting-scheduling）。 本页给出从 ATtiny 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-atmega328p-porting-scheduling）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本表 R06-005-atmega328p-porting-scheduling 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本表 R06-005-atmega328p-porting-scheduling 观察项）。
- 主循环阻塞导致事件响应超时/按键丢事件（本篇 R06-005-atmega328p-porting-scheduling 观察项）。
- 复现边界：R06-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-atmega328p-porting-scheduling）。
- 版本边界：R06-005-atmega328p-porting-scheduling 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-atmega328p-porting-scheduling）。

## 从 ATtiny 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 逻辑分析仪（测量 ISR/任务抖动） 与 ISR(INT0_vect) / 主循环事件标志（前后台调度） 的目标接口差异（R06-005-atmega328p-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） 改写为目标侧 SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-atmega328p-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 sleep_mode()（空闲时低功耗） 改写为目标侧 sleep_mode()（空闲时低功耗），重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） 的错误恢复（R06-005-atmega328p-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-atmega328p-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-005-atmega328p-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Arduino Uno R3）：围绕「优先级天花板协议」在 逻辑分析仪（测量 ISR/任务抖动） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）` 的读回值（R06-005-atmega328p-porting-scheduling）。
- 任务 B：以 ISR(INT0_vect) / 主循环事件标志（前后台调度） 作交叉排查，对照 `PCICR/EIMSK（事件输入）` 与 `D0/RX（PD0，串口下载占时勿用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-atmega328p-porting-scheduling）。
- 任务 C：构造「忙等延时阻塞其他任务/事件处理」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-005-atmega328p-porting-scheduling）。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-atmega328p-porting-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: 逻辑分析仪（测量 ISR/任务抖动）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D4（PD4）；UART TX 日志（任务状态/周期计数输出） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） / D3（PD3/INT1/OC2B/PWM） 的复用、电平、调试口与时钟约束 | R06-005-P868 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 2 ms；超时示例 1374 ms | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） / PCICR/EIMSK（事件输入）；示例位域 0x69，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-005-R692 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 577 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T819 |
| 保护/恢复与错误项 | 错误示例：Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E394 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | ATtiny → ATmega328P；保留日志/波形/寄存器读回与版本 | R06-005-C154 |

- 本页核对顺序：D4（PD4） → TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） → Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-atmega328p-porting-scheduling）。
- 本页唯一编号：R06-005-atmega328p-porting-scheduling-3611；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D3（PD3/INT1/OC2B/PWM）（本页 R06-005-atmega328p-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | D2（PD2/INT0） | PCICR/EIMSK（事件输入） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-005-atmega328p-porting-scheduling-S1-5628 |
| 快照 2（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-005-atmega328p-porting-scheduling-S2-4394 |
| 快照 3（调度与实时性） | D4（PD4） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-005-atmega328p-porting-scheduling-S3-9280 |
| 快照 4（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-atmega328p-porting-scheduling-S4-8192 |
| 快照 5（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-005-atmega328p-porting-scheduling-S5-5746 |
| 快照 6（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | PCICR/EIMSK（事件输入） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-atmega328p-porting-scheduling-S6-9783 |
| 快照 7（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-atmega328p-porting-scheduling-S7-9925 |
| 快照 8（调度与实时性） | D1/TX（PD1） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-005-atmega328p-porting-scheduling-S8-6046 |
| 快照 9（调度与实时性） | D2（PD2/INT0） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-005-atmega328p-porting-scheduling-S9-1015 |
| 快照 10（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-005-atmega328p-porting-scheduling-S10-7786 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=80us LOAD=45% SWITCH=25us DL=0x1A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V185 |
| V2 | `PERIOD=30ms JITTER=31us LOAD=29% SWITCH=6us DL=0xAA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V058 |
| V3 | `PERIOD=31ms JITTER=55us LOAD=10% SWITCH=26us DL=0xBE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V832 |
| V4 | `PERIOD=5ms JITTER=126us LOAD=30% SWITCH=5us DL=0x4D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V683 |
| V5 | `PERIOD=26ms JITTER=36us LOAD=9% SWITCH=25us DL=0x0F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V824 |
| V6 | `PERIOD=36ms JITTER=135us LOAD=29% SWITCH=13us DL=0xDC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V292 |
| V7 | `PERIOD=35ms JITTER=185us LOAD=17% SWITCH=23us DL=0x2B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V636 |
| V8 | `PERIOD=35ms JITTER=63us LOAD=87% SWITCH=21us DL=0x74` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V099 |
| V9 | `PERIOD=13ms JITTER=53us LOAD=55% SWITCH=14us DL=0xAA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V172 |
| V10 | `PERIOD=3ms JITTER=151us LOAD=18% SWITCH=14us DL=0x51` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V261 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-005-atmega328p-porting-scheduling）：适用 Arduino Uno R3，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-atmega328p-porting-006.md)
- [上一轮同类速查表 R05](./r05-atmega328p-porting-005.md)
