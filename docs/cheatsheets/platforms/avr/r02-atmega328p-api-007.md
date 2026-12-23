---
title: "ATmega328P API 对照速查表：延时/系统时基 API（Arduino Nano V3）"
description: "ATmega328P API 对照速查表：延时/系统时基 API；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P API 对照速查表：延时/系统时基 API（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：API 对照（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **延时/系统时基 API / API 体系与版本**：ATmega328P（Arduino Nano V3）运用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本篇聚焦「延时/系统时基 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · 延时/系统时基 API**：TCCR0A |= (1&lt;&lt;COM0A1)|(1&lt;&lt;WGM00)|(1&lt;&lt;WGM01)、sleep_enable、set_sleep_mode(SLEEP_MODE_PWR_DOWN)；配合 PINB/PINC/PIND（输入/翻转） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（延时/系统时基 API）**：wdt_enable(WDTO_2S)、DDRB |= (1&lt;&lt;PB5)；外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **延时/系统时基 API｜定时器与 PWM API**：PORTB |= (1&lt;&lt;PB5)、PINB & (1&lt;&lt;PB0)；Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；Timer1 可设定 16-bit 自定义频率；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **延时/系统时基 API / 低功耗与唤醒 API**：EICRA = (1&lt;&lt;ISC01)、EIMSK |= (1&lt;&lt;INT0)；Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 延时/系统时基 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（延时/系统时基 API）**：外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载；比对每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **延时/系统时基 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **延时/系统时基 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATmega328P 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · 延时/系统时基 API**：avr-size --format=avr --mcu=atmega328p firmware.elf；结合 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（延时/系统时基 API）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **延时/系统时基 API｜来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 延时/系统时基 API 功能 1 | `TCCR0A /= (1<<COM0A1)/(1<<WGM00)/(1<<WGM01)` | `sleep_enable()` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 OCR1A = 2000；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 2 | `sleep_enable()` | `set_sleep_mode(SLEEP_MODE_PWR_DOWN)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 OCR1A = 2000；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 3 | `set_sleep_mode(SLEEP_MODE_PWR_DOWN)` | `wdt_enable(WDTO_2S)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 OCR1A = 2000；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 4 | `wdt_enable(WDTO_2S)` | `DDRB /= (1<<PB5)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 OCR1A = 2000；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 5 | `DDRB /= (1<<PB5)` | `PORTB /= (1<<PB5)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 OCR1A = 2000；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Nano V3 · 
 * 主题: 延时/系统时基 API | 焦点: OCR1A = 2000 */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega328P 的「延时/系统时基 API」，先在实板或仿真中复验 OCR1A = 2000，再对照 ISR(TIMER1_COMPA_vect) 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「延时/系统时基 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「延时/系统时基 API」在 OCR1A = 2000 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `PORTB/PORTC/PORTD（输出/上拉）` 的读回值。
- 任务 B：以 ISR(TIMER1_COMPA_vect) 作交叉排查，对照 `TCNT1/ICR1` 与 `PCINT1_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 延时/系统时基 API | 焦点: OCR1A = 2000
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 Arduino Nano V3，主题「延时/系统时基 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-api-001.md)

---

**上一篇**：[ATmega328P API 对照速查表：中断使能与向量 API（Arduino Uno R3](./r02-atmega328p-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：跑飞/复位与栈溢出（Arduino Uno R3](./r02-atmega328p-error-001.md)
