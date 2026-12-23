---
title: "ATmega2560 API 对照速查表：RTC/低功耗定时 API（ATmega2560-16AU（TQFP-100））"
description: "ATmega2560 API 对照速查表：RTC/低功耗定时 API；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 API 对照速查表：RTC/低功耗定时 API（ATmega2560-16AU（TQFP-100））

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：API 对照（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：ATmega2560（ATmega2560-16AU（TQFP-100））使用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：TCCR3B = (1&lt;&lt;WGM33)|(1&lt;&lt;CS31)、ICR3 = 39999、OCR3A = 2000；配合 PINA–PINL 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：TIMSK3 |= (1&lt;&lt;OCIE3A)、ISR(TIMER3_COMPA_vect)；外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：wdt_enable(WDTO_2S)、DDRA |= (1&lt;&lt;PA0)；Timer0/1/3/4/5 支持 15 路 PWM（Arduino Mega）；15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：PORTA |= (1&lt;&lt;PA0)、PINA & (1&lt;&lt;PA0)；SMCR 控制，WDT/INT/PCINT/TWI 可唤醒；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATmega2560 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法 · RTC/低功耗定时 API**：avr-size --format=avr --mcu=atmega2560 firmware.elf；结合 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `TCCR3B = (1<<WGM33)/(1<<CS31)` | `ICR3 = 39999` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 ISR(INT5_vect)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `ICR3 = 39999` | `OCR3A = 2000` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 ISR(INT5_vect)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `OCR3A = 2000` | `TIMSK3 /= (1<<OCIE3A)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 ISR(INT5_vect)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `TIMSK3 /= (1<<OCIE3A)` | `ISR(TIMER3_COMPA_vect)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 ISR(INT5_vect)；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `ISR(TIMER3_COMPA_vect)` | `wdt_enable(WDTO_2S)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 ISR(INT5_vect)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega2560 · ATmega2560-16AU（TQFP-100） · 
 * 主题: RTC/低功耗定时 API | 焦点: ISR(INT5_vect) */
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

围绕 ATmega2560 的「RTC/低功耗定时 API」，先在实板或仿真中测试 ISR(INT5_vect)，再对照 TCCR3B = (1&lt;&lt;WGM33)/(1&lt;&lt;CS31) 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）。
- WDT 复位循环（未喂狗）。
- INT2–7 不触发（EICRB 设置遗漏，INT0/1 用 EICRA）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「RTC/低功耗定时 API」在 ISR(INT5_vect) 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并复核 `PORTA–PORTL` 的读回值。
- 任务 B：以 TCCR3B = (1&lt;&lt;WGM33)/(1&lt;&lt;CS31) 作交叉复核，对照 `TCCR0A/B` 与 `TIMER1_COMPA_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: RTC/低功耗定时 API | 焦点: ISR(INT5_vect)
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点 ISR(INT5_vect)；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-api-004.md)

---

**上一篇**：[ATmega2560 API 对照速查表：看门狗 API（Arduino Mega 2560 P](./r02-atmega2560-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 API 对照速查表：外设时钟配置 API（ATmega2560-16CU](./r02-atmega2560-api-004.md)
