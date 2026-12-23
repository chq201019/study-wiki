---
title: "ATtiny API 对照速查表：Arduino 核心 vs 裸机（ATtiny85）"
description: "ATtiny API 对照速查表：Arduino 核心 vs 裸机；适用 ATtiny85 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATtiny API 对照速查表：Arduino 核心 vs 裸机（ATtiny85）

> **适用型号/版本**：ATtiny（代表型号：ATtiny85）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino 核心 vs 裸机**：Arduino AVR：`Arduino: setup()/loop()、pinMode/delay/Serial`；AVR 寄存器/avr-libc：`裸机: main() + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc`；差异/注意：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置。
2. **UART 初始化/发送** — Arduino AVR 写法：Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write；AVR 寄存器/avr-libc 写法：寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0；迁移边界：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial；注意初始化顺序/时钟与错误返回。
3. **延时/毫秒计时**：Arduino AVR → Arduino: delay(ms); delayMicroseconds(us); millis; micros；AVR 寄存器/avr-libc → 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis；关键差异：Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠；封装时保留统一错误码与超时。
4. **EEPROM 读写**：Arduino AVR：`Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)`；AVR 寄存器/avr-libc：`寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)`；差异/注意：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
5. **模拟读取 ADC** — Arduino AVR 写法：Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL)；AVR 寄存器/avr-libc 写法：寄存器: ADMUX = (1<<REFS0) | channel; ADCSRA |= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC;；迁移边界：10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz；注意初始化顺序/时钟与错误返回。
6. **休眠/省电**：Arduino AVR → Arduino: LowPower 库 / sleep_cpu + 禁用 ADC/外设；AVR 寄存器/avr-libc → 寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1；关键差异：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电；封装时保留统一错误码与超时。
7. **GPIO 输入/上拉**：Arduino AVR：`Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；AVR 寄存器/avr-libc：`寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))`；差异/注意：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC。
8. **PWM 输出** — Arduino AVR 写法：Arduino: analogWrite(pin, value); 或手动 Timer 寄存器；AVR 寄存器/avr-libc 写法：寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty；迁移边界：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay；注意初始化顺序/时钟与错误返回。
9. **定时器中断**：Arduino AVR → Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect)；AVR 寄存器/avr-libc → 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 |= (1<<OCIE1A); ISR(TIMER1_COMPA_vect)；关键差异：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名；封装时保留统一错误码与超时。
10. **I2C 主机读写**：Arduino AVR：`Arduino: Wire.begin(); Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission(); Wire.requestFrom(addr, n)`；AVR 寄存器/avr-libc：`寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据`；差异/注意：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意。
11. **PCINT 引脚变化中断** — Arduino AVR 写法：Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc 写法：寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；迁移边界：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；注意初始化顺序/时钟与错误返回。
12. **睡眠模式**：Arduino AVR → Arduino: 低功耗库/手动 SMCR + sleep_cpu；AVR 寄存器/avr-libc → 寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu; / 配 BOD 关闭省电；关键差异：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| Arduino 核心 vs 裸机 | Arduino: setup/loop、pinMode/delay/Serial | 裸机: main + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc | Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置 |
| UART 初始化/发送 | Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write | 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)\|(1<<RXEN0); UCSR0C = (1<<UCSZ01)\|(1<<UCSZ00); UDR0 = data；等 UDRE0 | 波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial |
| 延时/毫秒计时 | Arduino: delay(ms); delayMicroseconds(us); millis; micros | 寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis | Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠 |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 模拟读取 ADC | Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL) | 寄存器: ADMUX = (1<<REFS0) \| channel; ADCSRA \|= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC; | 10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz |
| 休眠/省电 | Arduino: LowPower 库 / sleep_cpu + 禁用 ADC/外设 | 寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1 | 关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Arduino 核心 vs 裸机；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATtiny 项目评审时，可按「Arduino 核心 vs 裸机」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATtiny85 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置。
- 边界条件：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Arduino 核心 vs 裸机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino 核心 vs 裸机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-attiny-api-002](./r01-attiny-api-002.md)

---

**上一篇**：[ATmega2560 模块接线速查表：ESP8266 ESP-01（AT）（ATmega2560](./r01-atmega2560-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny API 对照速查表：Wire/OneWire/SPI 库（ATtiny84 · R](./r01-attiny-api-002.md)
