---
title: "ATmega328P API 对照速查表：休眠/省电（Pro Mini 3.3V/5V）"
description: "ATmega328P API 对照速查表：休眠/省电；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega328P API 对照速查表：休眠/省电（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **休眠/省电**：Arduino AVR：`Arduino: LowPower 库 / sleep_cpu() + 禁用 ADC/外设`；AVR 寄存器/avr-libc：`寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1`；差异/注意：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
2. **外部中断** — Arduino AVR 写法：Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);；AVR 寄存器/avr-libc 写法：寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }；迁移边界：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile；注意初始化顺序/时钟与错误返回。
3. **SPI 收发**：Arduino AVR → Arduino: SPI.begin; SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)；AVR 寄存器/avr-libc → 寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR；关键差异：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚；封装时保留统一错误码与超时。
4. **看门狗**：Arduino AVR：`Arduino: 看门狗库（wdt_enable(WDTO_2S)）`；AVR 寄存器/avr-libc：`寄存器: WDTCSR 写时序（WDCE/WDE）| (1<<WDE) | (1<<WDP2..0); wdt_reset(): WDTCSR |= (1<<WDIE) 等`；差异/注意：修改预分频需 4 周期内 WDCE|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位。
5. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read/write/update；AVR 寄存器/avr-libc 写法：寄存器: EEAR/EEDR/EECR（EEMPE/EEPE）；等待 EEPE；迁移边界：写周期约 3.3ms；寿命 10 万次；掉电保护；AVR libc eeprom_read/write；注意初始化顺序/时钟与错误返回。
6. **EEPROM 读写**：Arduino AVR → Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc → 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；关键差异：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；封装时保留统一错误码与超时。
7. **定时器输出比较/PWM**：Arduino AVR：`Arduino: analogWrite(pin, value)；Servo/Tone 库`；AVR 寄存器/avr-libc：`寄存器: TCCR0A/B、OCR0A/B、TCCR1A/B、ICR1、OCR1A/B、TCCR2A/B`；差异/注意：Timer0 被 millis/Serial 占用；改频率影响 delay；引脚 PWM 映射查 UNO 引脚图。
8. **模拟比较器** — Arduino AVR 写法：Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc 写法：寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；迁移边界：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；注意初始化顺序/时钟与错误返回。
9. **定时器 PWM（舵机）**：Arduino AVR → Arduino: Servo 库（Timer1）；或 LED 库；AVR 寄存器/avr-libc → 寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us；关键差异：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意；封装时保留统一错误码与超时。
10. **定时器中断**：Arduino AVR：`Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect)`；AVR 寄存器/avr-libc：`寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 |= (1<<OCIE1A); ISR(TIMER1_COMPA_vect)`；差异/注意：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名。
11. **GPIO 输入/上拉** — Arduino AVR 写法：Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；AVR 寄存器/avr-libc 写法：寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))；迁移边界：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC；注意初始化顺序/时钟与错误返回。
12. **PCINT 引脚变化中断**：Arduino AVR → Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc → 寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；关键差异：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| 休眠/省电 | Arduino: LowPower 库 / sleep_cpu + 禁用 ADC/外设 | 寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1 | 关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电 |
| 外部中断 | Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING); | 寄存器: EICRA \|= (1<<ISC01)\|(1<<ISC00); EIMSK \|= (1<<INT0); ISR(INT0_vect) { ... } | UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile |
| SPI 收发 | Arduino: SPI.begin; SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data) | 寄存器: SPCR = (1<<SPE)\|(1<<MSTR)\|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR | UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚 |
| 看门狗 | Arduino: 看门狗库（wdt_enable(WDTO_2S)） | 寄存器: WDTCSR 写时序（WDCE/WDE）\| (1<<WDE) \| (1<<WDP2..0); wdt_reset: WDTCSR \|= (1<<WDIE) 等 | 修改预分频需 4 周期内 WDCE\|WDE；可配中断/复位；低功耗下可唤醒；烧录可能复位 |
| EEPROM 读写 | Arduino: EEPROM.read/write/update | 寄存器: EEAR/EEDR/EECR（EEMPE/EEPE）；等待 EEPE | 写周期约 3.3ms；寿命 10 万次；掉电保护；AVR libc eeprom_read/write |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |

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
    // 备注：休眠/省电；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATmega328P 的「休眠/省电」问题时，先对照本表确认 Pro Mini 3.3V/5V 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
- 边界条件：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「休眠/省电」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「休眠/省电」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-atmega328p-api-005](./r01-atmega328p-api-005.md)

---

**上一篇**：[ATmega328P API 对照速查表：Wire/OneWire/SPI 库（ATmega32](./r01-atmega328p-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SP](./r01-atmega328p-error-001.md)
