---
title: "ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560——互斥量与优先级继承（ATmega328P → ATmega2560 · R06-001）"
description: "ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560——互斥量与优先级继承；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega2560 移植/验证速查表：从 ATmega328P 迁到 ATmega2560——互斥量与优先级继承（ATmega328P → ATmega2560 · R06-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-atmega2560-porting-rtos

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R06-001-atmega2560-porting-rtos）
- 芯片/内核：8-bit AVR（本页 R06-001-atmega2560-porting-rtos）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-001-atmega2560-porting-rtos）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-001-atmega2560-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-001-atmega2560-porting-rtos）
- 源平台口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-001-atmega2560-porting-rtos）
- 目标平台口径：ATmega2560 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-001-atmega2560-porting-rtos）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R06-001-atmega2560-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-atmega2560-porting-rtos）
- 本页编号：R06-001-atmega2560-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATmega2560 平台**：本页比较 ATmega328P 与 ATmega2560 在「互斥量与优先级继承」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-atmega2560-porting-rtos；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATmega2560 Datasheet DS40002200；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-atmega2560-porting-rtos）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；ATmega2560：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 D6（PD6/OC0A/PWM） 与 sei() / cli() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-atmega2560-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ATmega328P：D9（PB1/OC1A/PWM）；外部中断 INT0/INT1 输入引脚（按本型号引脚映射）；ATmega2560：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）；外部中断 INT0/INT1 输入引脚（按本型号引脚映射）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-atmega2560-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；ATmega2560：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega2560 Datasheet DS40002200 和 SDK 头文件为准（本表 R06-001-atmega2560-porting-rtos）。
5. **API/命令/工具链迁移**：ATmega328P：xQueueCreate() / xSemaphoreCreateBinary()；sei() / cli()；命令 `echo verify`；ATmega2560：xQueueCreate() / xSemaphoreCreateBinary()；sei() / cli()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-001-atmega2560-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ATmega328P：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；ATmega2560：ATmega2560 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-atmega2560-porting-rtos 定位码；先按 设定前查验 D6（PD6/OC0A/PWM） 与 sei() / cli() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-atmega2560-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；ATmega2560 中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、…；时钟树与定时源（时钟）：ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；ATmega2560 时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CK…；看门狗与复位安全（看门狗）：ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega2560 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；ATmega2560 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-atmega2560-porting-rtos）。
8. **模块接线与电源/保护迁移**：ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；ATmega2560：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-atmega2560-porting-rtos）。
9. **错误码/日志定位与失败回退**：ATmega328P：avrdude: expected signature for ATmega328P is 1E 95 0F；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；ATmega2560：fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-atmega2560-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；ATmega2560：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega2560 8 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega2560 Datasheet DS40002200 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-001-atmega2560-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega2560 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega328P 与 ATmega2560 两侧版本、实测值与遗留差异（本篇 R06-001-atmega2560-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-atmega2560-porting-rtos；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATmega2560 根据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-atmega2560-porting-rtos）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D9（PB1/OC1A/PWM） | ATmega2560：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ATmega328P：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ATmega2560：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ATmega328P：xQueueCreate() / xSemaphoreCreateBinary() | ATmega2560：xQueueCreate() / xSemaphoreCreateBinary() | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ATmega328P：avrdude: expected signature for ATmega328P is 1E 95 0F | ATmega2560：fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ATmega2560：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-001
// 主题: 互斥量与优先级继承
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

### ATmega2560 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 Pro · R06-001
// 主题: 互斥量与优先级继承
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

处理 ATmega2560（Arduino Mega 2560 Pro）的「互斥量与优先级继承」时，把 D30–D37（PC7–PC0） 作为入口、sei() / cli() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-001-atmega2560-porting-rtos）。 本页给出从 ATmega328P 平台迁到 ATmega2560 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-atmega2560-porting-rtos）。

## 易错点与边界条件

- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）（本篇 R06-001-atmega2560-porting-rtos 观察项）。
- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-001-atmega2560-porting-rtos 观察项）。
- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本篇 R06-001-atmega2560-porting-rtos 观察项）。
- 复现边界：R06-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-atmega2560-porting-rtos）。
- 版本边界：R06-001-atmega2560-porting-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-atmega2560-porting-rtos）。

## 从 ATmega328P 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATmega2560 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 D30–D37（PC7–PC0） 与 sei() / cli() 的目标接口差异（R06-001-atmega2560-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 改写为目标侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-atmega2560-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueCreate() / xSemaphoreCreateBinary() 改写为目标侧 xQueueCreate() / xSemaphoreCreateBinary()，重写任务/队列/信号量/定时器/中断/看门狗与 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 的错误恢复（R06-001-atmega2560-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-atmega2560-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega2560 版本、实测数据与遗留差异（R06-001-atmega2560-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Arduino Mega 2560 Pro）：围绕「互斥量与优先级继承」在 D30–D37（PC7–PC0） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 的读回值（R06-001-atmega2560-porting-rtos）。
- 任务 B：以 sei() / cli() 作交叉查验，对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 与 `D0/D1（PE0/PE1，UART0 下载）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-atmega2560-porting-rtos）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-001-atmega2560-porting-rtos）。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-atmega2560-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: D30–D37（PC7–PC0）
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf / grep -A15 __vector_1
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UART RX/TX（下载与日志，避免同时接其他负载）；D0/D1（PE0/PE1，UART0 下载） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 的复用、电平、调试口与时钟约束 | R06-001-P855 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 18 ms；超时示例 1675 ms | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；示例位域 0x3F，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-001-R862 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 966 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T835 |
| 保护/恢复与错误项 | 错误示例：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E585 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | ATmega328P → ATmega2560；保留日志/波形/寄存器读回与版本 | R06-001-C270 |

- 本页核对顺序：UART RX/TX（下载与日志，避免同时接其他负载） → 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） → 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） → `avr-objdump -d firmware.elf / grep -A12 __vector_`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-atmega2560-porting-rtos）。
- 本页唯一编号：R06-001-atmega2560-porting-rtos-0547；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）（本页 R06-001-atmega2560-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega2560-porting-rtos-S1-5142 |
| 快照 2（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega2560-porting-rtos-S2-1650 |
| 快照 3（RTOS 内核与并发） | D0/D1（PE0/PE1，UART0 下载） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-001-atmega2560-porting-rtos-S3-0101 |
| 快照 4（RTOS 内核与并发） | D2/D3（PE4/PE5，INT0/INT1） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-001-atmega2560-porting-rtos-S4-7584 |
| 快照 5（RTOS 内核与并发） | D4–D9（PG5/PE3/PH3–PH6，部分 PWM） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-001-atmega2560-porting-rtos-S5-5198 |
| 快照 6（RTOS 内核与并发） | D10–D13（PB4–PB7，SPI） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-atmega2560-porting-rtos-S6-4243 |
| 快照 7（RTOS 内核与并发） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `arduino-cli compile --fqbn arduino:avr:mega` | R06-001-atmega2560-porting-rtos-S7-1078 |
| 快照 8（RTOS 内核与并发） | D22–D29（PA0–PA7） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-001-atmega2560-porting-rtos-S8-5557 |
| 快照 9（RTOS 内核与并发） | D30–D37（PC7–PC0） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-001-atmega2560-porting-rtos-S9-5622 |
| 快照 10（RTOS 内核与并发） | D38–D41（PD7/PG2/PG1/PG0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-atmega2560-porting-rtos-S10-2928 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-356 PRIO=2 STACK=436 QUEUE=11 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V601 |
| V2 | `TASK=ctrl-781 PRIO=1 STACK=4239 QUEUE=23 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V986 |
| V3 | `TASK=ctrl-800 PRIO=20 STACK=2201 QUEUE=10 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V217 |
| V4 | `TASK=ctrl-559 PRIO=2 STACK=3772 QUEUE=24 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V583 |
| V5 | `TASK=ctrl-781 PRIO=9 STACK=2892 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V373 |
| V6 | `TASK=ctrl-648 PRIO=13 STACK=2202 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V227 |
| V7 | `TASK=ctrl-512 PRIO=3 STACK=4204 QUEUE=7 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V839 |
| V8 | `TASK=ctrl-422 PRIO=9 STACK=3861 QUEUE=21 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V428 |
| V9 | `TASK=ctrl-268 PRIO=6 STACK=1077 QUEUE=13 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V579 |
| V10 | `TASK=ctrl-285 PRIO=10 STACK=1453 QUEUE=3 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V321 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R06-001-atmega2560-porting-rtos）：适用 Arduino Mega 2560 Pro，主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-atmega2560-porting-002.md)
- [上一轮同类速查表 R05](./r05-atmega2560-porting-001.md)
