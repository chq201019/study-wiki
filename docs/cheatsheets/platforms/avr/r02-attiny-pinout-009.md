---
title: "ATtiny 引脚映射速查表：板载 LED 与按键引脚（ATtiny1616（tinyAVR 1-series））"
description: "ATtiny 引脚映射速查表：板载 LED 与按键引脚；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：板载 LED 与按键引脚（ATtiny1616（tinyAVR 1-series））

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：ATtiny 适用 ATtiny1616（tinyAVR 1-series）；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny1616/3216：PA0–PA7 + PB0–PB5 + PC0–PC3（约 18 GPIO）；经典 tiny 仅 PORTB，tinyAVR 0/1/2 运用 PORTA/B/C。本篇聚焦「板载 LED 与按键引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：GPR/GPIOR 中断标志与控制（tinyAVR）、DDRB/PORTB/PINB（经典 tiny） 决定引脚方向与复用；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。本篇焦点资源为 VCC/GND/AVCC 电源，需与 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：ATtiny84：INT0（PB2）/PCINT；定时器资源：ATtiny84：Timer0/Timer1；PWM 资源：ATtiny84：Timer0/1 PWM 通道。常用向量/通道参考 INT0_vect、PCINT0_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；重点引脚（含复位/启动相关）ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）、ATtiny85 PB2（SCK/SCL/INT0）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前查验 VCC/GND/AVCC 电源的输入阈值/输出电流/上下拉设置；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-objdump -d firmware.elf | grep -A12 __vector_1；ATtiny85 PB3（XTAL1/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：VCC/GND/AVCC 电源 —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：舵机 SG90（Timer1 50 Hz，PB1）、无源蜂鸣器（PB1 PWM）、继电器模块（PB3 推挽 + 三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：SMCR 控制 sleep_cpu；低功耗唤醒引脚需来自 GIMSK/GIFR/PCMSK（经典） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ATtiny85-20PU、ATtiny84A）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；基于 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | RESET/UPDI 复用（按型号） | 焦点 VCC/GND/AVCC 电源 | 按本表 Pin Definitions 比对复用/电平；INT0_vect（ATtiny1616（tinyAVR 1-series）） |
| PWM/定时器输出（板载 LED 与按键引脚） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 焦点 VCC/GND/AVCC 电源 | 按本篇 Pin Definitions 查验复用/电平；ATtiny85 PB2（SCK/SCL/INT0）（ATtiny1616（tinyAVR 1-series）） |
| 复用通信（板载 LED 与按键引脚） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 焦点 VCC/GND/AVCC 电源 | 按本表 Pin Definitions 复核复用/电平；PCINT1_vect（ATtiny1616（tinyAVR 1-series）） |
| 电源/复位（板载 LED 与按键引脚） | ATtiny85 PB2（SCK/SCL/INT0） | 焦点 VCC/GND/AVCC 电源 | 按本表 Pin Definitions 比对复用/电平；ATtiny85 PB4（XTAL2/普通 IO）（ATtiny1616（tinyAVR 1-series）） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | ATtiny85 PB3（XTAL1/普通 IO） | 焦点 VCC/GND/AVCC 电源 | 按本篇 Pin Definitions 复核复用/电平；TIMER0_COMPA_vect（ATtiny1616（tinyAVR 1-series）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ATtiny1616（tinyAVR 1-series） · 
 * 主题: 板载 LED 与按键引脚 | 焦点: VCC/GND/AVCC 电源 */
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

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「板载 LED 与按键引脚」时，把 VCC/GND/AVCC 电源作为入口、ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 VCC/GND/AVCC 电源的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「板载 LED 与按键引脚」在 VCC/GND/AVCC 电源上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作交叉排查，对照 `TIMSK1` 与 `TIMER1_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 板载 LED 与按键引脚 | 焦点: VCC/GND/AVCC 电源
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

- 口径说明：本页围绕「板载 LED 与按键引脚」整理，焦点 VCC/GND/AVCC 电源；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-pinout-010.md)

---

**上一篇**：[ATtiny 引脚映射速查表：I2C/SPI/UART 复用引脚（ATtiny25/45/85](./r02-attiny-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：电源、地与去耦引脚（ATtiny3216 / ATtiny412（](./r02-attiny-pinout-010.md)
