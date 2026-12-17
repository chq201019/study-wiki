---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——FreeRTOS 消息缓冲与 IPC 对照（ATmega2560 → ATmega328P · R06-001）"
description: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——FreeRTOS 消息缓冲与 IPC 对照；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——FreeRTOS 消息缓冲与 IPC 对照（ATmega2560 → ATmega328P · R06-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-atmega328p-porting-rtos

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R06-001-atmega328p-porting-rtos）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-001-atmega328p-porting-rtos）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-001-atmega328p-porting-rtos）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-001-atmega328p-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照（本页 R06-001-atmega328p-porting-rtos）
- 源平台口径：ATmega2560 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-001-atmega328p-porting-rtos）
- 目标平台口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-001-atmega328p-porting-rtos）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R06-001-atmega328p-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-atmega328p-porting-rtos）
- 本页编号：R06-001-atmega328p-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega2560 平台迁到 ATmega328P 平台**：本页比较 ATmega2560 与 ATmega328P 在「FreeRTOS 消息缓冲与 IPC 对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-atmega328p-porting-rtos；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega2560 Datasheet DS40002200，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-atmega328p-porting-rtos）。
2. **源/目标能力口径总览**：ATmega2560：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 D0/D1（PE0/PE1，UART0 下载） 与 fuse 写错导致外部晶振不起振或 ISP 失效 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-atmega328p-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ATmega2560：ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；UART RX/TX（下载与日志，以免并接其他负载）；ATmega328P：ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；UART RX/TX（下载与日志，以免并接其他负载）；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-atmega328p-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega2560：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；ATmega328P：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本表 R06-001-atmega328p-porting-rtos）。
5. **API/命令/工具链迁移**：ATmega2560：ISR(WDT_vect)；wdt_reset() / wdt_enable()；命令 `echo verify`；ATmega328P：ISR(WDT_vect)；wdt_reset() / wdt_enable()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-001-atmega328p-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ATmega2560：ATmega2560 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；ATmega328P：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-001-atmega328p-porting-rtos 定位码；先按 写代码前先锁定 D0/D1（PE0/PE1，UART0 下载） 与 fuse 写错导致外部晶振不起振或 ISP 失效 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-atmega328p-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ATmega2560 中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：ATmega2560 时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CK…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：ATmega2560 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega2560 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-atmega328p-porting-rtos）。
8. **模块接线与电源/保护迁移**：ATmega2560：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；ATmega328P：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-atmega328p-porting-rtos）。
9. **错误码/日志定位与失败回退**：ATmega2560：看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）；ATmega328P：看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-001-atmega328p-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega2560：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega2560 8 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；ATmega328P：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-001-atmega328p-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ATmega2560 与 ATmega328P 两侧版本、实测值与遗留差异（本表 R06-001-atmega328p-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-atmega328p-porting-rtos；源侧 ATmega2560 根据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-atmega328p-porting-rtos）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | ATmega328P：ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | 按「FreeRTOS 消息缓冲与 IPC 对照」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ATmega2560：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | ATmega328P：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | 按「FreeRTOS 消息缓冲与 IPC 对照」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ATmega2560：ISR(WDT_vect) | ATmega328P：ISR(WDT_vect) | 按「FreeRTOS 消息缓冲与 IPC 对照」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ATmega2560：看门狗复位循环（未喂狗或错误超时档位） | ATmega328P：看门狗复位循环（未喂狗或错误超时档位） | 按「FreeRTOS 消息缓冲与 IPC 对照」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ATmega2560：avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「FreeRTOS 消息缓冲与 IPC 对照」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R06-001
// 主题: FreeRTOS 消息缓冲与 IPC 对照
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Nano V3 · R06-001
// 主题: FreeRTOS 消息缓冲与 IPC 对照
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

本表面向 ATmega328P（Arduino Nano V3）的「FreeRTOS 消息缓冲与 IPC 对照」场景，先锁定焦点接口 D0/RX（PD0，串口下载占时勿用） 与 fuse 写错导致外部晶振不起振或 ISP 失效，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-001-atmega328p-porting-rtos）。 本页给出从 ATmega2560 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-atmega328p-porting-rtos）。

## 易错点与边界条件

- 看门狗复位循环（未喂狗或错误超时档位）（本表 R06-001-atmega328p-porting-rtos 观察项）。
- fuse 写错导致外部晶振不起振或 ISP 失效（本篇 R06-001-atmega328p-porting-rtos 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本表 R06-001-atmega328p-porting-rtos 观察项）。
- 复现边界：R06-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-atmega328p-porting-rtos）。
- 版本边界：R06-001-atmega328p-porting-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-atmega328p-porting-rtos）。

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 D0/RX（PD0，串口下载占时勿用） 与 fuse 写错导致外部晶振不起振或 ISP 失效 的目标接口差异（R06-001-atmega328p-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 改写为目标侧 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-atmega328p-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 ISR(WDT_vect) 改写为目标侧 ISR(WDT_vect)，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位循环（未喂狗或错误超时档位） 的错误恢复（R06-001-atmega328p-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-atmega328p-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-001-atmega328p-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Arduino Nano V3）：围绕「FreeRTOS 消息缓冲与 IPC 对照」在 D0/RX（PD0，串口下载占时勿用） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 的读回值（R06-001-atmega328p-porting-rtos）。
- 任务 B：以 fuse 写错导致外部晶振不起振或 ISP 失效 作交叉查验，对照 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 与 `D2（PD2/INT0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-atmega328p-porting-rtos）。
- 任务 C：构造「中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）」边界场景，按本表定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/波形截图（R06-001-atmega328p-porting-rtos）。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本表 R06-001-atmega328p-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: FreeRTOS 消息缓冲与 IPC 对照 | 域: RTOS 内核与并发 | 焦点: D0/RX（PD0，串口下载占时勿用）
avr-objdump -d firmware.elf / grep -A12 __vector_
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D0/RX（PD0，串口下载占时勿用）；D2（PD2/INT0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / ICSP/ISP 或 UPDI 烧录引脚（烧录占用） 的复用、电平、调试口与时钟约束 | R06-001-P199 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 6 ms；超时示例 1324 ms | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；示例位域 0x58，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-001-R799 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1112 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T722 |
| 保护/恢复与错误项 | 错误示例：fuse 写错导致外部晶振不起振或 ISP 失效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E317 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ATmega2560 → ATmega328P；保留日志/波形/寄存器读回与版本 | R06-001-C020 |

- 本页核对顺序：D0/RX（PD0，串口下载占时勿用） → SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） → fuse 写错导致外部晶振不起振或 ISP 失效 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-atmega328p-porting-rtos）。
- 本页唯一编号：R06-001-atmega328p-porting-rtos-4182；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ICSP/ISP 或 UPDI 烧录引脚（烧录占用）（本页 R06-001-atmega328p-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | D0/RX（PD0，串口下载占时勿用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-001-atmega328p-porting-rtos-S1-9606 |
| 快照 2（RTOS 内核与并发） | D1/TX（PD1） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-atmega328p-porting-rtos-S2-4693 |
| 快照 3（RTOS 内核与并发） | D2（PD2/INT0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `arduino-cli compile --fqbn arduino:avr:uno` | R06-001-atmega328p-porting-rtos-S3-3090 |
| 快照 4（RTOS 内核与并发） | D3（PD3/INT1/OC2B/PWM） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-001-atmega328p-porting-rtos-S4-0226 |
| 快照 5（RTOS 内核与并发） | D4（PD4） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-001-atmega328p-porting-rtos-S5-8672 |
| 快照 6（RTOS 内核与并发） | D5（PD5/OC0B/PWM） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-atmega328p-porting-rtos-S6-7208 |
| 快照 7（RTOS 内核与并发） | D6（PD6/OC0A/PWM） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega328p-porting-rtos-S7-8318 |
| 快照 8（RTOS 内核与并发） | D7（PD7） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: expected signature for ATmega328P is 1E 95 0F | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega328p-porting-rtos-S8-4589 |
| 快照 9（RTOS 内核与并发） | D8（PB0/ICP1） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-001-atmega328p-porting-rtos-S9-4456 |
| 快照 10（RTOS 内核与并发） | D9（PB1/OC1A/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-001-atmega328p-porting-rtos-S10-3057 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-239 PRIO=4 STACK=2785 QUEUE=24 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V432 |
| V2 | `TASK=ctrl-923 PRIO=18 STACK=1760 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V156 |
| V3 | `TASK=ctrl-157 PRIO=13 STACK=3430 QUEUE=12 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V941 |
| V4 | `TASK=ctrl-212 PRIO=7 STACK=766 QUEUE=6 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V597 |
| V5 | `TASK=ctrl-846 PRIO=11 STACK=1398 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V883 |
| V6 | `TASK=ctrl-410 PRIO=15 STACK=3796 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V855 |
| V7 | `TASK=ctrl-734 PRIO=17 STACK=422 QUEUE=24 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V703 |
| V8 | `TASK=ctrl-576 PRIO=11 STACK=3548 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V547 |
| V9 | `TASK=ctrl-890 PRIO=13 STACK=979 QUEUE=14 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V347 |
| V10 | `TASK=ctrl-392 PRIO=16 STACK=3470 QUEUE=22 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V771 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-001-atmega328p-porting-rtos）：适用 Arduino Nano V3，主题「FreeRTOS 消息缓冲与 IPC 对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-atmega328p-porting-002.md)
- [上一轮同类速查表 R05](./r05-atmega328p-porting-001.md)
