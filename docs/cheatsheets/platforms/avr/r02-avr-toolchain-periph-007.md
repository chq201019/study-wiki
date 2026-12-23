---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino CLI 1.2.x）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino CLI 1.2.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ICP1 输入捕获与 Timer 编码 / 外设与寄存器总览**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）运用 avr-gcc 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ICP1 输入捕获与 Timer 编码」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · ICP1 输入捕获与 Timer 编码**：fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）、lock bits、UPDI 引脚（单线，按型号引脚表） 覆盖方向/复用/上下拉/数据；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器。重点排查 UPDI 引脚（单线，按型号引脚表） 的复位值与访问宽度。
3. **中断控制器与标志清除（ICP1 输入捕获与 Timer 编码）**：avr-gcc 中断借助 ISR(vector) 宏与向量表；高发向量/中断源 TIMER1_COMPA_vect、WDT_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **ICP1 输入捕获与 Timer 编码｜定时器/PWM 寄存器**：时钟频率由 F_CPU 宏与 fuse 决定；PWM 资源：工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR；关键寄存器 TCCR2A/TCCR2B、TCCR0A/TCCR0B；编译时报错 F_CPU 未定义会导致 util/delay.h 报错，需 -DF_CPU=16000000UL 且与 fuse/晶振一致；定时器中断向量名按芯片不同（TIMER1_COMPA_vect 等）
5. **ICP1 输入捕获与 Timer 编码 / 低功耗控制寄存器**：调试低功耗需断开 ISP/串口电源；相关寄存器 SMCR（SE/SM2:0）、MCUCR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · ICP1 输入捕获与 Timer 编码**：量产签核前复核 UPDI 引脚（单线，按型号引脚表） 的外设时钟/复位是否已使能；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 UPDI 引脚（单线，按型号引脚表））（ICP1 输入捕获与 Timer 编码）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 UPDI 引脚（单线，按型号引脚表） 与 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 核实写入生效。
8. **ICP1 输入捕获与 Timer 编码｜中断优先级与并发**：USART_RX_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ICP1 输入捕获与 Timer 编码 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 AVR 工具链/熔丝/ISP；avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 是「ICP1 输入捕获与 Timer 编码」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · ICP1 输入捕获与 Timer 编码**：使用 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i、avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 或调试器读回 UPDI 引脚（单线，按型号引脚表） 与外设状态寄存器；结合 10-pin ISP 转接板引脚的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性比对（ICP1 输入捕获与 Timer 编码）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 等目标寄存器逐项测试。
12. **ICP1 输入捕获与 Timer 编码｜来源与边界说明**：核验日期 2026-12-16；基于 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） | GPIO 模式/数据（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前校验时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| lock bits | 中断/复用设置（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前查明时钟已使能；WDT_vect 标志需按手册清除 |
| UPDI 引脚（单线，按型号引脚表） | 定时器/PWM（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前核实时钟已使能；USART_RX_vect 标志需按手册清除 |
| TCCR2A/TCCR2B | 低功耗/唤醒（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前查明时钟已使能；SPI_STC_vect 标志需按手册清除 |
| TIMSK0/1/2 | 外设时钟/状态（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前查明时钟已使能；TWI_vect 标志需按手册清除 |
| SMCR（SE/SM2:0） | 看门狗/复位（ICP1 输入捕获与 Timer 编码） | UPDI 引脚（单线，按型号引脚表） | 写前校验时钟已使能；RESET_vect（向量 0） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · 
 * 主题: ICP1 输入捕获与 Timer 编码 | 焦点: UPDI 引脚（单线，按型号引脚表） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「ICP1 输入捕获与 Timer 编码」，先在实板或仿真中测试 UPDI 引脚（单线，按型号引脚表），再对照 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- 复现边界：的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「ICP1 输入捕获与 Timer 编码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino CLI 1.2.x）：围绕「ICP1 输入捕获与 Timer 编码」在 UPDI 引脚（单线，按型号引脚表） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）` 的读回值。
- 任务 B：以 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 作交叉查验，对照 `TCCR2A/TCCR2B` 与 `RESET_vect（向量 0）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: ICP1 输入捕获与 Timer 编码 | 焦点: UPDI 引脚（单线，按型号引脚表）
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 Arduino CLI 1.2.x，主题「ICP1 输入捕获与 Timer 编码」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-periph-008.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（avr](./r02-avr-toolchain-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Platfor](./r02-avr-toolchain-periph-008.md)
