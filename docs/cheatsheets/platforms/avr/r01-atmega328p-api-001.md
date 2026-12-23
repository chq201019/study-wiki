---
title: "ATmega328P API 对照速查表：GPIO 方向/输出（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P API 对照速查表：GPIO 方向/输出；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega328P API 对照速查表：GPIO 方向/输出（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 方向/输出**：Arduino AVR：`Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)`；AVR 寄存器/avr-libc：`寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)`；差异/注意：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5。
2. **定时器 PWM（舵机）** — Arduino AVR 写法：Arduino: Servo 库（Timer1）；或 LED 库；AVR 寄存器/avr-libc 写法：寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us；迁移边界：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意；注意初始化顺序/时钟与错误返回。
3. **I2C 主机读写**：Arduino AVR → Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n)；AVR 寄存器/avr-libc → 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据；关键差异：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意；封装时保留统一错误码与超时。
4. **Wire/OneWire/SPI 库**：Arduino AVR：`Arduino: Wire/SPI/OneWire/DallasTemperature 等库`；AVR 寄存器/avr-libc：`库底层调用 TWI/SPI 寄存器/引脚；源码可读`；差异/注意：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查。
5. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read/write/update；AVR 寄存器/avr-libc 写法：寄存器: EEAR/EEDR/EECR（EEMPE/EEPE）；等待 EEPE；迁移边界：写周期约 3.3ms；寿命 10 万次；掉电保护；AVR libc eeprom_read/write；注意初始化顺序/时钟与错误返回。
6. **Arduino 核心 vs 裸机**：Arduino AVR → Arduino: setup/loop、pinMode/delay/Serial；AVR 寄存器/avr-libc → 裸机: main + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc；关键差异：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置；封装时保留统一错误码与超时。
7. **外部中断**：Arduino AVR：`Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);`；AVR 寄存器/avr-libc：`寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }`；差异/注意：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile。
8. **UART 初始化/发送** — Arduino AVR 写法：Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write；AVR 寄存器/avr-libc 写法：寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0；迁移边界：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial；注意初始化顺序/时钟与错误返回。
9. **延时/毫秒计时**：Arduino AVR → Arduino: delay(ms); delayMicroseconds(us); millis; micros；AVR 寄存器/avr-libc → 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis；关键差异：Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠；封装时保留统一错误码与超时。
10. **休眠/省电**：Arduino AVR：`Arduino: LowPower 库 / sleep_cpu() + 禁用 ADC/外设`；AVR 寄存器/avr-libc：`寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1`；差异/注意：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
11. **SPI 收发** — Arduino AVR 写法：Arduino: SPI.begin; SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；AVR 寄存器/avr-libc 写法：寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR；迁移边界：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚；注意初始化顺序/时钟与错误返回。
12. **PCINT 引脚变化中断**：Arduino AVR → Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc → 寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；关键差异：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 方向/输出 | Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 寄存器: DDRB \|= (1<<DDB5); PORTB \|= (1<<PB5) | Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5 |
| 定时器 PWM（舵机） | Arduino: Servo 库（Timer1）；或 LED 库 | 寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us | Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意 |
| I2C 主机读写 | Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n) | 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)\|(1<<TWEN)\|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据 | TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意 |
| Wire/OneWire/SPI 库 | Arduino: Wire/SPI/OneWire/DallasTemperature 等库 | 库底层调用 TWI/SPI 寄存器/引脚；源码可读 | 库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查 |
| EEPROM 读写 | Arduino: EEPROM.read/write/update | 寄存器: EEAR/EEDR/EECR（EEMPE/EEPE）；等待 EEPE | 写周期约 3.3ms；寿命 10 万次；掉电保护；AVR libc eeprom_read/write |
| Arduino 核心 vs 裸机 | Arduino: setup/loop、pinMode/delay/Serial | 裸机: main + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc | Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置 |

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
    // 备注：GPIO 方向/输出；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega328P 的「GPIO 方向/输出」往往牵涉时钟、复用与电平三处约束，ATmega328P-PU (Arduino UNO R3) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5。
- 边界条件：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 方向/输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 方向/输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-atmega328p-api-006](./r01-atmega328p-api-006.md)

---

**上一篇**：[ATmega32U4 模块接线速查表：ESP8266 ESP-01（AT）（ATmega32U4](./r01-atmega32u4-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P API 对照速查表：定时器输出比较/PWM（ATmega328P-AU (](./r01-atmega328p-api-002.md)
