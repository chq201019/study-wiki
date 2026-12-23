---
title: "ATmega32U4 API 对照速查表：GPIO 方向/输出（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 API 对照速查表：GPIO 方向/输出；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4 (Arduino Leonardo) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega32U4 API 对照速查表：GPIO 方向/输出（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 方向/输出**：Arduino AVR：`Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)`；AVR 寄存器/avr-libc：`寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)`；差异/注意：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5。
2. **GPIO 输入/上拉** — Arduino AVR 写法：Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；AVR 寄存器/avr-libc 写法：寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))；迁移边界：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC；注意初始化顺序/时钟与错误返回。
3. **EEPROM 读写**：Arduino AVR → Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc → 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；关键差异：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；封装时保留统一错误码与超时。
4. **外部中断**：Arduino AVR：`Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);`；AVR 寄存器/avr-libc：`寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }`；差异/注意：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile。
5. **模拟比较器** — Arduino AVR 写法：Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc 写法：寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；迁移边界：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；注意初始化顺序/时钟与错误返回。
6. **睡眠模式**：Arduino AVR → Arduino: 低功耗库/手动 SMCR + sleep_cpu；AVR 寄存器/avr-libc → 寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu; / 配 BOD 关闭省电；关键差异：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源；封装时保留统一错误码与超时。
7. **Arduino 核心 vs 裸机**：Arduino AVR：`Arduino: setup()/loop()、pinMode/delay/Serial`；AVR 寄存器/avr-libc：`裸机: main() + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc`；差异/注意：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置。
8. **定时器 PWM（舵机）** — Arduino AVR 写法：Arduino: Servo 库（Timer1）；或 LED 库；AVR 寄存器/avr-libc 写法：寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us；迁移边界：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意；注意初始化顺序/时钟与错误返回。
9. **SPI 收发**：Arduino AVR → Arduino: SPI.begin; SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；AVR 寄存器/avr-libc → 寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR；关键差异：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚；封装时保留统一错误码与超时。
10. **模拟读取 ADC**：Arduino AVR：`Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL)`；AVR 寄存器/avr-libc：`寄存器: ADMUX = (1<<REFS0) | channel; ADCSRA |= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC;`；差异/注意：10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz。
11. **PCINT 引脚变化中断** — Arduino AVR 写法：Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc 写法：寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；迁移边界：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；注意初始化顺序/时钟与错误返回。
12. **PWM 输出**：Arduino AVR → Arduino: analogWrite(pin, value); 或手动 Timer 寄存器；AVR 寄存器/avr-libc → 寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty；关键差异：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 方向/输出 | Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 寄存器: DDRB \|= (1<<DDB5); PORTB \|= (1<<PB5) | Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5 |
| GPIO 输入/上拉 | Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin) | 寄存器: DDRB &= ~(1<<DDB5); PORTB \|= (1<<PB5); (PINB & (1<<PB5)) | AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING); | 寄存器: EICRA \|= (1<<ISC01)\|(1<<ISC00); EIMSK \|= (1<<INT0); ISR(INT0_vect) { ... } | UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile |
| 模拟比较器 | Arduino: 无标准 API，直接寄存器 | 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect) | 比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒 |
| 睡眠模式 | Arduino: 低功耗库/手动 SMCR + sleep_cpu | 寄存器: SMCR = (1<<SM1)\|(1<<SE); sleep_cpu; / 配 BOD 关闭省电 | Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源 |

## 命令 / 代码片段

```c
/* ATmega32U4 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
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

本表用于 ATmega32U4 的「GPIO 方向/输出」核对：先确认供电/共地与 ATmega32U4 (Arduino Leonardo) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5。
- 边界条件：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 方向/输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 方向/输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-atmega32u4-api-004](./r01-atmega32u4-api-004.md)

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 API 对照速查表：模拟读取 ADC（Arduino Micro · R0](./r01-atmega32u4-api-002.md)
