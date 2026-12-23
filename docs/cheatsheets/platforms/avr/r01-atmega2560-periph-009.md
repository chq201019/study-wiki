---
title: "ATmega2560 外设/寄存器速查表：跨平台低功耗（Arduino Mega 2560 PRO）"
description: "ATmega2560 外设/寄存器速查表：跨平台低功耗；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 PRO / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：跨平台低功耗（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
2. **EEPROM** 寄存器组：EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；使用要点：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；限制条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；初始化前先确认外设时钟/引脚复用与复位值。
3. **USART0（/USART1 等）** — 配置入口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；边界条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **调试与编程接口**：关键寄存器/接口 ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；配置与用法：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；易错/边界：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配。
5. **睡眠模式** 寄存器组：SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；使用要点：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；限制条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台 Flash/NVS** — 配置入口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；边界条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台寄存器抽象**：关键寄存器/接口各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；配置与用法：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；易错/边界：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证。
8. **ADC** 寄存器组：ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；使用要点：10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；限制条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；初始化前先确认外设时钟/引脚复用与复位值。
9. **TWI（I2C）** — 配置入口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；边界条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USI（ATtiny 等）**：关键寄存器/接口 USISR / USICR / USIDR；配置与用法：3 线 USI 可模拟 SPI/I2C；需软件状态机；易错/边界：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
11. **跨平台中断模型** 寄存器组：NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；使用要点：中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；限制条件：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **Timer0 / Timer1 / Timer2** — 配置入口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；边界条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| EEPROM | EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE） | 按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次 | 写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |
| 调试与编程接口 | ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0） | ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线 | 接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配 |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |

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
    // 备注：跨平台低功耗；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作 ATmega2560 的「跨平台低功耗」检查单：硬件上先查 Arduino Mega 2560 PRO 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
- 边界条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「跨平台低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega2560-periph-004](./r01-atmega2560-periph-004.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：EEPROM（ATmega2560-16AU · R0](./r01-atmega2560-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）（ATmega25](./r01-atmega2560-pinout-001.md)
