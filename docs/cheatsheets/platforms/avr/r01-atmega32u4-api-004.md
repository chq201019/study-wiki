---
title: "ATmega32U4 API 对照速查表：定时器中断（ATmega32U4-AU）"
description: "ATmega32U4 API 对照速查表：定时器中断；适用 ATmega32U4-AU 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega32U4 API 对照速查表：定时器中断（ATmega32U4-AU）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4-AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4-AU（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器中断**：Arduino AVR：`Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect)`；AVR 寄存器/avr-libc：`寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 |= (1<<OCIE1A); ISR(TIMER1_COMPA_vect)`；差异/注意：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名。
2. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc 写法：寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；迁移边界：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；注意初始化顺序/时钟与错误返回。
3. **模拟读取 ADC**：Arduino AVR → Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL)；AVR 寄存器/avr-libc → 寄存器: ADMUX = (1<<REFS0) | channel; ADCSRA |= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC;；关键差异：10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz；封装时保留统一错误码与超时。
4. **看门狗**：Arduino AVR：`Arduino: 看门狗库（wdt_enable(WDTO_2S)）`；AVR 寄存器/avr-libc：`寄存器: WDTCSR 写时序（WDCE/WDE）| (1<<WDE) | (1<<WDP2..0); wdt_reset(): WDTCSR |= (1<<WDIE) 等`；差异/注意：修改预分频需 4 周期内 WDCE|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位。
5. **I2C 主机读写** — Arduino AVR 写法：Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n)；AVR 寄存器/avr-libc 写法：寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据；迁移边界：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意；注意初始化顺序/时钟与错误返回。
6. **睡眠模式**：Arduino AVR → Arduino: 低功耗库/手动 SMCR + sleep_cpu；AVR 寄存器/avr-libc → 寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu; / 配 BOD 关闭省电；关键差异：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源；封装时保留统一错误码与超时。
7. **PCINT 引脚变化中断**：Arduino AVR：`Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚`；AVR 寄存器/avr-libc：`寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)`；差异/注意：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU。
8. **模拟比较器** — Arduino AVR 写法：Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc 写法：寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；迁移边界：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；注意初始化顺序/时钟与错误返回。
9. **Wire/OneWire/SPI 库**：Arduino AVR → Arduino: Wire/SPI/OneWire/DallasTemperature 等库；AVR 寄存器/avr-libc → 库底层调用 TWI/SPI 寄存器/引脚；源码可读；关键差异：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查；封装时保留统一错误码与超时。
10. **Arduino 核心 vs 裸机**：Arduino AVR：`Arduino: setup()/loop()、pinMode/delay/Serial`；AVR 寄存器/avr-libc：`裸机: main() + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc`；差异/注意：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置。
11. **PWM 输出** — Arduino AVR 写法：Arduino: analogWrite(pin, value); 或手动 Timer 寄存器；AVR 寄存器/avr-libc 写法：寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty；迁移边界：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay；注意初始化顺序/时钟与错误返回。
12. **GPIO 方向/输出**：Arduino AVR → Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；AVR 寄存器/avr-libc → 寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)；关键差异：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| 定时器中断 | Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect) | 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 \|= (1<<OCIE1A); ISR(TIMER1_COMPA_vect) | Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名 |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 模拟读取 ADC | Arduino: analogRead(A0); analogReference(EXTERNAL/INTERNAL) | 寄存器: ADMUX = (1<<REFS0) \| channel; ADCSRA \|= (1<<ADSC); while(ADCSRA & (1<<ADSC)); value = ADC; | 10-bit ADC；参考电压 AVCC/AREF/内部 1.1V；ADCL 先读后 ADCH；首转换 25 周期；ADC 时钟 50–200kHz |
| 看门狗 | Arduino: 看门狗库（wdt_enable(WDTO_2S)） | 寄存器: WDTCSR 写时序（WDCE/WDE）\| (1<<WDE) \| (1<<WDP2..0); wdt_reset: WDTCSR \|= (1<<WDIE) 等 | 修改预分频需 4 周期内 WDCE\|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位 |
| I2C 主机读写 | Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n) | 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)\|(1<<TWEN)\|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据 | TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意 |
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
    // 备注：定时器中断；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega32U4 的「定时器中断」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega32U4-AU 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名。
- 边界条件：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「定时器中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-atmega32u4-api-003](./r01-atmega32u4-api-003.md)

---

**上一篇**：[ATmega32U4 API 对照速查表：休眠/省电（Pro Micro (ATmega32U4](./r01-atmega32u4-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 错误码速查表：I2C 设备扫描不到/通信失败（ATmega32U4 (Ar](./r01-atmega32u4-error-001.md)
