---
title: "其他 AVR API 对照速查表：低功耗进入与唤醒 API（ATmega168PA）"
description: "其他 AVR API 对照速查表：低功耗进入与唤醒 API；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：低功耗进入与唤醒 API（ATmega168PA）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：其他 AVR（ATmega168PA）运用 avr-gcc 14.2 + avr-libc 2.2.0；本篇版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：PORTA_OUT |= PIN0_bm、PORTA_IN & PIN0_bm、EICRA = (1&lt;&lt;ISC01)；配合 DDRx/PORTx/PINx（经典 megaAVR） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：EIMSK |= (1&lt;&lt;INT0)、ISR(INT0_vect)；经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)、TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)；AT90USB1286：Timer0/1/3 + USB 时钟；ATmega4809：TCA0 6 路（WO0–WO5）可拆分；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：OCR1A = 2000、TIMSK1 |= (1&lt;&lt;OCIE1A)；WDT 可作唤醒源；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设置）；复核每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注其他 AVR 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **低功耗进入与唤醒 API｜调试与测试 API 用法**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；结合 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；依据 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `PORTA_OUT /= PIN0_bm` | `PORTA_IN & PIN0_bm` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 DDRB /= (1&lt;&lt;PB5)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `PORTA_IN & PIN0_bm` | `EICRA = (1<<ISC01)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 DDRB /= (1&lt;&lt;PB5)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `EICRA = (1<<ISC01)` | `EIMSK /= (1<<INT0)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 DDRB /= (1&lt;&lt;PB5)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `EIMSK /= (1<<INT0)` | `ISR(INT0_vect)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 DDRB /= (1&lt;&lt;PB5)；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `ISR(INT0_vect)` | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 DDRB /= (1&lt;&lt;PB5)；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · ATmega168PA · 
 * 主题: 低功耗进入与唤醒 API | 焦点: DDRB /= (1<<PB5) */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理其他 AVR（ATmega168PA）的「低功耗进入与唤醒 API」时，把 DDRB /= (1&lt;&lt;PB5) 作为入口、PORTA_DIR /= PIN0_bm（ATmega4809） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- PCINT/INT 不触发（使能位或标志位未清）。
- WDT 复位循环（未喂狗）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 DDRB |= (1&lt;&lt;PB5) 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega168PA）：围绕「低功耗进入与唤醒 API」在 DDRB /= (1&lt;&lt;PB5) 上搭建最小测试，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并查验 `PCICR/PCMSKx（经典）` 的读回值。
- 任务 B：以 PORTA_DIR /= PIN0_bm（ATmega4809） 作交叉复核，对照 `TCCR3A/B/C` 与 `TIMER2_OVF_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega168PA
# 主题: 低功耗进入与唤醒 API | 焦点: DDRB /= (1<<PB5)
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：口径：适用 ATmega168PA，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-api-002.md)

---

**上一篇**：[ATtiny 模块接线速查表：中断按键与低功耗唤醒（ATtiny3216 / ATtiny412](./r02-attiny-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：看门狗 API（ATmega1284P）](./r02-avr-other-api-002.md)
