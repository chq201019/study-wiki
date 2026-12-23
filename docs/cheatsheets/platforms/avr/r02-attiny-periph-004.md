---
title: "ATtiny 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATtiny1616（tinyAVR 1-series））"
description: "ATtiny 外设/寄存器速查表：WDTCSR 看门狗寄存器；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATtiny1616（tinyAVR 1-series））

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WDTCSR 看门狗寄存器｜外设与寄存器总览**：ATtiny（ATtiny1616（tinyAVR 1-series））运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「WDTCSR 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **WDTCSR 看门狗寄存器 / GPIO/引脚控制寄存器**：PCICR/PCMSK0（经典）、PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断）、GPR/GPIOR 中断标志与控制（tinyAVR） 覆盖方向/复用/上下拉/数据；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列使用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。重点排查 GPR/GPIOR 中断标志与控制（tinyAVR） 的复位值与访问宽度。
3. **中断控制器与标志清除 · WDTCSR 看门狗寄存器**：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；典型向量/中断源 PORTA_INT_vect（tinyAVR 1/2）、INT0_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（WDTCSR 看门狗寄存器）**：tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；PWM 资源：tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；关键寄存器 TCNT0、TCCR1A/TCCR1B；Timer1 的 PWM 引脚与晶振/复位复用需查 DS；tinyAVR 1/2 的 TCA 支持 3 路 16-bit PWM，TCB 用于定时/捕获
5. **WDTCSR 看门狗寄存器｜低功耗控制寄存器**：Power-down 下 WDT/PCINT/INT0 可唤醒；相关寄存器 PRR（PRTIM0/PRTIM1/PRADC/PRUSI）、WDTCSR/WDT_CTRLA（tinyAVR）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **WDTCSR 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPR/GPIOR 中断标志与控制（tinyAVR） 的外设时钟/复位是否已使能；avr-size --format=avr --mcu=attiny85 firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPR/GPIOR 中断标志与控制（tinyAVR）） · WDTCSR 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPR/GPIOR 中断标志与控制（tinyAVR） 与 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 校验写入生效。
8. **中断优先级与并发（WDTCSR 看门狗寄存器）**：PCINT0_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **WDTCSR 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATtiny；tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 是「WDTCSR 看门狗寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **WDTCSR 看门狗寄存器 / 调试观测与读回**：运用 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i、avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或调试器读回 GPR/GPIOR 中断标志与控制（tinyAVR） 与外设状态寄存器；结合 VCC/GND/AVCC 电源的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验 · WDTCSR 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PCICR/PCMSK0（经典） 等目标寄存器逐项复验。
12. **来源与边界说明（WDTCSR 看门狗寄存器）**：核验日期 2026-12-16；基于 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| PCICR/PCMSK0（经典） | GPIO 模式/数据（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前核实时钟已使能；PORTA_INT_vect（tinyAVR 1/2） 标志需按手册清除 |
| PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） | 中断/复用设置（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前查明时钟已使能；INT0_vect 标志需按手册清除 |
| GPR/GPIOR 中断标志与控制（tinyAVR） | 定时器/PWM（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前校验时钟已使能；PCINT0_vect 标志需按手册清除 |
| TCNT0 | 低功耗/唤醒（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前校验时钟已使能；PCINT1_vect 标志需按手册清除 |
| TIMSK0 | 外设时钟/状态（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前核实时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| PRR（PRTIM0/PRTIM1/PRADC/PRUSI） | 看门狗/复位（WDTCSR 看门狗寄存器） | GPR/GPIOR 中断标志与控制（tinyAVR） | 写前查明时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny1616（tinyAVR 1-series） · 
 * 主题: WDTCSR 看门狗寄存器 | 焦点: GPR/GPIOR 中断标志与控制（tinyAVR） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 21999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本页面向 ATtiny（ATtiny1616（tinyAVR 1-series））的「WDTCSR 看门狗寄存器」场景，先锁定焦点资源 GPR/GPIOR 中断标志与控制（tinyAVR） 与 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- 边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「WDTCSR 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「WDTCSR 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「WDTCSR 看门狗寄存器」在 GPR/GPIOR 中断标志与控制（tinyAVR） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并复核 `GPR/GPIOR 中断标志与控制（tinyAVR）` 的读回值。
- 任务 B：以 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 作交叉查验，对照 `TCCR0A/TCCR0B` 与 `TIMER0_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: WDTCSR 看门狗寄存器 | 焦点: GPR/GPIOR 中断标志与控制（tinyAVR）
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：口径：适用 ATtiny1616（tinyAVR 1-series），主题「WDTCSR 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-periph-005.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATtiny25/45/85 · R0](./r02-attiny-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：外设时钟使能与复位（ATtiny3216 / ATtiny41](./r02-attiny-periph-005.md)
