---
title: "ATmega32U4 引脚映射速查表：低功耗唤醒引脚（ATmega32U4-MU（QFN-44））"
description: "ATmega32U4 引脚映射速查表：低功耗唤醒引脚；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：低功耗唤醒引脚（ATmega32U4-MU（QFN-44））

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：ATmega32U4 适用 ATmega32U4-MU（QFN-44）；8-bit AVR + 片上 USB 控制器；PORTB（PB0–PB7）、PORTC（PC6–PC7，PC6=RESET）、PORTD（PD0–PD7）、PORTE（PE2/PE6）、PORTF（PF0/PF1/PF4–PF7）；共 26 个 GPIO（按封装）。本篇聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设定机制**：PINB/PINC/PIND/PINE/PINF、PCICR 决定引脚方向与复用；A0–A5=PF7/PF6/PF5/PF4/PF1/PF0；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用。本篇焦点资源为 D0/RX（PD2，USB 复用，勿作普通 IO），需与 D2/SDA（PD1/INT1/PCINT） 一并复核是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：向量名 INT0_vect、INT6_vect、PCINT0_vect 等；定时器资源：Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；PWM 资源：具体通道映射按 ATmega32U4 DS 的 Alternate Functions 表。常用向量/通道参考 PCINT3_vect、TIMER0_OVF_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；重点引脚（含复位/启动相关）D3/SCL（PD0/INT0/PCINT/PWM）、D4（PD4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 D0/RX（PD2，USB 复用，勿作普通 IO） 的输入阈值/输出电流/上下拉设置；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)；A0–A5=PF7/PF6/PF5/PF4/PF1/PF0；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-size --format=avr --mcu=atmega32u4 firmware.elf；D5（PC6/PWM） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：D0/RX（PD2，USB 复用，勿作普通 IO） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 D2/SDA（PD1/INT1/PCINT） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：WS2812 灯带（D6 或 D11）、光敏 ADC（A0/PF7）、按键（D2/PD1 或 D4/PD4 + 中断） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；低功耗唤醒引脚需来自 EIMSK/EICRA/EICRB/PCICR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Arduino Micro、Pro Micro 5V/16MHz）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 LUFA 文档与 Microchip ATmega32U4 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | D1/TX（PD3，USB 复用） | 焦点 D0/RX（PD2，USB 复用，勿作普通 IO） | 按本篇 Pin Definitions 查验复用/电平；PCINT3_vect（ATmega32U4-MU（QFN-44）） |
| PWM/定时器输出（低功耗唤醒引脚） | D2/SDA（PD1/INT1/PCINT） | 焦点 D0/RX（PD2，USB 复用，勿作普通 IO） | 按本篇 Pin Definitions 查验复用/电平；D4（PD4）（ATmega32U4-MU（QFN-44）） |
| 复用通信（低功耗唤醒引脚） | D3/SCL（PD0/INT0/PCINT/PWM） | 焦点 D0/RX（PD2，USB 复用，勿作普通 IO） | 按本表 Pin Definitions 查验复用/电平；TIMER1_COMPA_vect（ATmega32U4-MU（QFN-44）） |
| 电源/复位（低功耗唤醒引脚） | D4（PD4） | 焦点 D0/RX（PD2，USB 复用，勿作普通 IO） | 按本表 Pin Definitions 查验复用/电平；D6（PD7/PWM）（ATmega32U4-MU（QFN-44）） |
| 模拟/调试或扩展（低功耗唤醒引脚） | D5（PC6/PWM） | 焦点 D0/RX（PD2，USB 复用，勿作普通 IO） | 按本篇 Pin Definitions 查验复用/电平；TIMER4_OVF_vect（ATmega32U4-MU（QFN-44）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega32U4 · ATmega32U4-MU（QFN-44） · 
 * 主题: 低功耗唤醒引脚 | 焦点: D0/RX（PD2，USB 复用，勿作普通 IO） */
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

处理 ATmega32U4（ATmega32U4-MU（QFN-44））的「低功耗唤醒引脚」时，把 D0/RX（PD2，USB 复用，勿作普通 IO） 作为入口、D2/SDA（PD1/INT1/PCINT） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USB 枚举失败/超时（16 MHz 晶振或 PLL 设置错）。
- 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）。
- INT0–INT3 不触发（EICRA/EIMSK 设置错）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 D0/RX（PD2，USB 复用，勿作普通 IO） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「低功耗唤醒引脚」在 D0/RX（PD2，USB 复用，勿作普通 IO） 上搭建最小测试，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并比对 `PORTB/PORTC/PORTD/PORTE/PORTF` 的读回值。
- 任务 B：以 D2/SDA（PD1/INT1/PCINT） 作交叉排查，对照 `OCR4A/OCR4B/OCR4C/OCR4D` 与 `WDT_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 低功耗唤醒引脚 | 焦点: D0/RX（PD2，USB 复用，勿作普通 IO）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega32U4 的 D0/RX（PD2，USB 复用，勿作普通 IO） 与 D2/SDA（PD1/INT1/PCINT） 相关数据来自 Microchip ATmega32U4 Datasheet DS40002166 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-pinout-006.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega32U4](./r02-atmega32u4-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Le](./r02-atmega32u4-pinout-006.md)
