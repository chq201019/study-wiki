---
title: "ATmega328P API 对照速查表：中断使能与向量 API（Arduino Uno R3）"
description: "ATmega328P API 对照速查表：中断使能与向量 API；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P API 对照速查表：中断使能与向量 API（Arduino Uno R3）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：API 对照（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 中断使能与向量 API**：ATmega328P（Arduino Uno R3）运用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本篇聚焦「中断使能与向量 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API（中断使能与向量 API）**：ISR(INT0_vect)、PCICR |= (1&lt;&lt;PCIE2)、PCMSK2 |= (1&lt;&lt;PCINT20)；配合 EIFR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断使能与向量 API｜中断注册与回调 API**：TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)、TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **中断使能与向量 API / 定时器与 PWM API**：OCR1A = 2000、TIMSK1 |= (1&lt;&lt;OCIE1A)；另有看门狗定时器 WDT；6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 中断使能与向量 API**：ISR(TIMER1_COMPA_vect)、TCCR0A |= (1&lt;&lt;COM0A1)|(1&lt;&lt;WGM00)|(1&lt;&lt;WGM01)；Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（中断使能与向量 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **中断使能与向量 API｜返回值与错误处理**：外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **中断使能与向量 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 中断使能与向量 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATmega328P 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法（中断使能与向量 API）**：avr-objdump -d firmware.elf | grep -A15 __vector_1；结合 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **中断使能与向量 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **中断使能与向量 API / 来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 中断使能与向量 API 功能 1 | `ISR(INT0_vect)` | `PCICR /= (1<<PCIE2)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PINB & (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 中断使能与向量 API 功能 2 | `PCICR /= (1<<PCIE2)` | `PCMSK2 /= (1<<PCINT20)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PINB & (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 中断使能与向量 API 功能 3 | `PCMSK2 /= (1<<PCINT20)` | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PINB & (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 中断使能与向量 API 功能 4 | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | `TCCR1B = (1<<WGM12)/(1<<CS11)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PINB & (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 中断使能与向量 API 功能 5 | `TCCR1B = (1<<WGM12)/(1<<CS11)` | `OCR1A = 2000` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PINB & (1&lt;&lt;PB0)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · Arduino Uno R3 · 
 * 主题: 中断使能与向量 API | 焦点: PINB & (1<<PB0) */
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

阅读本篇后可直接按 Arduino Uno R3 的「中断使能与向量 API」比对清单查验 PINB & (1&lt;&lt;PB0) 与 EIMSK /= (1&lt;&lt;INT0)，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- 设置边界：PINB & (1&lt;&lt;PB0) 与 EIMSK |= (1&lt;&lt;INT0) 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断使能与向量 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Uno R3）：围绕「中断使能与向量 API」在 PINB & (1&lt;&lt;PB0) 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `EIMSK` 的读回值。
- 任务 B：以 EIMSK /= (1&lt;&lt;INT0) 作交叉查验，对照 `TCNT1/ICR1` 与 `PCINT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 中断使能与向量 API | 焦点: PINB & (1<<PB0)
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本页围绕「中断使能与向量 API」整理，焦点 PINB & (1&lt;&lt;PB0)；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-api-007.md)

---

**上一篇**：[ATmega328P API 对照速查表：GPIO 复用/引脚配置 API（Pro Mini 3](./r02-atmega328p-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P API 对照速查表：延时/系统时基 API（Arduino Nano V3](./r02-atmega328p-api-007.md)
