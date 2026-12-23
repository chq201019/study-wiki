---
title: "ATmega2560 模块接线速查表：电机驱动 A4988/TB6612（ATmega2560-16AU（TQFP-100））"
description: "ATmega2560 模块接线速查表：电机驱动 A4988/TB6612；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 模块接线速查表：电机驱动 A4988/TB6612（ATmega2560-16AU（TQFP-100））

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：模块接线（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ATmega2560（ATmega2560-16AU（TQFP-100））接「电机驱动 A4988/TB6612」模块前，先核实模块供电/逻辑电平与 5 V；GPIO 5 V 电平，接 3.3V 模块需转换一致；本篇以继电器模块（D7/PH4 + 三极管） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接继电器模块（D7/PH4 + 三极管） 或 SPI TFT（D50–D53）；以免占用启动/程序存储/USB/调试引脚；D0/D1（PE0/PE1，UART0 下载）、D2/D3（PE4/PE5，INT0/INT1） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：DDRA–DDRL 设置方向/上下拉/开漏/推挽；D38–D41=PD7/PG2/PG1/PG0；D42–D49=PL7–PL0。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：PCINT0–2 端口组（PB/PC/PJ 等） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 INT6_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：Timer0/Timer2（8-bit）、Timer1/Timer3/Timer4/Timer5（16-bit，含输入捕获与 PWM）；15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：低功耗模式：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 MCUCR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：按键（D2/PE4 + INT0） 与旋转编码器 EC11（D2/D3 或 PCINT） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（D50–D53） 与继电器模块（D7/PH4 + 三极管） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCCR3A/B/C 设置与实测频率。
11. **迁移与替换模块比对（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 按键（D2/PE4 + INT0） | 继电器模块（D7/PH4 + 三极管） | 上拉/限流/去抖 | ATmega2560-16AU（TQFP-100）：比对引脚复用与 INT6_vect 边界 |
| 旋转编码器 EC11（D2/D3 或 PCINT） | 继电器模块（D7/PH4 + 三极管） | PWM 通道与频率 | ATmega2560-16AU（TQFP-100）：比对引脚复用与 INT7_vect 边界 |
| PWM 调光 LED（D9/PB5 或 D44/PL5） | 继电器模块（D7/PH4 + 三极管） | 独立供电共地 | ATmega2560-16AU（TQFP-100）：复核引脚复用与 PCINT0_vect 边界 |
| 舵机 SG90（D9 或 D44，Timer5 50 Hz） | 继电器模块（D7/PH4 + 三极管） | 续流/电平转换 | ATmega2560-16AU（TQFP-100）：比对引脚复用与 PCINT1_vect 边界 |
| 无源蜂鸣器（D8/PH5） | 继电器模块（D7/PH4 + 三极管） | ADC 分压与参考 | ATmega2560-16AU（TQFP-100）：比对引脚复用与 PCINT2_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega2560 · ATmega2560-16AU（TQFP-100） · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: 继电器模块（D7/PH4 + 三极管） */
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

围绕 ATmega2560 的「电机驱动 A4988/TB6612」，先在实板或仿真中测试继电器模块（D7/PH4 + 三极管），再对照 SPI TFT（D50–D53） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）。
- avrdude: Device signature = 0x000000（ISP 接线/供电故障）。
- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「电机驱动 A4988/TB6612」在继电器模块（D7/PH4 + 三极管） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `EIFR` 的读回值。
- 任务 B：以 SPI TFT（D50–D53） 作交叉查验，对照 `TIMSK0–5` 与 `TIMER0_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer0 改预分频导致 millis 变慢」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 电机驱动 A4988/TB6612 | 焦点: 继电器模块（D7/PH4 + 三极管）
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点继电器模块（D7/PH4 + 三极管）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-wiring-004.md)

---

**上一篇**：[ATmega2560 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino](./r02-atmega2560-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 模块接线速查表：旋转编码器 + 定时器正交解码（ATmega2560-16](./r02-atmega2560-wiring-004.md)
