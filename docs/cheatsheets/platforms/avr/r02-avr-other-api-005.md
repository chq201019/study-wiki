---
title: "其他 AVR API 对照速查表：GPIO 复用/引脚配置 API（ATmega128A）"
description: "其他 AVR API 对照速查表：GPIO 复用/引脚配置 API；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：GPIO 复用/引脚配置 API（ATmega128A）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（GPIO 复用/引脚设定 API）**：其他 AVR（ATmega128A）运用 avr-gcc 14.2 + avr-libc 2.2.0；本页版本手册。本篇聚焦「GPIO 复用/引脚设定 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 复用/引脚设定 API｜GPIO 设定与读写 API**：wdt_enable(WDTO_2S)、DDRB |= (1&lt;&lt;PB5)、PORTB |= (1&lt;&lt;PB5)；配合 EICRA/EICRB/EIMSK（经典） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **GPIO 复用/引脚设置 API / 中断注册与回调 API**：PORTA_DIR |= PIN0_bm（ATmega4809）、PORTA_OUT |= PIN0_bm；ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · GPIO 复用/引脚设置 API**：PORTA_IN & PIN0_bm、EICRA = (1&lt;&lt;ISC01)；AT90USB1286：Timer0/1/3 + USB 时钟；ATtiny412：TCA0 3 路（按封装）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（GPIO 复用/引脚设置 API）**：EIMSK |= (1&lt;&lt;INT0)、ISR(INT0_vect)；WDT 可作唤醒源；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **GPIO 复用/引脚设定 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **GPIO 复用/引脚设定 API / 返回值与错误处理**：ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）；比对每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · GPIO 复用/引脚设定 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（GPIO 复用/引脚设置 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注其他 AVR 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **GPIO 复用/引脚设定 API｜调试与测试 API 用法**：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；结合 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **GPIO 复用/引脚设定 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · GPIO 复用/引脚设置 API**：核验日期 2026-12-16；基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| GPIO 复用/引脚设定 API 功能 1 | `wdt_enable(WDTO_2S)` | `DDRB /= (1<<PB5)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 2 | `DDRB /= (1<<PB5)` | `PORTB /= (1<<PB5)` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 3 | `PORTB /= (1<<PB5)` | `PORTA_DIR /= PIN0_bm（ATmega4809）` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 4 | `PORTA_DIR /= PIN0_bm（ATmega4809）` | `PORTA_OUT /= PIN0_bm` | 本表 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；注意初始化顺序与返回码 |
| GPIO 复用/引脚设定 API 功能 5 | `PORTA_OUT /= PIN0_bm` | `PORTA_IN & PIN0_bm` | 本篇 SDK：avr-gcc 14.2 + avr-libc 2.2.0；焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATmega128A · 
 * 主题: GPIO 复用/引脚配置 API | 焦点: TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc */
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

处理其他 AVR（ATmega128A）的「GPIO 复用/引脚设置 API」时，把 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc 作为入口、ISR(PORTA_PORT_vect) 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）。
- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 复用/引脚设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega128A）：围绕「GPIO 复用/引脚设置 API」在 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）` 的读回值。
- 任务 B：以 ISR(PORTA_PORT_vect) 作交叉查验，对照 `OCR2A/B` 与 `PCINT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega128A
# 主题: GPIO 复用/引脚配置 API | 焦点: TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：核验口径：其他 AVR 的 TCA0.SPLIT.CTRLA = TCA_SPLIT_CLKSEL_DIV64_gc 与 ISR(PORTA_PORT_vect) 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-api-006.md)

---

**上一篇**：[其他 AVR API 对照速查表：外设时钟配置 API（AT90USB1286](./r02-avr-other-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：中断使能与向量 API（ATtiny412](./r02-avr-other-api-006.md)
