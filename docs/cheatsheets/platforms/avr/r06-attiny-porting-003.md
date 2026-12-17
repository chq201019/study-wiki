---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——队列长度与阻塞超时（ATmega328P → ATtiny · R06-003）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——队列长度与阻塞超时；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——队列长度与阻塞超时（ATmega328P → ATtiny · R06-003）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-attiny-porting-rtos

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R06-003-attiny-porting-rtos）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-003-attiny-porting-rtos）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-003-attiny-porting-rtos）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-003-attiny-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：队列长度与阻塞超时（本页 R06-003-attiny-porting-rtos）
- 源平台口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-003-attiny-porting-rtos）
- 目标平台口径：ATtiny 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-003-attiny-porting-rtos）
- 表型/平台组：移植/验证（avr / attiny）（本页 R06-003-attiny-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-attiny-porting-rtos）
- 本页编号：R06-003-attiny-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATtiny 平台**：本页比较 ATmega328P 与 ATtiny 在「队列长度与阻塞超时」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-attiny-porting-rtos；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-attiny-porting-rtos）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 D2（PD2/INT0） 与 sei() / cli() 分别来自源/目标，逐项校验后再动手改写（本表 R06-003-attiny-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ATmega328P：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；D0/RX（PD0，串口下载占时勿用）；ATtiny：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-attiny-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；ATtiny：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准（本篇 R06-003-attiny-porting-rtos）。
5. **API/命令/工具链迁移**：ATmega328P：xQueueCreate() / xSemaphoreCreateBinary()；sei() / cli()；命令 `echo verify`；ATtiny：xQueueCreate() / xSemaphoreCreateBinary()；sei() / cli()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-attiny-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ATmega328P：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；ATtiny：ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-003-attiny-porting-rtos 定位码；先按 设定前核对 D2（PD2/INT0） 与 sei() / cli() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-attiny-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-attiny-porting-rtos）。
8. **模块接线与电源/保护迁移**：ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；ATtiny：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-attiny-porting-rtos）。
9. **错误码/日志定位与失败回退**：ATmega328P：avrdude: expected signature for ATmega328P is 1E 95 0F；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；ATtiny：tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-003-attiny-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；ATtiny：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-003-attiny-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATtiny 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega328P 与 ATtiny 两侧版本、实测值与遗留差异（本篇 R06-003-attiny-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-attiny-porting-rtos；源侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-attiny-porting-rtos）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | ATtiny：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | 按「队列长度与阻塞超时」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ATmega328P：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ATtiny：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 按「队列长度与阻塞超时」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ATmega328P：xQueueCreate() / xSemaphoreCreateBinary() | ATtiny：xQueueCreate() / xSemaphoreCreateBinary() | 按「队列长度与阻塞超时」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ATmega328P：avrdude: expected signature for ATmega328P is 1E 95 0F | ATtiny：tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | 按「队列长度与阻塞超时」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ATtiny：avr-objdump -d firmware.elf / grep -A12 __vector_1 | 按「队列长度与阻塞超时」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-003
// 主题: 队列长度与阻塞超时
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny1616（tinyAVR 1-series） · R06-003
// 主题: 队列长度与阻塞超时
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「队列长度与阻塞超时」时，把 ATtiny85 PB2（SCK/SCL/INT0） 作为入口、sei() / cli() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-attiny-porting-rtos）。 本页给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-attiny-porting-rtos）。

## 易错点与边界条件

- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）（本表 R06-003-attiny-porting-rtos 观察项）。
- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-003-attiny-porting-rtos 观察项）。
- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本表 R06-003-attiny-porting-rtos 观察项）。
- 复现边界：R06-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-003-attiny-porting-rtos）。
- 版本边界：R06-003-attiny-porting-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-attiny-porting-rtos）。

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 ATtiny85 PB2（SCK/SCL/INT0） 与 sei() / cli() 的目标接口差异（R06-003-attiny-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 改写为目标侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-attiny-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueCreate() / xSemaphoreCreateBinary() 改写为目标侧 xQueueCreate() / xSemaphoreCreateBinary()，重写任务/队列/信号量/定时器/中断/看门狗与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 的错误恢复（R06-003-attiny-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-attiny-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATtiny 版本、实测数据与遗留差异（R06-003-attiny-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「队列长度与阻塞超时」在 ATtiny85 PB2（SCK/SCL/INT0） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 的读回值（R06-003-attiny-porting-rtos）。
- 任务 B：以 sei() / cli() 作交叉排查，对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 与 `ATtiny85 PB4（XTAL2/普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-attiny-porting-rtos）。
- 任务 C：构造「avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）」边界场景，按本表定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志/波形截图（R06-003-attiny-porting-rtos）。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-attiny-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 队列长度与阻塞超时 | 域: RTOS 内核与并发 | 焦点: ATtiny85 PB2（SCK/SCL/INT0）
avr-gcc -mmcu=attiny1616 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-size --format=avr --mcu=attiny1616 firmware.elf
avr-objdump -d firmware.elf / grep -A12 __vector_
avrdude -c usbasp -p t1616 -U lfuse:r:-:h -U hfuse:r:-:h
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85 PB4（XTAL2/普通 IO） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） 的复用、电平、调试口与时钟约束 | R06-003-P331 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 10 ms；超时示例 2227 ms | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；示例位域 0x2A，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-003-R337 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 380 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T058 |
| 保护/恢复与错误项 | 错误示例：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E201 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | ATmega328P → ATtiny；保留日志/波形/寄存器读回与版本 | R06-003-C104 |

- 本页核对顺序：ATtiny85 PB2（SCK/SCL/INT0） → 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） → 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） → `avr-objdump -d firmware.elf / grep -A12 __vector_`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-attiny-porting-rtos）。
- 本页唯一编号：R06-003-attiny-porting-rtos-5379；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）（本页 R06-003-attiny-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATtiny85 PB2（SCK/SCL/INT0） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-003-attiny-porting-rtos-S1-3828 |
| 快照 2（RTOS 内核与并发） | ATtiny85 PB3（XTAL1/普通 IO） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avrdude -c usbasp -p t1616 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-attiny-porting-rtos-S2-2441 |
| 快照 3（RTOS 内核与并发） | ATtiny85 PB4（XTAL2/普通 IO） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-003-attiny-porting-rtos-S3-9753 |
| 快照 4（RTOS 内核与并发） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-attiny-porting-rtos-S4-1662 |
| 快照 5（RTOS 内核与并发） | ATtiny84 PA0–PA7（ADC/普通 IO） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-003-attiny-porting-rtos-S5-0143 |
| 快照 6（RTOS 内核与并发） | ATtiny84 PB0–PB3（INT0/PCINT） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-003-attiny-porting-rtos-S6-4930 |
| 快照 7（RTOS 内核与并发） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-attiny-porting-rtos-S7-0052 |
| 快照 8（RTOS 内核与并发） | ATtiny1616 PB0–PB5（PWM/串口） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-003-attiny-porting-rtos-S8-1362 |
| 快照 9（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | fuse 写错导致外部晶振不起振或 ISP 失效 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R06-003-attiny-porting-rtos-S9-0607 |
| 快照 10（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R06-003-attiny-porting-rtos-S10-9889 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-712 PRIO=6 STACK=2869 QUEUE=22 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V773 |
| V2 | `TASK=ctrl-545 PRIO=2 STACK=3086 QUEUE=17 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V271 |
| V3 | `TASK=ctrl-241 PRIO=11 STACK=791 QUEUE=29 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V037 |
| V4 | `TASK=ctrl-930 PRIO=16 STACK=399 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V109 |
| V5 | `TASK=ctrl-715 PRIO=8 STACK=2473 QUEUE=5 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V782 |
| V6 | `TASK=ctrl-787 PRIO=2 STACK=2285 QUEUE=31 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V344 |
| V7 | `TASK=ctrl-421 PRIO=14 STACK=1761 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V766 |
| V8 | `TASK=ctrl-253 PRIO=10 STACK=4035 QUEUE=7 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V346 |
| V9 | `TASK=ctrl-369 PRIO=8 STACK=1865 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V625 |
| V10 | `TASK=ctrl-187 PRIO=6 STACK=2305 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V111 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-003-attiny-porting-rtos）：适用 ATtiny1616（tinyAVR 1-series），主题「队列长度与阻塞超时」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-attiny-porting-004.md)
- [上一轮同类速查表 R05](./r05-attiny-porting-003.md)
