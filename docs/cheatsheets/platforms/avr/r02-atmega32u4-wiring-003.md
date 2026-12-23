---
title: "ATmega32U4 模块接线速查表：电机驱动 A4988/TB6612（Pro Micro 5V/16MHz）"
description: "ATmega32U4 模块接线速查表：电机驱动 A4988/TB6612；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：电机驱动 A4988/TB6612（Pro Micro 5V/16MHz）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ATmega32U4（Pro Micro 5V/16MHz）接「电机驱动 A4988/TB6612」模块前，先校验模块供电/逻辑电平与 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 一致；本篇以 PWM 调光 LED（D9/PB5，Timer1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（D9/PB5，Timer1） 或无源蜂鸣器（D8/PB4）；以免占用启动/程序存储/USB/调试引脚；A0–A5（PF7/PF6/PF5/PF4/PF1/PF0）、RESET（独立复位引脚） 可作候选但需查验复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：EICRA 设置方向/上下拉/开漏/推挽；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：外部中断 INT0–INT3、INT6（EICRA 设置触发沿、EIMSK 使能） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER3_OVF_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：看门狗 WDT；7 路 PWM：D3、D5、D6、D9、D10、D11、D13（Timer0/1/3/4 产生）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：WDT、INTx、PCINT、TWI 可唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCSR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：超声波 HC-SR04（D9/D10） 与 WS2812 灯带（D6 或 D11） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（D8/PB4） 与 PWM 调光 LED（D9/PB5，Timer1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；XTAL1/XTAL2（16 MHz 晶振） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCCR4A/TCCR4B/TCCR4C/TCCR4D/TCCR4E 设置与实测频率。
11. **迁移与替换模块复核（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（D9/D10） | PWM 调光 LED（D9/PB5，Timer1） | 上拉/限流/去抖 | Pro Micro 5V/16MHz：复核引脚复用与 TIMER3_OVF_vect 边界 |
| WS2812 灯带（D6 或 D11） | PWM 调光 LED（D9/PB5，Timer1） | PWM 通道与频率 | Pro Micro 5V/16MHz：比对引脚复用与 TIMER4_OVF_vect 边界 |
| 光敏 ADC（A0/PF7） | PWM 调光 LED（D9/PB5，Timer1） | 独立供电共地 | Pro Micro 5V/16MHz：查验引脚复用与 WDT_vect 边界 |
| 按键（D2/PD1 或 D4/PD4 + 中断） | PWM 调光 LED（D9/PB5，Timer1） | 续流/电平转换 | Pro Micro 5V/16MHz：查验引脚复用与 INT0_vect 边界 |
| 旋转编码器 EC11（D2/D3 + PCINT） | PWM 调光 LED（D9/PB5，Timer1） | ADC 分压与参考 | Pro Micro 5V/16MHz：比对引脚复用与 INT1_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega32U4 · Pro Micro 5V/16MHz · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: PWM 调光 LED（D9/PB5，Timer1） */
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

围绕 ATmega32U4 的「电机驱动 A4988/TB6612」，先在实板或仿真中测试 PWM 调光 LED（D9/PB5，Timer1），再对照无源蜂鸣器（D8/PB4） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer4 PWM 与 USB 冲突导致断连。
- WDT 复位循环（未喂狗）。
- D0/D1 被 USB 占用导致 Serial1 异常。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Micro 5V/16MHz）：围绕「电机驱动 A4988/TB6612」在 PWM 调光 LED（D9/PB5，Timer1） 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:leonardo` 的输出，并复核 `PCMSK0/PCMSK1` 的读回值。
- 任务 B：以无源蜂鸣器（D8/PB4） 作交叉查验，对照 `TCCR3A/TCCR3B/TCCR3C` 与 `INT2_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 电机驱动 A4988/TB6612 | 焦点: PWM 调光 LED（D9/PB5，Timer1）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点 PWM 调光 LED（D9/PB5，Timer1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-wiring-004.md)

---

**上一篇**：[ATmega32U4 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino](./r02-atmega32u4-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega32U4-AU](./r02-atmega32u4-wiring-004.md)
