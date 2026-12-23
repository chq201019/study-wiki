---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（avr-gcc 14.2 + avrdude 8.1）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（avr-gcc 14.2 + avrdude 8.1）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TCCR/OCR PWM 通道寄存器）**：AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）采用 avr-gcc 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TCCR/OCR PWM 通道寄存器」，寄存器名与位域以本页参考手册为准。
2. **TCCR/OCR PWM 通道寄存器｜GPIO/引脚控制寄存器**：UPDI 引脚（单线，按型号引脚表）、SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）、fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 覆盖方向/复用/上下拉/数据；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器。重点排查 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 的复位值与访问宽度。
3. **TCCR/OCR PWM 通道寄存器 / 中断控制器与标志清除**：avr-gcc 中断借助 ISR(vector) 宏与向量表；高发向量/中断源 USART_RX_vect、SPI_STC_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TCCR/OCR PWM 通道寄存器**：时钟频率由 F_CPU 宏与 fuse 决定；PWM 资源：工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR；关键寄存器 TIFR0/1/2、OCR2A/OCR2B；编译时报错 F_CPU 未定义会导致 util/delay.h 报错，需 -DF_CPU=16000000UL 且与 fuse/晶振一致；定时器中断向量名按芯片不同（TIMER1_COMPA_vect 等）
5. **低功耗控制寄存器（TCCR/OCR PWM 通道寄存器）**：需核实 fuse 中 BOD/时钟设定与低功耗目标一致；相关寄存器 WDTCSR、fuse 低位（CKSEL/SUT）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TCCR/OCR PWM 通道寄存器｜时钟使能、复位与访问前提**：设置前复核 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 的外设时钟/复位是否已使能；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TCCR/OCR PWM 通道寄存器 / 寄存器设定顺序（焦点 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与 UPDI 引脚（单线，按型号引脚表） 校验写入生效。
8. **中断优先级与并发 · TCCR/OCR PWM 通道寄存器**：TWI_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TCCR/OCR PWM 通道寄存器）**：禁止把其他系列寄存器/位域套用到 AVR 工具链/熔丝/ISP；undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义） 是「TCCR/OCR PWM 通道寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TCCR/OCR PWM 通道寄存器｜调试观测与读回**：运用 avr-objdump -d firmware.elf | grep -A15 __vector_1、arduino-cli compile --fqbn arduino:avr:uno 或调试器读回 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与外设状态寄存器；结合 USB-TTL TX/RX/GND（串口 Bootloader） 的实测波形/电平判断是设定异常还是电气异常。
11. **TCCR/OCR PWM 通道寄存器 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 UPDI 引脚（单线，按型号引脚表） 等目标寄存器逐项复验。
12. **来源与边界说明 · TCCR/OCR PWM 通道寄存器**：核验日期 2026-12-16；基于 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| UPDI 引脚（单线，按型号引脚表） | GPIO 模式/数据（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前核实时钟已使能；USART_RX_vect 标志需按手册清除 |
| SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 中断/复用设置（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前核实时钟已使能；SPI_STC_vect 标志需按手册清除 |
| fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 定时器/PWM（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前校验时钟已使能；TWI_vect 标志需按手册清除 |
| TIFR0/1/2 | 低功耗/唤醒（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前核实时钟已使能；RESET_vect（向量 0） 标志需按手册清除 |
| TCCR0A/TCCR0B | 外设时钟/状态（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前核实时钟已使能；INT0_vect 标志需按手册清除 |
| WDTCSR | 看门狗/复位（TCCR/OCR PWM 通道寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前校验时钟已使能；INT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · 
 * 主题: TCCR/OCR PWM 通道寄存器 | 焦点: fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「TCCR/OCR PWM 通道寄存器」时，把 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 作为入口、UPDI 引脚（单线，按型号引脚表） 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）。
- UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）。
- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「TCCR/OCR PWM 通道寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「TCCR/OCR PWM 通道寄存器」在 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并复核 `lock bits` 的读回值。
- 任务 B：以 UPDI 引脚（单线，按型号引脚表） 作交叉查验，对照 `TIFR0/1/2` 与 `INT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: TCCR/OCR PWM 通道寄存器 | 焦点: fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 avr-gcc 14.2 + avrdude 8.1，主题「TCCR/OCR PWM 通道寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-periph-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：定时器/PWM 无输出（USBasp / Ardui](./r02-avr-toolchain-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino](./r02-avr-toolchain-periph-002.md)
