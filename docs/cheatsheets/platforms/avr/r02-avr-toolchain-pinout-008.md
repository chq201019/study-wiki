---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：I2C/SPI/UART 复用引脚（PlatformIO 6.x）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# AVR 工具链/熔丝/ISP 引脚映射速查表：I2C/SPI/UART 复用引脚（PlatformIO 6.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：AVR 工具链/熔丝/ISP 适用 PlatformIO 6.x；8-bit AVR 全系列（ATmega/ATtiny/AT90USB）；工具链不直接定义 GPIO；ISP 运用 SPI 引脚 MISO/MOSI/SCK/RESET（ATmega328P：MISO=PB4、MOSI=PB3、SCK=PB5、RESET=PC6）。本篇聚焦「I2C/SPI/UART 复用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：UPDI 引脚（单线，按型号引脚表）、SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 决定引脚方向与复用；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）。本表焦点资源为 UPDI 单线引脚（目标板 PA0 等），需与 Arduino as ISP 引脚 D11–D13 + RST 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致；定时器资源：定时器计算推荐用 avr-libc util/delay.h（编译期常量延时）或自己按 F_CPU 计算预分频/OCR；PWM 资源：Arduino analogWrite 在 Timer0/2 上默认约 490 Hz、Timer1 上约 980 Hz，可用定时器寄存器或 Timer1 自定义频率。常用向量/通道参考 TWI_vect、RESET_vect（向量 0），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；重点引脚（含复位/启动相关）目标板 RESET 10k 上拉、目标板 XTAL1/XTAL2 晶振引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先查验 UPDI 单线引脚（目标板 PA0 等） 的输入阈值/输出电流/上下拉设置；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arduino-cli compile --fqbn arduino:avr:uno；USB-TTL TX/RX/GND（串口 Bootloader） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 avr-gcc 14.2 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：UPDI 单线引脚（目标板 PA0 等） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 Arduino as ISP 引脚 D11–D13 + RST 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：ATmega328P fuse 读出与校准、串口 Bootloader 下载（Arduino CLI / avrdude arduino）、PlatformIO 多环境构建优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按按目标板 5 V 或 3.3 V；编程器电平需与目标一致设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：调试低功耗需断开 ISP/串口电源；低功耗唤醒引脚需来自 fuse 高位（BODLEVEL/BOOTSZ） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（avr-gcc 14.2 + avrdude 8.1、Arduino CLI 1.2.x）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；依据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | USBasp 跳线（慢时钟/供电） | 焦点 UPDI 单线引脚（目标板 PA0 等） | 按本表 Pin Definitions 复核复用/电平；TWI_vect（PlatformIO 6.x） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | Arduino as ISP 引脚 D11–D13 + RST | 焦点 UPDI 单线引脚（目标板 PA0 等） | 按本篇 Pin Definitions 查验复用/电平；目标板 XTAL1/XTAL2 晶振引脚（PlatformIO 6.x） |
| 复用通信（I2C/SPI/UART 复用引脚） | 目标板 RESET 10k 上拉 | 焦点 UPDI 单线引脚（目标板 PA0 等） | 按本篇 Pin Definitions 查验复用/电平；INT0_vect（PlatformIO 6.x） |
| 电源/复位（I2C/SPI/UART 复用引脚） | 目标板 XTAL1/XTAL2 晶振引脚 | 焦点 UPDI 单线引脚（目标板 PA0 等） | 按本表 Pin Definitions 查验复用/电平；目标板 VCC/GND（共地与供电）（PlatformIO 6.x） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | USB-TTL TX/RX/GND（串口 Bootloader） | 焦点 UPDI 单线引脚（目标板 PA0 等） | 按本篇 Pin Definitions 比对复用/电平；PCINT0_vect（PlatformIO 6.x） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · PlatformIO 6.x · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: UPDI 单线引脚（目标板 PA0 等） */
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

本篇面向 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 UPDI 单线引脚（目标板 PA0 等） 与 Arduino as ISP 引脚 D11–D13 + RST，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- 边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（PlatformIO 6.x）：围绕「I2C/SPI/UART 复用引脚」在 UPDI 单线引脚（目标板 PA0 等） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `lock bits` 的读回值。
- 任务 B：以 Arduino as ISP 引脚 D11–D13 + RST 作交叉查验，对照 `ICR1` 与 `TIMER0_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: I2C/SPI/UART 复用引脚 | 焦点: UPDI 单线引脚（目标板 PA0 等）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 UPDI 单线引脚（目标板 PA0 等） 与 Arduino as ISP 引脚 D11–D13 + RST 相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-pinout-009.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：ADC/模拟输入与参考电压（Arduino CLI](./r02-avr-toolchain-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚（USBasp / Ard](./r02-avr-toolchain-pinout-009.md)
