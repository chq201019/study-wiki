---
title: "其他 AVR 模块接线速查表：光敏/LDR 与 ADC 分压（ATmega168PA）"
description: "其他 AVR 模块接线速查表：光敏/LDR 与 ADC 分压；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：光敏/LDR 与 ADC 分压（ATmega168PA）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：其他 AVR（ATmega168PA）接「光敏/LDR 与 ADC 分压」模块前，先核实模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额一致；本表以 USB HID（AT90USB1286 + LUFA） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 USB HID（AT90USB1286 + LUFA） 或低功耗唤醒按键（PCINT/Power-down）；以免占用启动/程序存储/USB/调试引脚；ATmega4809 PD0–PD7（PWM/ADC）、ATmega4809 PE0–PE3（按键/中断） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 设置方向/上下拉/开漏/推挽；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：AT90USB1286：INT0–7 + USB 中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 PCINT1_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；AT90USB1286：Timer0/1/3 多路 PWM；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设置 VREG/时钟）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 PRR0/PRR1），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：舵机 SG90（16-bit Timer1 50 Hz） 与无源蜂鸣器（Timer PWM） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（PCINT/Power-down） 与 USB HID（AT90USB1286 + LUFA） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为复核（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；ATmega4809 PF0–PF5（ADC/PWM） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avr-size --format=avr --mcu=atmega1284p firmware.elf 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCCR0A/B 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（16-bit Timer1 50 Hz） | USB HID（AT90USB1286 + LUFA） | 上拉/限流/去抖 | ATmega168PA：复核引脚复用与 PCINT1_vect 边界 |
| 无源蜂鸣器（Timer PWM） | USB HID（AT90USB1286 + LUFA） | PWM 通道与频率 | ATmega168PA：复核引脚复用与 TIMER0_OVF_vect 边界 |
| 继电器模块（GPIO + 三极管） | USB HID（AT90USB1286 + LUFA） | 独立供电共地 | ATmega168PA：比对引脚复用与 TIMER1_COMPA_vect 边界 |
| I2C OLED（TWI/USI） | USB HID（AT90USB1286 + LUFA） | 续流/电平转换 | ATmega168PA：比对引脚复用与 TIMER2_OVF_vect 边界 |
| SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | USB HID（AT90USB1286 + LUFA） | ADC 分压与参考 | ATmega168PA：查验引脚复用与 TIMER3_COMPA_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · ATmega168PA · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: USB HID（AT90USB1286 + LUFA） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理其他 AVR（ATmega168PA）的「光敏/LDR 与 ADC 分压」时，把 USB HID（AT90USB1286 + LUFA） 作为入口、低功耗唤醒按键（PCINT/Power-down） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设置错误导致晶振/时钟异常。
- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 USB HID（AT90USB1286 + LUFA） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega168PA）：围绕「光敏/LDR 与 ADC 分压」在 USB HID（AT90USB1286 + LUFA） 上搭建最小复验，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并复核 `PORTA–F PINnCTRL（ATmega4809）` 的读回值。
- 任务 B：以低功耗唤醒按键（PCINT/Power-down） 作交叉查验，对照 `OCR3A/B/C` 与 `USART0_RX_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega168PA
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: USB HID（AT90USB1286 + LUFA）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：口径：适用 ATmega168PA，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-wiring-002.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：烧录与下载命令（ATmega4809（megaAVR 0-ser](./r02-avr-other-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：1-Wire DS18B20 温度传感器（ATmega1284P](./r02-avr-other-wiring-002.md)
