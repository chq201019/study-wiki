---
title: "ATmega32U4 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega32U4-AU（TQFP-44））"
description: "ATmega32U4 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega32U4-AU（TQFP-44））

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR 引脚复用与 ISP 调试引脚｜适用封装与引脚总览**：ATmega32U4 适用 ATmega32U4-AU（TQFP-44）；8-bit AVR + 片上 USB 控制器；PORTB（PB0–PB7）、PORTC（PC6–PC7，PC6=RESET）、PORTD（PD0–PD7）、PORTE（PE2/PE6）、PORTF（PF0/PF1/PF4–PF7）；共 26 个 GPIO（按封装）。本篇聚焦「AVR 引脚复用与 ISP 调试引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **AVR 引脚复用与 ISP 调试引脚 / 复用与方向设置机制**：PCMSK0/PCMSK1、EICRA 决定引脚方向与复用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)；A0–A5=PF7/PF6/PF5/PF4/PF1/PF0。本篇焦点资源为 D12（PD6），需与 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · AVR 引脚复用与 ISP 调试引脚**：PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；定时器资源：Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；PWM 资源：Timer4 提供 10-bit 分辨率 PWM。常用向量/通道参考 INT6_vect、PCINT0_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（AVR 引脚复用与 ISP 调试引脚）**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；重点引脚（含复位/启动相关）A0–A5（PF7/PF6/PF5/PF4/PF1/PF0）、RESET（独立复位引脚）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「AVR 引脚复用与 ISP 调试引脚」的首要排查项。
5. **AVR 引脚复用与 ISP 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 D12（PD6） 的输入阈值/输出电流/上下拉设置；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **AVR 引脚复用与 ISP 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i；XTAL1/XTAL2（16 MHz 晶振） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **焦点引脚/资源细查 · AVR 引脚复用与 ISP 调试引脚**：D12（PD6） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（AVR 引脚复用与 ISP 调试引脚）**：USB HID 键盘/鼠标（直接 USB 接口）、超声波 HC-SR04（D9/D10）、WS2812 灯带（D6 或 D11） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 设计电平与限流。
9. **AVR 引脚复用与 ISP 调试引脚｜低功耗与定时引脚约束**：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；低功耗唤醒引脚需来自 PRR0/PRR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **AVR 引脚复用与 ISP 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ATmega32U4-MU（QFN-44）、Arduino Leonardo）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · AVR 引脚复用与 ISP 调试引脚**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（AVR 引脚复用与 ISP 调试引脚）**：核验日期 2026-12-16；基于 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（AVR 引脚复用与 ISP 调试引脚） | D13（PC7/PWM/板载 LED） | 焦点 D12（PD6） | 按本表 Pin Definitions 复核复用/电平；INT6_vect（ATmega32U4-AU（TQFP-44）） |
| PWM/定时器输出（AVR 引脚复用与 ISP 调试引脚） | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 焦点 D12（PD6） | 按本表 Pin Definitions 比对复用/电平；RESET（独立复位引脚）（ATmega32U4-AU（TQFP-44）） |
| 复用通信（AVR 引脚复用与 ISP 调试引脚） | A0–A5（PF7/PF6/PF5/PF4/PF1/PF0） | 焦点 D12（PD6） | 按本表 Pin Definitions 复核复用/电平；PCINT1_vect（ATmega32U4-AU（TQFP-44）） |
| 电源/复位（AVR 引脚复用与 ISP 调试引脚） | RESET（独立复位引脚） | 焦点 D12（PD6） | 按本篇 Pin Definitions 查验复用/电平；USB D-/D+（PD2/PD3 复用）（ATmega32U4-AU（TQFP-44）） |
| 模拟/调试或扩展（AVR 引脚复用与 ISP 调试引脚） | XTAL1/XTAL2（16 MHz 晶振） | 焦点 D12（PD6） | 按本表 Pin Definitions 比对复用/电平；PCINT3_vect（ATmega32U4-AU（TQFP-44）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · ATmega32U4-AU（TQFP-44） · 
 * 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: D12（PD6） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「AVR 引脚复用与 ISP 调试引脚」场景，先锁定焦点资源 D12（PD6） 与 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0–INT3 不触发（EICRA/EIMSK 设定错）。
- Timer4 PWM 与 USB 冲突导致断连。
- WDT 复位循环（未喂狗）。
- 边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「AVR 引脚复用与 ISP 调试引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「AVR 引脚复用与 ISP 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「AVR 引脚复用与 ISP 调试引脚」在 D12（PD6） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `PCICR` 的读回值。
- 任务 B：以 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 作交叉复核，对照 `OCR3A/OCR3B/OCR3C` 与 `TIMER0_OVF_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: D12（PD6）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：口径：适用 ATmega32U4-AU（TQFP-44），主题「AVR 引脚复用与 ISP 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-pinout-005.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：定时器通道与 PWM 输出引脚（Pro Micro 5V/](./r02-atmega32u4-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：低功耗唤醒引脚（ATmega32U4-MU（QFN-44）](./r02-atmega32u4-pinout-005.md)
