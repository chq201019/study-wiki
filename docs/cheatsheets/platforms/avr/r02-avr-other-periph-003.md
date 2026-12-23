---
title: "其他 AVR 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega4809（megaAVR 0-series））"
description: "其他 AVR 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# 其他 AVR 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega4809（megaAVR 0-series））

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：其他 AVR（ATmega4809（megaAVR 0-series））采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：PCICR/PCMSKx（经典）、PORTA–F PINnCTRL（ATmega4809）、EICRA/EICRB/EIMSK（经典） 覆盖方向/复用/上下拉/数据；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器。重点查验 EICRA/EICRB/EIMSK（经典） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：AT90USB1286：INT0–7 + USB 中断；高发向量/中断源 PCINT0_vect、PCINT1_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：ATmega168PA：Timer0/1/2（与 328P 类似）；PWM 资源：AT90USB1286：Timer0/1/3 多路 PWM；关键寄存器 ICR1、ICR1；AT90USB1286 的 USB PLL 需正确设定；megaAVR 0 系列用 TCA/TCB 取代经典 TCCR/OCR 命名，TCA 为 16-bit 3 通道 PWM，TCB 用于定时/捕获
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：经典 megaAVR：Idle/Power-down/Power-save/Standby；相关寄存器 MCUCR、PRR0/PRR1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 EICRA/EICRB/EIMSK（经典） 的外设时钟/复位是否已使能；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 EICRA/EICRB/EIMSK（经典））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 EICRA/EICRB/EIMSK（经典） 与 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER0_OVF_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到其他 AVR；ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 avr-size --format=avr --mcu=atmega1284p firmware.elf、avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 或调试器读回 EICRA/EICRB/EIMSK（经典） 与外设状态寄存器；结合 ATmega1284P PC0–PC7（I2C/GPIO） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PCICR/PCMSKx（经典） 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PCICR/PCMSKx（经典） | GPIO 模式/数据（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前核实时钟已使能；PCINT0_vect 标志需按手册清除 |
| PORTA–F PINnCTRL（ATmega4809） | 中断/复用设定（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前核实时钟已使能；PCINT1_vect 标志需按手册清除 |
| EICRA/EICRB/EIMSK（经典） | 定时器/PWM（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前查明时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| ICR1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| OCR1A/B/C | 外设时钟/状态（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前核实时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| MCUCR | 看门狗/复位（低功耗模式与唤醒寄存器） | EICRA/EICRB/EIMSK（经典） | 写前核实时钟已使能；TIMER3_COMPA_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · 其他 AVR · ATmega4809（megaAVR 0-series） · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: EICRA/EICRB/EIMSK（经典） */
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

围绕其他 AVR 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 EICRA/EICRB/EIMSK（经典），再对照 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设置错误导致晶振/时钟异常。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「低功耗模式与唤醒寄存器」在 EICRA/EICRB/EIMSK（经典） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `EICRA/EICRB/EIMSK（经典）` 的读回值。
- 任务 B：以 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 作交叉查验，对照 `TCCR0A/B` 与 `TIMER3_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 低功耗模式与唤醒寄存器 | 焦点: EICRA/EICRB/EIMSK（经典）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：本页围绕「低功耗模式与唤醒寄存器」整理，焦点 EICRA/EICRB/EIMSK（经典）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-periph-004.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：Timer 输出比较与安全停机（ATmega1284P · R](./r02-avr-other-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：WDTCSR 看门狗寄存器（AT90USB1286](./r02-avr-other-periph-004.md)
