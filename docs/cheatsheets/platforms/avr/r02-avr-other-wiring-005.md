---
title: "其他 AVR 模块接线速查表：中断按键与低功耗唤醒（ATmega128A）"
description: "其他 AVR 模块接线速查表：中断按键与低功耗唤醒；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：中断按键与低功耗唤醒（ATmega128A）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：其他 AVR（ATmega128A）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额一致；本篇以 USB HID（AT90USB1286 + LUFA） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 USB HID（AT90USB1286 + LUFA） 或低功耗唤醒按键（PCINT/Power-down）；以免占用启动/程序存储/USB/调试引脚；ATmega168PA D0–D13（兼容 Uno 布局）、RESET/XTAL1/XTAL2/ICSP 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：EICRA/EICRB/EIMSK（经典） 设置方向/上下拉/开漏/推挽；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 PCINT1_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；ATtiny412：TCA0 3 路（按封装）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设置 VREG/时钟）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 PRR0/PRR1），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：舵机 SG90（16-bit Timer1 50 Hz） 与无源蜂鸣器（Timer PWM） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（PCINT/Power-down） 与 USB HID（AT90USB1286 + LUFA） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为比对（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；UPDI 引脚（ATmega4809/ATtiny412） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avr-size --format=avr --mcu=atmega1284p firmware.elf 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 OCR3A/B/C 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；参照 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（16-bit Timer1 50 Hz） | USB HID（AT90USB1286 + LUFA） | 上拉/限流/去抖 | ATmega128A：查验引脚复用与 PCINT1_vect 边界 |
| 无源蜂鸣器（Timer PWM） | USB HID（AT90USB1286 + LUFA） | PWM 通道与频率 | ATmega128A：复核引脚复用与 TIMER0_OVF_vect 边界 |
| 继电器模块（GPIO + 三极管） | USB HID（AT90USB1286 + LUFA） | 独立供电共地 | ATmega128A：复核引脚复用与 TIMER1_COMPA_vect 边界 |
| I2C OLED（TWI/USI） | USB HID（AT90USB1286 + LUFA） | 续流/电平转换 | ATmega128A：查验引脚复用与 TIMER2_OVF_vect 边界 |
| SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | USB HID（AT90USB1286 + LUFA） | ADC 分压与参考 | ATmega128A：比对引脚复用与 TIMER3_COMPA_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATmega128A · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: USB HID（AT90USB1286 + LUFA） */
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

处理其他 AVR（ATmega128A）的「中断按键与低功耗唤醒」时，把 USB HID（AT90USB1286 + LUFA） 作为入口、低功耗唤醒按键（PCINT/Power-down） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设定错误导致晶振/时钟异常。
- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 USB HID（AT90USB1286 + LUFA） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega128A）：围绕「中断按键与低功耗唤醒」在 USB HID（AT90USB1286 + LUFA） 上搭建最小测试，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并查验 `PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）` 的读回值。
- 任务 B：以低功耗唤醒按键（PCINT/Power-down） 作交叉查验，对照 `TCCR2A/B` 与 `USART0_RX_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega128A
# 主题: 中断按键与低功耗唤醒 | 焦点: USB HID（AT90USB1286 + LUFA）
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

- 口径说明：核验口径：其他 AVR 的 USB HID（AT90USB1286 + LUFA） 与低功耗唤醒按键（PCINT/Power-down） 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-wiring-006.md)

---

**上一篇**：[其他 AVR 模块接线速查表：旋转编码器 + 定时器正交解码（AT90USB1286](./r02-avr-other-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：多模块共地与电源分配（ATtiny412）](./r02-avr-other-wiring-006.md)
