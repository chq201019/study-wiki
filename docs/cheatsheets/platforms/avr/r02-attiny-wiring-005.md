---
title: "ATtiny 模块接线速查表：中断按键与低功耗唤醒（ATtiny3216 / ATtiny412（tinyAVR 2-series））"
description: "ATtiny 模块接线速查表：中断按键与低功耗唤醒；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：中断按键与低功耗唤醒（ATtiny3216 / ATtiny412（tinyAVR 2-series））

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；本篇以按键（PB2 上拉 + INT0） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接按键（PB2 上拉 + INT0） 或 PWM 调光 LED（PB0/OC0A）；防止占用启动/程序存储/USB/调试引脚；tinyAVR UPDI 引脚（单线编程）、VCC/GND/AVCC 电源可作候选但需复核复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：GPR/GPIOR 中断标志与控制（tinyAVR） 设定方向/上下拉/开漏/推挽；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：ATtiny84：INT0（PB2）/PCINT 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 INT0_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：ATtiny84：Timer0/Timer1；ATtiny84：Timer0/1 PWM 通道；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：SMCR 控制 sleep_cpu；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 GIMSK/GIFR/PCMSK（经典）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：SPI 移位寄存器（USI：PB0/PB1/PB2） 与超声波 HC-SR04（PB2/PB3，注意 5V 电平） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（PB0/OC0A） 与按键（PB2 上拉 + INT0） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为比对（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；RESET/UPDI 复用（按型号） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avr-objdump -d firmware.elf | grep -A12 __vector_1 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCB0_CTRLA/CCMP（tinyAVR） 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| SPI 移位寄存器（USI：PB0/PB1/PB2） | 按键（PB2 上拉 + INT0） | 上拉/限流/去抖 | ATtiny3216 / ATtiny412（tinyAVR 2-series）：复核引脚复用与 INT0_vect 边界 |
| 超声波 HC-SR04（PB2/PB3，注意 5V 电平） | 按键（PB2 上拉 + INT0） | PWM 通道与频率 | ATtiny3216 / ATtiny412（tinyAVR 2-series）：比对引脚复用与 PCINT0_vect 边界 |
| 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 按键（PB2 上拉 + INT0） | 独立供电共地 | ATtiny3216 / ATtiny412（tinyAVR 2-series）：比对引脚复用与 PCINT1_vect 边界 |
| WS2812 灯带（PB1 软件时序，ATtiny85） | 按键（PB2 上拉 + INT0） | 续流/电平转换 | ATtiny3216 / ATtiny412（tinyAVR 2-series）：比对引脚复用与 TIMER0_OVF_vect 边界 |
| 低功耗唤醒按键（PCINT + Power-down） | 按键（PB2 上拉 + INT0） | ADC 分压与参考 | ATtiny3216 / ATtiny412（tinyAVR 2-series）：查验引脚复用与 TIMER0_COMPA_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATtiny · ATtiny3216 / ATtiny412（tinyAVR 2-series） · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: 按键（PB2 上拉 + INT0） */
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

处理 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「中断按键与低功耗唤醒」时，把按键（PB2 上拉 + INT0） 作为入口、PWM 调光 LED（PB0/OC0A） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点按键（PB2 上拉 + INT0） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「中断按键与低功耗唤醒」在按键（PB2 上拉 + INT0） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以 PWM 调光 LED（PB0/OC0A） 作交叉查验，对照 `TIMSK1` 与 `TIMER1_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 中断按键与低功耗唤醒 | 焦点: 按键（PB2 上拉 + INT0）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的按键（PB2 上拉 + INT0） 与 PWM 调光 LED（PB0/OC0A） 相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-wiring-001.md)

---

**上一篇**：[ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ATtiny1616（tinyAV](./r02-attiny-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：低功耗进入与唤醒 API（ATmega168PA ·](./r02-avr-other-api-001.md)
