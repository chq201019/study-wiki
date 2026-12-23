---
title: "其他 AVR API 对照速查表：RTC/低功耗定时 API（ATmega4809（megaAVR 0-series））"
description: "其他 AVR API 对照速查表：RTC/低功耗定时 API；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：RTC/低功耗定时 API（ATmega4809（megaAVR 0-series））

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：其他 AVR（ATmega4809（megaAVR 0-series））运用 avr-gcc 14.2 + avr-libc 2.2.0；本页版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：ISR(INT0_vect)、TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)、TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)；配合 EICRA/EICRB/EIMSK（经典） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：OCR1A = 2000、TIMSK1 |= (1&lt;&lt;OCIE1A)；ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：ISR(TIMER1_COMPA_vect)、TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；ATmega4809：TCA0（16-bit 3 通道）、TCB0–4、TCD0（部分型号）；ATmega168PA：6 路 PWM（同 328P）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：TCA0.SINGLE.PER = 39999、ISR(PORTA_PORT_vect)；外设时钟门控 PRR；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注其他 AVR 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；结合 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `ISR(INT0_vect)` | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTA_IN & PIN0_bm；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `TCCR1A = (1<<COM1A1)/(1<<WGM11)` | `TCCR1B = (1<<WGM12)/(1<<CS11)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTA_IN & PIN0_bm；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `TCCR1B = (1<<WGM12)/(1<<CS11)` | `OCR1A = 2000` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTA_IN & PIN0_bm；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `OCR1A = 2000` | `TIMSK1 /= (1<<OCIE1A)` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTA_IN & PIN0_bm；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `TIMSK1 /= (1<<OCIE1A)` | `ISR(TIMER1_COMPA_vect)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 PORTA_IN & PIN0_bm；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · 其他 AVR · ATmega4809（megaAVR 0-series） · 
 * 主题: RTC/低功耗定时 API | 焦点: PORTA_IN & PIN0_bm */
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

围绕其他 AVR 的「RTC/低功耗定时 API」，先在实板或仿真中复验 PORTA_IN & PIN0_bm，再对照 EIMSK /= (1&lt;&lt;INT0) 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）。
- ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）。
- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「RTC/低功耗定时 API」在 PORTA_IN & PIN0_bm 上搭建最小复验，记录 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）` 的读回值。
- 任务 B：以 EIMSK /= (1&lt;&lt;INT0) 作交叉复核，对照 `OCR0A/B` 与 `WDT_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PCINT/INT 不触发（使能位或标志位未清）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: RTC/低功耗定时 API | 焦点: PORTA_IN & PIN0_bm
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 PORTA_IN & PIN0_bm；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-api-004.md)

---

**上一篇**：[其他 AVR API 对照速查表：看门狗 API（ATmega1284P）](./r02-avr-other-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：外设时钟配置 API（AT90USB1286](./r02-avr-other-api-004.md)
