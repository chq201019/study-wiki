---
title: "ATtiny API 对照速查表：低功耗进入与唤醒 API（ATtiny85-20PU）"
description: "ATtiny API 对照速查表：低功耗进入与唤醒 API；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny API 对照速查表：低功耗进入与唤醒 API（ATtiny85-20PU）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：API 对照（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：ATtiny（ATtiny85-20PU）使用 avr-gcc 14.2 + avr-libc 2.2.0；本页版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：ISR(INT0_vect)、PCMSK |= (1&lt;&lt;PCINT1)、PCMSK0 |= (1&lt;&lt;PCINT1)；配合 GPR/GPIOR 中断标志与控制（tinyAVR） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：GIFR |= (1&lt;&lt;PCIF)、ISR(PCINT0_vect)；ATtiny84：INT0（PB2）/PCINT；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：TCCR0A |= (1&lt;&lt;COM0A1)|(1&lt;&lt;WGM00)|(1&lt;&lt;WGM01)、TCCR0B |= (1&lt;&lt;CS01)；ATtiny84：Timer0/Timer1；ATtiny84：Timer0/1 PWM 通道；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：OCR0A = 128、TCCR1 |= (1&lt;&lt;PWM1A)|(1&lt;&lt;COM1A1)；SMCR 控制 sleep_cpu；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：fuse 写错导致外部晶振/内部时钟选择错误；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ATtiny 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与复验 API 用法**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；结合 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `ISR(INT0_vect)` | `PCMSK /= (1<<PCINT1)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTB /= (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `PCMSK /= (1<<PCINT1)` | `PCMSK0 /= (1<<PCINT1)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTB /= (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `PCMSK0 /= (1<<PCINT1)` | `GIFR /= (1<<PCIF)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTB /= (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `GIFR /= (1<<PCIF)` | `ISR(PCINT0_vect)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTB /= (1&lt;&lt;PB0)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `ISR(PCINT0_vect)` | `TCCR0A /= (1<<COM0A1)/(1<<WGM00)/(1<<WGM01)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTB /= (1&lt;&lt;PB0)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · 
 * 主题: 低功耗进入与唤醒 API | 焦点: PORTB /= (1<<PB0) */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATtiny（ATtiny85-20PU）的「低功耗进入与唤醒 API」时，把 PORTB /= (1&lt;&lt;PB0) 作为入口、GIMSK /= (1&lt;&lt;INT0) 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 PORTB |= (1&lt;&lt;PB0) 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny85-20PU）：围绕「低功耗进入与唤醒 API」在 PORTB /= (1&lt;&lt;PB0) 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以 GIMSK /= (1&lt;&lt;INT0) 作交叉排查，对照 `TIMSK1` 与 `TIMER0_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 低功耗进入与唤醒 API | 焦点: PORTB /= (1<<PB0)
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：口径：适用 ATtiny85-20PU，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-api-002.md)

---

**上一篇**：[ATmega2560 模块接线速查表：中断按键与低功耗唤醒（RAMPS 1.4 控制板 · R0](./r02-atmega2560-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny API 对照速查表：看门狗 API（ATtiny84A）](./r02-attiny-api-002.md)
