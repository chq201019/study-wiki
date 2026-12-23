---
title: "ATmega2560 外设/寄存器速查表：EEPROM（ATmega2560-16AU）"
description: "ATmega2560 外设/寄存器速查表：EEPROM；适用 ATmega2560-16AU 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：EEPROM（ATmega2560-16AU）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560-16AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM**：关键寄存器/接口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；配置与用法：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；易错/边界：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
2. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；使用要点：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；限制条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台低功耗** — 配置入口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；边界条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USART0（/USART1 等）**：关键寄存器/接口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；配置与用法：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；易错/边界：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
5. **外部中断 / PCINT** 寄存器组：EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；使用要点：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；限制条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；初始化前先确认外设时钟/引脚复用与复位值。
6. **SPI** — 配置入口 SPCR / SPSR / SPDR；主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；边界条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Timer0 / Timer1 / Timer2**：关键寄存器/接口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；配置与用法：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；易错/边界：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序。
8. **跨平台时钟树** 寄存器组：PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；使用要点：迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；限制条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB（ATmega32U4 等）** — 配置入口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；边界条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **TWI（I2C）**：关键寄存器/接口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；配置与用法：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；易错/边界：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环。
11. **看门狗** 寄存器组：WDTCSR（含 WDCE/WDE 写时序）；使用要点：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；限制条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；初始化前先确认外设时钟/引脚复用与复位值。
12. **模拟外设/内部资源** — 配置入口内部 1.1V 参考 / 温度传感器 / 振荡器校准；ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；边界条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| EEPROM | EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE） | 按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次 | 写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验 |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |
| 外部中断 / PCINT | EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect | INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚 | PCINT 共用向量；中断服务简短；未清标志会重复进中断 |
| SPI | SPCR / SPSR / SPDR | 主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF | SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序 |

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
    // 备注：EEPROM；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于 ATmega2560 的「EEPROM」核对：先确认供电/共地与 ATmega2560-16AU 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
- 边界条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega2560 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega2560-periph-002](./r01-atmega2560-periph-002.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：SPI（ATmega2560 (Arduino Meg](./r01-atmega2560-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：跨平台低功耗（Arduino Mega 2560 PR](./r01-atmega2560-periph-009.md)
