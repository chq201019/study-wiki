---
title: "ATtiny 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATtiny25/45/85）"
description: "ATtiny 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATtiny25/45/85）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ATtiny（ATtiny25/45/85）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断）、GPR/GPIOR 中断标志与控制（tinyAVR）、DDRB/PORTB/PINB（经典 tiny） 覆盖方向/复用/上下拉/数据；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS。重点查验 DDRB/PORTB/PINB（经典 tiny） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；典型向量/中断源 TIMER0_OVF_vect、TIMER0_COMPA_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；PWM 资源：tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；关键寄存器 TCA0_CTRLA/CTRLB/PER/CCMP0–2、TCCR1A/TCCR1B；tinyAVR 1/2 的 TCA 支持 3 路 16-bit PWM，TCB 用于定时/捕获；ATtiny85 Timer0 与 Timer1 时钟源/预分频选择有限，PWM 频率由 TCCR 设定决定
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Power-down 下 WDT/PCINT/INT0 可唤醒；相关寄存器 WDTCSR/WDT_CTRLA（tinyAVR）、GIMSK/GIFR/PCMSK（经典）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 DDRB/PORTB/PINB（经典 tiny） 的外设时钟/复位是否已使能；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 DDRB/PORTB/PINB（经典 tiny））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 DDRB/PORTB/PINB（经典 tiny） 与 PCICR/PCMSK0（经典） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER1_OVF_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATtiny；RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复） 是「低功耗模式与唤醒寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i、arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 或调试器读回 DDRB/PORTB/PINB（经典 tiny） 与外设状态寄存器；结合 ATtiny85 PB2（SCK/SCL/INT0） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） | GPIO 模式/数据（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前核实时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| GPR/GPIOR 中断标志与控制（tinyAVR） | 中断/复用设定（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前查明时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| DDRB/PORTB/PINB（经典 tiny） | 定时器/PWM（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前核实时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| TCA0_CTRLA/CTRLB/PER/CCMP0–2 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前校验时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| TCB0_CTRLA/CCMP（tinyAVR） | 外设时钟/状态（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前校验时钟已使能；WDT_vect 标志需按手册清除 |
| WDTCSR/WDT_CTRLA（tinyAVR） | 看门狗/复位（低功耗模式与唤醒寄存器） | DDRB/PORTB/PINB（经典 tiny） | 写前查明时钟已使能；ADC_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ATtiny25/45/85 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: DDRB/PORTB/PINB（经典 tiny） */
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

围绕 ATtiny 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 DDRB/PORTB/PINB（经典 tiny），再对照 PCICR/PCMSK0（经典） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设置错）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny25/45/85）：围绕「低功耗模式与唤醒寄存器」在 DDRB/PORTB/PINB（经典 tiny） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并查验 `DDRB/PORTB/PINB（经典 tiny）` 的读回值。
- 任务 B：以 PCICR/PCMSK0（经典） 作交叉排查，对照 `TCNT1` 与 `ADC_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 低功耗模式与唤醒寄存器 | 焦点: DDRB/PORTB/PINB（经典 tiny）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 DDRB/PORTB/PINB（经典 tiny）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-periph-004.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：Timer 输出比较与安全停机（ATtiny84A](./r02-attiny-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATtiny1616（tinyAV](./r02-attiny-periph-004.md)
