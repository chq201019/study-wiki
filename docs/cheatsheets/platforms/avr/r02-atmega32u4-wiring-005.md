---
title: "ATmega32U4 模块接线速查表：中断按键与低功耗唤醒（ATmega32U4-MU（QFN-44））"
description: "ATmega32U4 模块接线速查表：中断按键与低功耗唤醒；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATmega32U4 模块接线速查表：中断按键与低功耗唤醒（ATmega32U4-MU（QFN-44））

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ATmega32U4（ATmega32U4-MU（QFN-44））接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 一致；本篇以无源蜂鸣器（D8/PB4） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（D8/PB4） 或 I2C OLED（D2 SDA / D3 SCL）；以免占用启动/程序存储/USB/调试引脚；D4（PD4）、D5（PC6/PWM） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：PCICR 设置方向/上下拉/开漏/推挽；USB 使用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：外部中断 INT0–INT3、INT6（EICRA 设置触发沿、EIMSK 使能） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMER3_OVF_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：看门狗 WDT；7 路 PWM：D3、D5、D6、D9、D10、D11、D13（Timer0/1/3/4 产生）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：SMCR 控制；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 USB 唤醒相关寄存器（按 32U4 手册）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：光敏 ADC（A0/PF7） 与按键（D2/PD1 或 D4/PD4 + 中断） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（D2 SDA / D3 SCL） 与无源蜂鸣器（D8/PB4） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；D6（PD7/PWM） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 OCR0A/OCR0B 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（A0/PF7） | 无源蜂鸣器（D8/PB4） | 上拉/限流/去抖 | ATmega32U4-MU（QFN-44）：复核引脚复用与 TIMER3_OVF_vect 边界 |
| 按键（D2/PD1 或 D4/PD4 + 中断） | 无源蜂鸣器（D8/PB4） | PWM 通道与频率 | ATmega32U4-MU（QFN-44）：复核引脚复用与 TIMER4_OVF_vect 边界 |
| 旋转编码器 EC11（D2/D3 + PCINT） | 无源蜂鸣器（D8/PB4） | 独立供电共地 | ATmega32U4-MU（QFN-44）：复核引脚复用与 WDT_vect 边界 |
| PWM 调光 LED（D9/PB5，Timer1） | 无源蜂鸣器（D8/PB4） | 续流/电平转换 | ATmega32U4-MU（QFN-44）：复核引脚复用与 INT0_vect 边界 |
| 舵机 SG90（D9/PB5，Timer1 50 Hz） | 无源蜂鸣器（D8/PB4） | ADC 分压与参考 | ATmega32U4-MU（QFN-44）：复核引脚复用与 INT1_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega32U4 · ATmega32U4-MU（QFN-44） · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: 无源蜂鸣器（D8/PB4） */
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

处理 ATmega32U4（ATmega32U4-MU（QFN-44））的「中断按键与低功耗唤醒」时，把无源蜂鸣器（D8/PB4） 作为入口、I2C OLED（D2 SDA / D3 SCL） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）。
- INT0–INT3 不触发（EICRA/EIMSK 设定错）。
- Timer4 PWM 与 USB 冲突导致断连。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点无源蜂鸣器（D8/PB4） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「中断按键与低功耗唤醒」在无源蜂鸣器（D8/PB4） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `PINB/PINC/PIND/PINE/PINF` 的读回值。
- 任务 B：以 I2C OLED（D2 SDA / D3 SCL） 作交叉排查，对照 `TIMSK0/1/3/4` 与 `INT2_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:leonardo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 中断按键与低功耗唤醒 | 焦点: 无源蜂鸣器（D8/PB4）
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega32U4 的无源蜂鸣器（D8/PB4） 与 I2C OLED（D2 SDA / D3 SCL） 相关数据来自 Microchip ATmega32U4 Datasheet DS40002166 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-wiring-001.md)

---

**上一篇**：[ATmega32U4 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega32U4-AU](./r02-atmega32u4-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P API 对照速查表：低功耗进入与唤醒 API（Arduino Uno R3](./r02-atmega328p-api-001.md)
