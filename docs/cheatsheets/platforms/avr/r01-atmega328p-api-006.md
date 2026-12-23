---
title: "ATmega328P API 对照速查表：Wire/OneWire/SPI 库（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P API 对照速查表：Wire/OneWire/SPI 库；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega328P API 对照速查表：Wire/OneWire/SPI 库（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Wire/OneWire/SPI 库**：Arduino AVR：`Arduino: Wire/SPI/OneWire/DallasTemperature 等库`；AVR 寄存器/avr-libc：`库底层调用 TWI/SPI 寄存器/引脚；源码可读`；差异/注意：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查。
2. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc 写法：寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；迁移边界：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；注意初始化顺序/时钟与错误返回。
3. **模拟比较器**：Arduino AVR → Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc → 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；关键差异：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；封装时保留统一错误码与超时。
4. **SPI 收发**：Arduino AVR：`Arduino: SPI.begin(); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)`；AVR 寄存器/avr-libc：`寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR`；差异/注意：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚。
5. **UART 初始化/发送** — Arduino AVR 写法：Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write；AVR 寄存器/avr-libc 写法：寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0；迁移边界：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial；注意初始化顺序/时钟与错误返回。
6. **I2C 主机读写**：Arduino AVR → Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n)；AVR 寄存器/avr-libc → 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据；关键差异：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意；封装时保留统一错误码与超时。
7. **PCINT 引脚变化中断**：Arduino AVR：`Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚`；AVR 寄存器/avr-libc：`寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)`；差异/注意：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU。
8. **模拟读取 ADC** — Arduino AVR 写法：Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL)；AVR 寄存器/avr-libc 写法：寄存器: ADMUX = (1<<REFS0) | channel; ADCSRA |= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC;；迁移边界：10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz；注意初始化顺序/时钟与错误返回。
9. **外部中断**：Arduino AVR → Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);；AVR 寄存器/avr-libc → 寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }；关键差异：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile；封装时保留统一错误码与超时。
10. **定时器输出比较/PWM**：Arduino AVR：`Arduino: analogWrite(pin, value)；Servo/Tone 库`；AVR 寄存器/avr-libc：`寄存器: TCCR0A/B、OCR0A/B、TCCR1A/B、ICR1、OCR1A/B、TCCR2A/B`；差异/注意：Timer0 被 millis/Serial 占用；改频率影响 delay；引脚 PWM 映射查 UNO 引脚图。
11. **GPIO 输入/上拉** — Arduino AVR 写法：Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；AVR 寄存器/avr-libc 写法：寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))；迁移边界：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC；注意初始化顺序/时钟与错误返回。
12. **延时/毫秒计时**：Arduino AVR → Arduino: delay(ms); delayMicroseconds(us); millis; micros；AVR 寄存器/avr-libc → 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis；关键差异：Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| Wire/OneWire/SPI 库 | Arduino: Wire/SPI/OneWire/DallasTemperature 等库 | 库底层调用 TWI/SPI 寄存器/引脚；源码可读 | 库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查 |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 模拟比较器 | Arduino: 无标准 API，直接寄存器 | 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect) | 比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒 |
| SPI 收发 | Arduino: SPI.begin; SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data) | 寄存器: SPCR = (1<<SPE)\|(1<<MSTR)\|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR | UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚 |
| UART 初始化/发送 | Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write | 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)\|(1<<RXEN0); UCSR0C = (1<<UCSZ01)\|(1<<UCSZ00); UDR0 = data；等 UDRE0 | 波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial |
| I2C 主机读写 | Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n) | 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)\|(1<<TWEN)\|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据 | TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Wire/OneWire/SPI 库；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「Wire/OneWire/SPI 库」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P-AU (Arduino Nano) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查。
- 边界条件：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Wire/OneWire/SPI 库」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Wire/OneWire/SPI 库」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-atmega328p-api-003](./r01-atmega328p-api-003.md)

---

**上一篇**：[ATmega328P API 对照速查表：GPIO 方向/输出（ATmega328P-PU (A](./r01-atmega328p-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P API 对照速查表：休眠/省电（Pro Mini 3.3V/5V · R0](./r01-atmega328p-api-007.md)
