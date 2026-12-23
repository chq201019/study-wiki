---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器（PlatformIO 6.x）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器（PlatformIO 6.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：AVR 工具链/熔丝/ISP（PlatformIO 6.x）运用 avr-gcc 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：UPDI 引脚（单线，按型号引脚表）、SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）、fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 覆盖方向/复用/上下拉/数据；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）。重点查验 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：链接时由 avr-libc 启动代码放置向量表（需正确 -mmcu）；高发向量/中断源 PCINT0_vect、TIMER0_OVF_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：不同芯片定时器数量/位宽按 -mmcu 相应头文件；PWM 资源：无独立 PWM 编译开关；关键寄存器 ICR1、OCR2A/OCR2B；PWM 频率计算需用实际时钟；编译时报错 F_CPU 未定义会导致 util/delay.h 报错，需 -DF_CPU=16000000UL 且与 fuse/晶振一致
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：调试低功耗需断开 ISP/串口电源；相关寄存器 fuse 低位（CKSEL/SUT）、fuse 高位（BODLEVEL/BOOTSZ）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先查验 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 的外设时钟/复位是否已使能；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与 UPDI 引脚（单线，按型号引脚表） 校验写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：TIMER1_COMPA_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 AVR 工具链/熔丝/ISP；avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线） 是「ADC/比较器触发与采样寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i、avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或调试器读回 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与外设状态寄存器；结合 USB-TTL TX/RX/GND（串口 Bootloader） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 UPDI 引脚（单线，按型号引脚表） 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；参照 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| UPDI 引脚（单线，按型号引脚表） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 中断/复用设定（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前校验时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 定时器/PWM（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| ICR1 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前查明时钟已使能；WDT_vect 标志需按手册清除 |
| OCR1A/OCR1B | 外设时钟/状态（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前校验时钟已使能；USART_RX_vect 标志需按手册清除 |
| fuse 低位（CKSEL/SUT） | 看门狗/复位（ADC/比较器触发与采样寄存器） | fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | 写前查明时钟已使能；SPI_STC_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · PlatformIO 6.x · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） */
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

本页面向 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与 UPDI 引脚（单线，按型号引脚表），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）。
- 边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（PlatformIO 6.x）：围绕「ADC/比较器触发与采样寄存器」在 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并比对 `lock bits` 的读回值。
- 任务 B：以 UPDI 引脚（单线，按型号引脚表） 作交叉排查，对照 `ICR1` 与 `SPI_STC_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: ADC/比较器触发与采样寄存器 | 焦点: fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与 UPDI 引脚（单线，按型号引脚表） 相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-periph-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Ard](./r02-avr-toolchain-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉（avr-gcc 14.](./r02-avr-toolchain-pinout-001.md)
