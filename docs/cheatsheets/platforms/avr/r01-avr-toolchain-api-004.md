---
title: "AVR 工具链/熔丝/ISP API 对照速查表：休眠/省电（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：休眠/省电；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 SDK API 参考与例程（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：休眠/省电（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：API 对照（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **休眠/省电**：Arduino AVR：`Arduino: LowPower 库 / sleep_cpu() + 禁用 ADC/外设`；AVR 寄存器/avr-libc：`寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1`；差异/注意：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
2. **EEPROM 读写** — Arduino AVR 写法：Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val)；AVR 寄存器/avr-libc 写法：寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR |= (1<<EEMPE); EECR |= (1<<EEPE)；迁移边界：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写；注意初始化顺序/时钟与错误返回。
3. **定时器中断**：Arduino AVR → Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect)；AVR 寄存器/avr-libc → 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 |= (1<<OCIE1A); ISR(TIMER1_COMPA_vect)；关键差异：Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名；封装时保留统一错误码与超时。
4. **UART 初始化/发送**：Arduino AVR：`Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available(); Serial.read(); Serial.write()`；AVR 寄存器/avr-libc：`寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)|(1<<RXEN0); UCSR0C = (1<<UCSZ01)|(1<<UCSZ00); UDR0 = data；等 UDRE0`；差异/注意：波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial。
5. **模拟比较器** — Arduino AVR 写法：Arduino: 无标准 API，直接寄存器；AVR 寄存器/avr-libc 写法：寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect)；迁移边界：比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒；注意初始化顺序/时钟与错误返回。
6. **GPIO 方向/输出**：Arduino AVR → Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；AVR 寄存器/avr-libc → 寄存器: DDRB |= (1<<DDB5); PORTB |= (1<<PB5)；关键差异：Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5；封装时保留统一错误码与超时。
7. **SPI 收发**：Arduino AVR：`Arduino: SPI.begin(); SPI.beginTransaction(SPISettings(freq, MSBFIRST, SPI_MODE0)); SPI.transfer(data)`；AVR 寄存器/avr-libc：`寄存器: SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0); SPSR; SPDR = data; while(!(SPSR & (1<<SPIF))); rx=SPDR`；差异/注意：UNO SPI D11-13；Mega D50-53；SS 引脚管理；从机模式/片选；ISP 共用引脚。
8. **Arduino 核心 vs 裸机** — Arduino AVR 写法：Arduino: setup/loop、pinMode/delay/Serial；AVR 寄存器/avr-libc 写法：裸机: main + 初始化时钟/外设 + while(1)；直接寄存器/avr-libc；迁移边界：Arduino 核心封装方便但占 Flash/增加开销；裸机省资源/可控时序；中断/启动文件需自行配置；注意初始化顺序/时钟与错误返回。
9. **I2C 主机读写**：Arduino AVR → Arduino: Wire.begin; Wire.beginTransmission(addr); Wire.write(reg); Wire.endTransmission; Wire.requestFrom(addr, n)；AVR 寄存器/avr-libc → 寄存器: TWBR 设速率；TWCR = (1<<TWSTA)|(1<<TWEN)|(1<<TWINT); 等 TWINT；检查 TWSR 状态码；TWDR 数据；关键差异：TWI 状态码 0x08/0x18/0x40/0x20；需上拉；UNO A4/A5 5V 逻辑，3.3V 从机电平注意；封装时保留统一错误码与超时。
10. **延时/毫秒计时**：Arduino AVR：`Arduino: delay(ms); delayMicroseconds(us); millis(); micros()`；AVR 寄存器/avr-libc：`寄存器/libc: _delay_ms(ms)（util/delay.h，编译期常量）; Timer0 溢出 ISR 维护 millis`；差异/注意：Timer0 被 Arduino 占用；改 Timer0 预分频影响 millis/Serial；长延时用 Timer/看门狗/睡眠。
11. **Wire/OneWire/SPI 库** — Arduino AVR 写法：Arduino: Wire/SPI/OneWire/DallasTemperature 等库；AVR 寄存器/avr-libc 写法：库底层调用 TWI/SPI 寄存器/引脚；源码可读；迁移边界：库版本/引脚适配；UNO/Mega 引脚号不同；ISR 冲突/定时器占用检查；注意初始化顺序/时钟与错误返回。
12. **PCINT 引脚变化中断**：Arduino AVR → Arduino: 库/手动启用 PCINT；ISR(PCINT0_vect) 判断引脚；AVR 寄存器/avr-libc → 寄存器: PCICR |= (1<<PCIE0); PCMSK0 |= (1<<PCINT0); ISR(PCINT0_vect)；关键差异：端口分组共享向量；需保存/比较 PINx 判断变化引脚；高频信号/抖动会占 CPU；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Arduino AVR） | API B（AVR 寄存器/avr-libc） | 差异/注意 |
| --- | --- | --- | --- |
| 休眠/省电 | Arduino: LowPower 库 / sleep_cpu + 禁用 ADC/外设 | 寄存器: SMCR 模式；PRR（省电寄存器，关闭未用外设）；DIDR0/1 | 关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电 |
| EEPROM 读写 | Arduino: EEPROM.read(addr); EEPROM.write(addr, val); EEPROM.update(addr, val) | 寄存器: while(EECR & (1<<EEPE)); EEAR = addr; EEDR = val; EECR \|= (1<<EEMPE); EECR \|= (1<<EEPE) | 寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写 |
| 定时器中断 | Arduino: TimerOne/Timer 库；或手动配置 ISR(TIMER1_COMPA_vect) | 寄存器: TCCR1B 预分频/WGM；OCR1A 比较值；TIMSK1 \|= (1<<OCIE1A); ISR(TIMER1_COMPA_vect) | Timer1 16-bit 适合舵机；Timer0 被 Arduino 占用；ISR 标志/计数器自动清除；中断向量名 |
| UART 初始化/发送 | Arduino: Serial.begin(9600); Serial.println("hi"); Serial.available; Serial.read; Serial.write | 寄存器: UBRR0H/L 波特率；UCSR0B = (1<<TXEN0)\|(1<<RXEN0); UCSR0C = (1<<UCSZ01)\|(1<<UCSZ00); UDR0 = data；等 UDRE0 | 波特率公式 F_CPU/(16*(UBRR+1))；U2X 可 /8；UNO USB 转串口；Leonardo 是 USB CDC Serial |
| 模拟比较器 | Arduino: 无标准 API，直接寄存器 | 寄存器: ACSR（ACD/ACBG/ACO/ACI/ACIE/ACIC）；ISR(ANALOG_COMP_vect) | 比较 AIN0/AIN1 或内部参考；可触发定时器捕获；低功耗可用作阈值唤醒 |
| GPIO 方向/输出 | Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 寄存器: DDRB \|= (1<<DDB5); PORTB \|= (1<<PB5) | Arduino 引脚号→端口映射查引脚图；写 1 到 PINx 翻转输出；UNO D13=PB5 |

## 命令 / 代码片段

```c
/* AVR 工具链/熔丝/ISP 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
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

排查 AVR 工具链/熔丝/ISP 的「休眠/省电」问题时，先对照本表确认 Arduino UNO / Nano / Mega / Pro Micro 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：关闭 ADC/定时器/串口降低功耗；看门狗/掉电检测电流；外设引脚漏电。
- 边界条件：寿命约 10 万次；写周期约 3.3ms 阻塞；掉电保护；update 先读再写。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「休眠/省电」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「休眠/省电」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-avr-toolchain-api-001](./r01-avr-toolchain-api-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP API 对照速查表：PWM 输出（ATmega328P / ATm](./r01-avr-toolchain-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：avrdude: stk500_getsync](./r01-avr-toolchain-error-001.md)
