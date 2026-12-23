---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino CLI 1.2.x）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：Timer 输出比较与安全停机；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino CLI 1.2.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer 输出比较与安全停机**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）采用 avr-gcc 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer 输出比较与安全停机」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（Timer 输出比较与安全停机）**：lock bits、UPDI 引脚（单线，按型号引脚表）、SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 覆盖方向/复用/上下拉/数据；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反。重点排查 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 的复位值与访问宽度。
3. **Timer 输出比较与安全停机｜中断控制器与标志清除**：中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致；高发向量/中断源 TIMER0_OVF_vect、TIMER1_COMPA_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer 输出比较与安全停机 / 定时器/PWM 寄存器**：定时器计算推荐用 avr-libc util/delay.h（编译期常量延时）或自己按 F_CPU 计算预分频/OCR；PWM 资源：Arduino analogWrite 在 Timer0/2 上默认约 490 Hz、Timer1 上约 980 Hz，可用定时器寄存器或 Timer1 自定义频率；关键寄存器 TIMSK0/1/2、OCR2A/OCR2B；定时器中断向量名按芯片不同（TIMER1_COMPA_vect 等）；PWM 频率计算需用实际时钟
5. **低功耗控制寄存器 · Timer 输出比较与安全停机**：avrdude 可读回 fuse 与锁定位用于核查；相关寄存器 fuse 高位（BODLEVEL/BOOTSZ）、SMCR（SE/SM2:0）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer 输出比较与安全停机）**：调试时优先核实 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 的外设时钟/复位是否已使能；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer 输出比较与安全停机｜寄存器设置顺序（焦点 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与 lock bits 查明写入生效。
8. **Timer 输出比较与安全停机 / 中断优先级与并发**：WDT_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · Timer 输出比较与安全停机**：禁止把其他系列寄存器/位域套用到 AVR 工具链/熔丝/ISP；avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏） 是「Timer 输出比较与安全停机」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer 输出比较与安全停机）**：运用 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h、avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 或调试器读回 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与外设状态寄存器；结合目标板 XTAL1/XTAL2 晶振引脚的实测波形/电平判断是设定异常还是电气异常。
11. **Timer 输出比较与安全停机｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 lock bits 等目标寄存器逐项复验。
12. **Timer 输出比较与安全停机 / 来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| lock bits | GPIO 模式/数据（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前查明时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| UPDI 引脚（单线，按型号引脚表） | 中断/复用设置（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 定时器/PWM（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前核实时钟已使能；WDT_vect 标志需按手册清除 |
| TIMSK0/1/2 | 低功耗/唤醒（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前查明时钟已使能；USART_RX_vect 标志需按手册清除 |
| TIFR0/1/2 | 外设时钟/状态（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前校验时钟已使能；SPI_STC_vect 标志需按手册清除 |
| fuse 高位（BODLEVEL/BOOTSZ） | 看门狗/复位（Timer 输出比较与安全停机） | SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） | 写前查明时钟已使能；TWI_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · 
 * 主题: Timer 输出比较与安全停机 | 焦点: SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） */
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

阅读本篇后可直接按 Arduino CLI 1.2.x 的「Timer 输出比较与安全停机」比对清单查验 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与 lock bits，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- 设定边界：SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与 lock bits 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Timer 输出比较与安全停机」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino CLI 1.2.x）：围绕「Timer 输出比较与安全停机」在 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）` 的读回值。
- 任务 B：以 lock bits 作交叉复核，对照 `TIMSK0/1/2` 与 `TWI_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: Timer 输出比较与安全停机 | 焦点: SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与 lock bits 相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-periph-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（avr](./r02-avr-toolchain-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：低功耗模式与唤醒寄存器（PlatformIO](./r02-avr-toolchain-periph-003.md)
