---
title: "ATmega2560 API 对照速查表：PWM 输出（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 API 对照速查表：PWM 输出；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560 (Arduino Mega 2560 R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega2560 API 对照速查表：PWM 输出（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 输出**：Arduino AVR：`Arduino: analogWrite(pin, value); 或手动 Timer 寄存器`；AVR 寄存器/avr-libc：`寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty`；差异/注意：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay。
2. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc 写法：寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；迁移边界：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；注意初始化顺序/时钟与错误返回。
3. **延时/毫秒计时**：Arduino AVR → Arduino: delay(ms); delayMicroseconds(us); millis; micros；AVR 寄存器/avr-libc → 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis；关键差异：Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠；封装时保留统一错误码与超时。
4. **定时器 PWM（舵机）**：Arduino AVR：`Arduino: Servo 库（Timer1）；或 LED 库`；AVR 寄存器/avr-libc：`寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us`；差异/注意：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意。
5. **Wire/OneWire/SPI 库** — Arduino AVR 写法：Arduino: Wire/SPI/OneWire/DallasTemperature 等库；AVR 寄存器/avr-libc 写法：库底层调用 TWI/SPI 寄存器/引脚；源码可读；迁移边界：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查；注意初始化顺序/时钟与错误返回。
6. **UART 初始化/发送**：Arduino AVR → Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write；AVR 寄存器/avr-libc → 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0；关键差异：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial；封装时保留统一错误码与超时。
7. **看门狗**：Arduino AVR：`Arduino: 看门狗库（wdt_enable(WDTO_2S)）`；AVR 寄存器/avr-libc：`寄存器: WDTCSR 写时序（WDCE/WDE）| (1<<WDE) | (1<<WDP2..0); wdt_reset(): WDTCSR |= (1<<WDIE) 等`；差异/注意：修改预分频需 4 周期内 WDCE|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位。
8. **睡眠模式** — Arduino AVR 写法：Arduino: 低功耗库/手动 SMCR + sleep_cpu；AVR 寄存器/avr-libc 写法：寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu; / 配 BOD 关闭省电；迁移边界：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源；注意初始化顺序/时钟与错误返回。
9. **模拟比较器**：Arduino AVR → Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc → 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；关键差异：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；封装时保留统一错误码与超时。
10. **GPIO 方向/输出**：Arduino AVR：`Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)`；AVR 寄存器/avr-libc：`寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)`；差异/注意：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5。
11. **外部中断** — Arduino AVR 写法：Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);；AVR 寄存器/avr-libc 写法：寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }；迁移边界：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile；注意初始化顺序/时钟与错误返回。
12. **PCINT 引脚变化中断**：Arduino AVR → Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc → 寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；关键差异：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| PWM 输出 | Arduino: analogWrite(pin, value); 或手动 Timer 寄存器 | 寄存器: TCCR0A = (1<<WGM00)\|(1<<WGM01)\|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty | Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 延时/毫秒计时 | Arduino: delay(ms); delayMicroseconds(us); millis; micros | 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis | Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠 |
| 定时器 PWM（舵机） | Arduino: Servo 库（Timer1）；或 LED 库 | 寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us | Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意 |
| Wire/OneWire/SPI 库 | Arduino: Wire/SPI/OneWire/DallasTemperature 等库 | 库底层调用 TWI/SPI 寄存器/引脚；源码可读 | 库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查 |
| UART 初始化/发送 | Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write | 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)\|(1<<RXEN0); UCSR0C = (1<<UCSZ01)\|(1<<UCSZ00); UDR0 = data；等 UDRE0 | 波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial |

## 命令 / 代码片段

```c
/* ATmega2560 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：PWM 输出；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega2560 的「PWM 输出」往往牵涉时钟、复用与电平三处约束，ATmega2560 (Arduino Mega 2560 R3) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay。
- 边界条件：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「PWM 输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega2560 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-atmega2560-api-003](./r01-atmega2560-api-003.md)

---

**上一篇**：[ATmega328P 模块接线速查表：HX711 称重（ATmega328PB](./r01-atmega328p-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 API 对照速查表：外部中断（ATmega2560-16AU ·](./r01-atmega2560-api-002.md)
