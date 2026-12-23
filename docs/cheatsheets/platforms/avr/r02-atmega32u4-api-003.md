---
title: "ATmega32U4 API 对照速查表：RTC/低功耗定时 API（Pro Micro 5V/16MHz）"
description: "ATmega32U4 API 对照速查表：RTC/低功耗定时 API；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega32u4"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 API 对照速查表：RTC/低功耗定时 API（Pro Micro 5V/16MHz）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：API 对照（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：ATmega32U4（Pro Micro 5V/16MHz）使用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：PCICR |= (1&lt;&lt;PCIE0)、PCMSK0 |= (1&lt;&lt;PCINT4)、TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)；配合 PCMSK0/PCMSK1 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)、OCR1A = 2000；向量名 INT0_vect、INT6_vect、PCINT0_vect 等；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：TIMSK1 |= (1&lt;&lt;OCIE1A)、ISR(TIMER1_COMPA_vect)；Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；具体通道映射按 ATmega32U4 DS 的 Alternate Functions 表；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：TCCR4A = (1&lt;&lt;COM4A1)、TCCR4B = (1&lt;&lt;CS43)；USB 唤醒需设置 USB 中断/唤醒源；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：INT0–INT3 不触发（EICRA/EIMSK 设置错）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATmega32U4 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法 · RTC/低功耗定时 API**：avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i；结合 avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；参照 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `PCICR /= (1<<PCIE0)` | `PCMSK0 /= (1<<PCINT4)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRA = (1&lt;&lt;ISC01)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `PCMSK0 /= (1<<PCINT4)` | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRA = (1&lt;&lt;ISC01)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | `TCCR1B = (1<<WGM12)/(1<<CS11)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRA = (1&lt;&lt;ISC01)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `TCCR1B = (1<<WGM12)/(1<<CS11)` | `OCR1A = 2000` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRA = (1&lt;&lt;ISC01)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `OCR1A = 2000` | `TIMSK1 /= (1<<OCIE1A)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRA = (1&lt;&lt;ISC01)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega32U4 · Pro Micro 5V/16MHz · 
 * 主题: RTC/低功耗定时 API | 焦点: EICRA = (1<<ISC01) */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}
```

## 使用与核验建议

围绕 ATmega32U4 的「RTC/低功耗定时 API」，先在实板或仿真中复验 EICRA = (1&lt;&lt;ISC01)，再对照 ISR(INT0_vect) 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0–INT3 不触发（EICRA/EIMSK 设置错）。
- Timer4 PWM 与 USB 冲突导致断连。
- WDT 复位循环（未喂狗）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Micro 5V/16MHz）：围绕「RTC/低功耗定时 API」在 EICRA = (1&lt;&lt;ISC01) 上搭建最小测试，记录 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `PCICR` 的读回值。
- 任务 B：以 ISR(INT0_vect) 作交叉排查，对照 `OCR4A/OCR4B/OCR4C/OCR4D` 与 `TIMER3_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: RTC/低功耗定时 API | 焦点: EICRA = (1<<ISC01)
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 EICRA = (1&lt;&lt;ISC01)；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-api-004.md)

---

**上一篇**：[ATmega32U4 API 对照速查表：看门狗 API（Arduino Micro](./r02-atmega32u4-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 API 对照速查表：外设时钟配置 API（ATmega32U4-AU（TQ](./r02-atmega32u4-api-004.md)
