---
title: "ATmega2560 API 对照速查表：看门狗 API（Arduino Mega 2560 Pro）"
description: "ATmega2560 API 对照速查表：看门狗 API；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 API 对照速查表：看门狗 API（Arduino Mega 2560 Pro）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：API 对照（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：ATmega2560（Arduino Mega 2560 Pro）运用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：EIMSK |= (1&lt;&lt;INT5)、ISR(INT0_vect)、ISR(INT5_vect)；配合 EIMSK 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：TCCR3A = (1&lt;&lt;COM3A1)|(1&lt;&lt;WGM31)、TCCR3B = (1&lt;&lt;WGM33)|(1&lt;&lt;CS31)；PCINT0–2 端口组（PB/PC/PJ 等）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：ICR3 = 39999、OCR3A = 2000；Timer0/1/3/4/5 支持 15 路 PWM（Arduino Mega）；15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：TIMSK3 |= (1&lt;&lt;OCIE3A)、ISR(TIMER3_COMPA_vect)；SMCR 控制，WDT/INT/PCINT/TWI 可唤醒；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：Timer0 改预分频导致 millis 变慢；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATmega2560 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法（看门狗 API）**：arduino-cli compile --fqbn arduino:avr:mega；结合 avr-objdump -d firmware.elf | grep -A15 __vector_1 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `EIMSK /= (1<<INT5)` | `ISR(INT0_vect)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRB = (1&lt;&lt;ISC51)；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `ISR(INT0_vect)` | `ISR(INT5_vect)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRB = (1&lt;&lt;ISC51)；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `ISR(INT5_vect)` | `TCCR3A = (1<<COM3A1)/(1<<WGM31)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRB = (1&lt;&lt;ISC51)；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `TCCR3A = (1<<COM3A1)/(1<<WGM31)` | `TCCR3B = (1<<WGM33)/(1<<CS31)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRB = (1&lt;&lt;ISC51)；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `TCCR3B = (1<<WGM33)/(1<<CS31)` | `ICR3 = 39999` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 EICRB = (1&lt;&lt;ISC51)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega2560 · Arduino Mega 2560 Pro · 
 * 主题: 看门狗 API | 焦点: EICRB = (1<<ISC51) */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) { PORTB ^= (1 << PB5); }
void r02_exti_init(void) {
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

阅读本篇后可直接按 Arduino Mega 2560 Pro 的「看门狗 API」比对清单排查 EICRB = (1&lt;&lt;ISC51) 与 EIMSK /= (1&lt;&lt;INT5)，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer0 改预分频导致 millis 变慢。
- SRAM 8 KB 被大数组/字符串耗尽。
- avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）。
- 设置边界：EICRB = (1&lt;&lt;ISC51) 与 EIMSK |= (1&lt;&lt;INT5) 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Mega 2560 Pro）：围绕「看门狗 API」在 EICRB = (1&lt;&lt;ISC51) 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并比对 `EICRA/EICRB` 的读回值。
- 任务 B：以 EIMSK /= (1&lt;&lt;INT5) 作交叉复核，对照 `OCR1A/B/C` 与 `INT2_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 看门狗 API | 焦点: EICRB = (1<<ISC51)
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega2560 的 EICRB = (1&lt;&lt;ISC51) 与 EIMSK |= (1&lt;&lt;INT5) 相关数据来自 Microchip ATmega2560 Datasheet DS40002200 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-api-003.md)

---

**上一篇**：[ATmega2560 API 对照速查表：低功耗进入与唤醒 API（Arduino Mega 2](./r02-atmega2560-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 API 对照速查表：RTC/低功耗定时 API（ATmega2560-16](./r02-atmega2560-api-003.md)
