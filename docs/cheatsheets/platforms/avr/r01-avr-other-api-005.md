---
title: "其他 AVR API 对照速查表：睡眠模式（AT90USB1286）"
description: "其他 AVR API 对照速查表：睡眠模式；适用 AT90USB1286 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK API 参考与例程（2026-12 核验）"
---

# 其他 AVR API 对照速查表：睡眠模式（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表型号：AT90USB1286）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **睡眠模式**：Arduino AVR：`Arduino: 低功耗库/手动 SMCR + sleep_cpu()`；AVR 寄存器/avr-libc：`寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu(); / 配 BOD 关闭省电`；差异/注意：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源。
2. **PWM 输出** — Arduino AVR 写法：Arduino: analogWrite(pin, value); 或手动 Timer 寄存器；AVR 寄存器/avr-libc 写法：寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty；迁移边界：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay；注意初始化顺序/时钟与错误返回。
3. **外部中断**：Arduino AVR → Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);；AVR 寄存器/avr-libc → 寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }；关键差异：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile；封装时保留统一错误码与超时。
4. **定时器 PWM（舵机）**：Arduino AVR：`Arduino: Servo 库（Timer1）；或 LED 库`；AVR 寄存器/avr-libc：`寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us`；差异/注意：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意。
5. **GPIO 输入/上拉** — Arduino AVR 写法：Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；AVR 寄存器/avr-libc 写法：寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))；迁移边界：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC；注意初始化顺序/时钟与错误返回。
6. **模拟读取 ADC**：Arduino AVR → Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL)；AVR 寄存器/avr-libc → 寄存器: ADMUX = (1<<REFS0) | channel; ADCSRA |= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC;；关键差异：10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz；封装时保留统一错误码与超时。
7. **PCINT 引脚变化中断**：Arduino AVR：`Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚`；AVR 寄存器/avr-libc：`寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)`；差异/注意：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU。
8. **GPIO 方向/输出** — Arduino AVR 写法：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；AVR 寄存器/avr-libc 写法：寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)；迁移边界：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5；注意初始化顺序/时钟与错误返回。
9. **I2C 主机读写**：Arduino AVR → Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n)；AVR 寄存器/avr-libc → 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据；关键差异：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意；封装时保留统一错误码与超时。
10. **EEPROM 读写**：Arduino AVR：`Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)`；AVR 寄存器/avr-libc：`寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)`；差异/注意：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
11. **看门狗** — Arduino AVR 写法：Arduino: 看门狗库（wdt_enable(WDTO_2S)）；AVR 寄存器/avr-libc 写法：寄存器: WDTCSR 写时序（WDCE/WDE）| (1<<WDE) | (1<<WDP2..0); wdt_reset: WDTCSR |= (1<<WDIE) 等；迁移边界：修改预分频需 4 周期内 WDCE|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位；注意初始化顺序/时钟与错误返回。
12. **Wire/OneWire/SPI 库**：Arduino AVR → Arduino: Wire/SPI/OneWire/DallasTemperature 等库；AVR 寄存器/avr-libc → 库底层调用 TWI/SPI 寄存器/引脚；源码可读；关键差异：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| 睡眠模式 | Arduino: 低功耗库/手动 SMCR + sleep_cpu | 寄存器: SMCR = (1<<SM1)\|(1<<SE); sleep_cpu; / 配 BOD 关闭省电 | Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源 |
| PWM 输出 | Arduino: analogWrite(pin, value); 或手动 Timer 寄存器 | 寄存器: TCCR0A = (1<<WGM00)\|(1<<WGM01)\|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty | Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING); | 寄存器: EICRA \|= (1<<ISC01)\|(1<<ISC00); EIMSK \|= (1<<INT0); ISR(INT0_vect) { ... } | UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile |
| 定时器 PWM（舵机） | Arduino: Servo 库（Timer1）；或 LED 库 | 寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us | Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意 |
| GPIO 输入/上拉 | Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin) | 寄存器: DDRB &= ~(1<<DDB5); PORTB \|= (1<<PB5); (PINB & (1<<PB5)) | AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC |
| 模拟读取 ADC | Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL) | 寄存器: ADMUX = (1<<REFS0) \| channel; ADCSRA \|= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC; | 10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：睡眠模式；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：其他 AVR 的「睡眠模式」往往牵涉时钟、复用与电平三处约束，AT90USB1286 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源。
- 边界条件：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「睡眠模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「睡眠模式」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-avr-other-api-006](./r01-avr-other-api-006.md)

---

**上一篇**：[其他 AVR API 对照速查表：I2C 主机读写（ATmega32A）](./r01-avr-other-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：SPI 收发（ATmega16/32）](./r01-avr-other-api-006.md)
