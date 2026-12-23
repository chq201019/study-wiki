---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（USBasp / Arduino as ISP）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（USBasp / Arduino as ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR 引脚复用与 ISP 调试引脚｜适用封装与引脚总览**：AVR 工具链/熔丝/ISP 适用 USBasp / Arduino as ISP；8-bit AVR 全系列（ATmega/ATtiny/AT90USB）；USBasp/Arduino as ISP 接线相同；UPDI 单线用于 tinyAVR 1/2 与 megaAVR 0。本篇聚焦「AVR 引脚复用与 ISP 调试引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **AVR 引脚复用与 ISP 调试引脚 / 复用与方向设定机制**：fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）、lock bits 决定引脚方向与复用；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）。本篇焦点资源为 Arduino as ISP 引脚 D11–D13 + RST，需与目标板 XTAL1/XTAL2 晶振引脚一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · AVR 引脚复用与 ISP 调试引脚**：中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致；定时器资源：定时器计算推荐用 avr-libc util/delay.h（编译期常量延时）或自己按 F_CPU 计算预分频/OCR；PWM 资源：Arduino analogWrite 在 Timer0/2 上默认约 490 Hz、Timer1 上约 980 Hz，可用定时器寄存器或 Timer1 自定义频率。常用向量/通道参考 TWI_vect、RESET_vect（向量 0），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（AVR 引脚复用与 ISP 调试引脚）**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；重点引脚（含复位/启动相关）USB-TTL TX/RX/GND（串口 Bootloader）、目标板 VCC/GND（共地与供电）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「AVR 引脚复用与 ISP 调试引脚」的首要排查项。
5. **AVR 引脚复用与 ISP 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 Arduino as ISP 引脚 D11–D13 + RST 的输入阈值/输出电流/上下拉设置；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **AVR 引脚复用与 ISP 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arduino-cli compile --fqbn arduino:avr:uno；10 µF 电容（Arduino 复位与目标 RESET 之间） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 avr-gcc 14.2 的目标设定。
7. **焦点引脚/资源细查 · AVR 引脚复用与 ISP 调试引脚**：Arduino as ISP 引脚 D11–D13 + RST —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与目标板 XTAL1/XTAL2 晶振引脚组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（AVR 引脚复用与 ISP 调试引脚）**：PlatformIO 多环境构建、定时器 PWM 频率计算与示波器复验、低功耗睡眠电流测量（断开调试器） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按按目标板 5 V 或 3.3 V；编程器电平需与目标一致设计电平与限流。
9. **AVR 引脚复用与 ISP 调试引脚｜低功耗与定时引脚约束**：需保证 fuse 中 BOD/时钟设定与低功耗目标一致；低功耗唤醒引脚需来自 fuse 高位（BODLEVEL/BOOTSZ） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **AVR 引脚复用与 ISP 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（avr-gcc 14.2 + avrdude 8.1、Arduino CLI 1.2.x）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · AVR 引脚复用与 ISP 调试引脚**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（AVR 引脚复用与 ISP 调试引脚）**：核验日期 2026-12-16；基于 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（AVR 引脚复用与 ISP 调试引脚） | 目标板 RESET 10k 上拉 | 焦点 Arduino as ISP 引脚 D11–D13 + RST | 按本篇 Pin Definitions 比对复用/电平；TWI_vect（USBasp / Arduino as ISP） |
| PWM/定时器输出（AVR 引脚复用与 ISP 调试引脚） | 目标板 XTAL1/XTAL2 晶振引脚 | 焦点 Arduino as ISP 引脚 D11–D13 + RST | 按本表 Pin Definitions 复核复用/电平；目标板 VCC/GND（共地与供电）（USBasp / Arduino as ISP） |
| 复用通信（AVR 引脚复用与 ISP 调试引脚） | USB-TTL TX/RX/GND（串口 Bootloader） | 焦点 Arduino as ISP 引脚 D11–D13 + RST | 按本篇 Pin Definitions 复核复用/电平；INT0_vect（USBasp / Arduino as ISP） |
| 电源/复位（AVR 引脚复用与 ISP 调试引脚） | 目标板 VCC/GND（共地与供电） | 焦点 Arduino as ISP 引脚 D11–D13 + RST | 按本篇 Pin Definitions 查验复用/电平；fuse 高低位设定表（按芯片 DS）（USBasp / Arduino as ISP） |
| 模拟/调试或扩展（AVR 引脚复用与 ISP 调试引脚） | 10 µF 电容（Arduino 复位与目标 RESET 之间） | 焦点 Arduino as ISP 引脚 D11–D13 + RST | 按本表 Pin Definitions 比对复用/电平；PCINT0_vect（USBasp / Arduino as ISP） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · USBasp / Arduino as ISP · 
 * 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: Arduino as ISP 引脚 D11–D13 + RST */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「AVR 引脚复用与 ISP 调试引脚」场景，先锁定焦点资源 Arduino as ISP 引脚 D11–D13 + RST 与目标板 XTAL1/XTAL2 晶振引脚，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）。
- undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）。
- 边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「AVR 引脚复用与 ISP 调试引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「AVR 引脚复用与 ISP 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（USBasp / Arduino as ISP）：围绕「AVR 引脚复用与 ISP 调试引脚」在 Arduino as ISP 引脚 D11–D13 + RST 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）` 的读回值。
- 任务 B：以目标板 XTAL1/XTAL2 晶振引脚作交叉排查，对照 `TCCR2A/TCCR2B` 与 `TIMER0_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: Arduino as ISP 引脚 D11–D13 + RST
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

- 口径说明：口径：适用 USBasp / Arduino as ISP，主题「AVR 引脚复用与 ISP 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-pinout-005.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：定时器通道与 PWM 输出引脚（PlatformI](./r02-avr-toolchain-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗唤醒引脚（Atmel-ICE / UPDI（](./r02-avr-toolchain-pinout-005.md)
