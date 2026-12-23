---
title: "ATmega32U4 API 对照速查表：休眠/省电（Pro Micro (ATmega32U4)）"
description: "ATmega32U4 API 对照速查表：休眠/省电；适用 Pro Micro (ATmega32U4) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro (ATmega32U4) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 官方 SDK API 参考与例程（2026-12 核验）"
---

# ATmega32U4 API 对照速查表：休眠/省电（Pro Micro (ATmega32U4)）

> **适用型号/版本**：ATmega32U4（代表型号：Pro Micro (ATmega32U4)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Micro (ATmega32U4)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **休眠/省电**：Arduino AVR：`Arduino: LowPower 库 / sleep_cpu() + 禁用 ADC/外设`；AVR 寄存器/avr-libc：`寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1`；差异/注意：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
2. **UART 初始化/发送** — Arduino AVR 写法：Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write；AVR 寄存器/avr-libc 写法：寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0；迁移边界：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial；注意初始化顺序/时钟与错误返回。
3. **模拟比较器**：Arduino AVR → Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc → 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；关键差异：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；封装时保留统一错误码与超时。
4. **GPIO 输入/上拉**：Arduino AVR：`Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；AVR 寄存器/avr-libc：`寄存器: DDRB &= ~(1<<DDB5); PORTB |= (1<<PB5); (PINB & (1<<PB5))`；差异/注意：AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC。
5. **睡眠模式** — Arduino AVR 写法：Arduino: 低功耗库/手动 SMCR + sleep_cpu；AVR 寄存器/avr-libc 写法：寄存器: SMCR = (1<<SM1)|(1<<SE); sleep_cpu; / 配 BOD 关闭省电；迁移边界：Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源；注意初始化顺序/时钟与错误返回。
6. **定时器中断**：Arduino AVR → Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect)；AVR 寄存器/avr-libc → 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 |= (1<<OCIE1A); ISR(TIMER1_COMPA_vect)；关键差异：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名；封装时保留统一错误码与超时。
7. **PCINT 引脚变化中断**：Arduino AVR：`Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚`；AVR 寄存器/avr-libc：`寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)`；差异/注意：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU。
8. **PWM 输出** — Arduino AVR 写法：Arduino: analogWrite(pin, value); 或手动 Timer 寄存器；AVR 寄存器/avr-libc 写法：寄存器: TCCR0A = (1<<WGM00)|(1<<WGM01)|(1<<COM0A1); TCCR0B = (1<<CS01); OCR0A = duty；迁移边界：Arduino analogWrite 引脚仅特定 Timer 引脚（UNO D3/5/6/9/10/11）；改 Timer0 影响 millis/delay；注意初始化顺序/时钟与错误返回。
9. **Arduino 核心 vs 裸机**：Arduino AVR → Arduino: setup/loop、pinMode/delay/Serial；AVR 寄存器/avr-libc → 裸机: main + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc；关键差异：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置；封装时保留统一错误码与超时。
10. **SPI 收发**：Arduino AVR：`Arduino: SPI.begin(); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)`；AVR 寄存器/avr-libc：`寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR`；差异/注意：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚。
11. **外部中断** — Arduino AVR 写法：Arduino: attachInterrupt(digitalPinToInterrupt(2), isr, RISING);；AVR 寄存器/avr-libc 写法：寄存器: EICRA |= (1<<ISC01)|(1<<ISC00); EIMSK |= (1<<INT0); ISR(INT0_vect) { ... }；迁移边界：UNO 硬件外部中断仅 D2/D3；其他引脚用 PCINT（PCICR/PCMSK）；ISR 简短，变量 volatile；注意初始化顺序/时钟与错误返回。
12. **定时器 PWM（舵机）**：Arduino AVR → Arduino: Servo 库（Timer1）；或 LED 库；AVR 寄存器/avr-libc → 寄存器: TCCR1A/B；ICR1/OCR1A/OCR1B 50Hz 舵机脉宽 1000–2000us；关键差异：Servo 库占用 Timer1 影响 analogWrite D9/D10；舵机电源独立；信号 5V/3.3V 兼容注意；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| 休眠/省电 | Arduino: LowPower 库 / sleep_cpu + 禁用 ADC/外设 | 寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1 | 关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电 |
| UART 初始化/发送 | Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write | 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)\|(1<<RXEN0); UCSR0C = (1<<UCSZ01)\|(1<<UCSZ00); UDR0 = data；等 UDRE0 | 波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial |
| 模拟比较器 | Arduino: 无标准 API，直接寄存器 | 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect) | 比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒 |
| GPIO 输入/上拉 | Arduino: pinMode(pin, INPUT_PULLUP); digitalRead(pin) | 寄存器: DDRB &= ~(1<<DDB5); PORTB \|= (1<<PB5); (PINB & (1<<PB5)) | AVR 无独立上拉寄存器，PORTx 写 1 即上拉；作输入前确保 DDR=0；外部 5V 信号不能超 VCC |
| 睡眠模式 | Arduino: 低功耗库/手动 SMCR + sleep_cpu | 寄存器: SMCR = (1<<SM1)\|(1<<SE); sleep_cpu; / 配 BOD 关闭省电 | Power-down 最低功耗；唤醒源（外部中断/WDT/PCINT）需配置并清标志；调试前确认唤醒源 |
| 定时器中断 | Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect) | 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 \|= (1<<OCIE1A); ISR(TIMER1_COMPA_vect) | Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名 |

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
    // 备注：休眠/省电；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 Pro Micro (ATmega32U4) 上落实「休眠/省电」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
- 边界条件：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「休眠/省电」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「休眠/省电」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-atmega32u4-api-001](./r01-atmega32u4-api-001.md)

---

**上一篇**：[ATmega32U4 API 对照速查表：模拟读取 ADC（Arduino Micro · R0](./r01-atmega32u4-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 API 对照速查表：定时器中断（ATmega32U4-AU](./r01-atmega32u4-api-004.md)
