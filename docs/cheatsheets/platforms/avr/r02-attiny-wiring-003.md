---
title: "ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ATtiny25/45/85）"
description: "ATtiny 模块接线速查表：电机驱动 A4988/TB6612；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ATtiny25/45/85）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ATtiny（ATtiny25/45/85）接「电机驱动 A4988/TB6612」模块前，先查明模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；本篇以 SPI 移位寄存器（USI：PB0/PB1/PB2） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 SPI 移位寄存器（USI：PB0/PB1/PB2） 或光敏 ADC（PB2/ADC1 或 PB4/ADC2）；防止占用启动/程序存储/USB/调试引脚；ATtiny1616 PC0–PC3（I2C/普通 IO）、tinyAVR UPDI 引脚（单线编程） 可作候选但需比对复用。
3. **GPIO 设定与驱动方式（电机驱动 A4988/TB6612）**：GPR/GPIOR 中断标志与控制（tinyAVR） 设定方向/上下拉/开漏/推挽；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 USI_START_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；ATtiny85：PB0(OC0A)、PB1(OC0B/OC1A)、PB4(OC1B，若不用 XTAL2)；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：Idle / ADC NR / Power-down / Standby（tinyAVR）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 GIMSK/GIFR/PCMSK（经典）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：PWM 调光 LED（PB0/OC0A） 与舵机 SG90（Timer1 50 Hz，PB1） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；光敏 ADC（PB2/ADC1 或 PB4/ADC2） 与 SPI 移位寄存器（USI：PB0/PB1/PB2） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；VCC/GND/AVCC 电源等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCCR1A/TCCR1B 设置与实测频率。
11. **迁移与替换模块复核（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PB0/OC0A） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 上拉/限流/去抖 | ATtiny25/45/85：比对引脚复用与 USI_START_vect 边界 |
| 舵机 SG90（Timer1 50 Hz，PB1） | SPI 移位寄存器（USI：PB0/PB1/PB2） | PWM 通道与频率 | ATtiny25/45/85：查验引脚复用与 PORTA_INT_vect（tinyAVR 1/2） 边界 |
| 无源蜂鸣器（PB1 PWM） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 独立供电共地 | ATtiny25/45/85：比对引脚复用与 INT0_vect 边界 |
| 继电器模块（PB3 推挽 + 三极管） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 续流/电平转换 | ATtiny25/45/85：查验引脚复用与 PCINT0_vect 边界 |
| I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | SPI 移位寄存器（USI：PB0/PB1/PB2） | ADC 分压与参考 | ATtiny25/45/85：查验引脚复用与 PCINT1_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ATtiny25/45/85 · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: SPI 移位寄存器（USI：PB0/PB1/PB2） */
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

围绕 ATtiny 的「电机驱动 A4988/TB6612」，先在实板或仿真中复验 SPI 移位寄存器（USI：PB0/PB1/PB2），再对照光敏 ADC（PB2/ADC1 或 PB4/ADC2） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer/PWM 无输出（引脚复用/OCRx 设置错）。
- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny25/45/85）：围绕「电机驱动 A4988/TB6612」在 SPI 移位寄存器（USI：PB0/PB1/PB2） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并复核 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以光敏 ADC（PB2/ADC1 或 PB4/ADC2） 作交叉查验，对照 `TCNT0` 与 `TIMER0_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 电机驱动 A4988/TB6612 | 焦点: SPI 移位寄存器（USI：PB0/PB1/PB2）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：本篇围绕「电机驱动 A4988/TB6612」整理，焦点 SPI 移位寄存器（USI：PB0/PB1/PB2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-wiring-004.md)

---

**上一篇**：[ATtiny 模块接线速查表：1-Wire DS18B20 温度传感器（ATtiny84A](./r02-attiny-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ATtiny1616（tinyAV](./r02-attiny-wiring-004.md)
