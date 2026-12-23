---
title: "ATmega328P 外设/寄存器速查表：模拟外设/内部资源（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 外设/寄存器速查表：模拟外设/内部资源；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：模拟外设/内部资源（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟外设/内部资源**：关键寄存器/接口内部 1.1V 参考 / 温度传感器 / 振荡器校准；配置与用法：ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；易错/边界：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振。
2. **外部中断 / PCINT** 寄存器组：EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；使用要点：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；限制条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC** — 配置入口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；边界条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI**：关键寄存器/接口 SPCR / SPSR / SPDR；配置与用法：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；易错/边界：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序。
5. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；使用要点：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；限制条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；初始化前先确认外设时钟/引脚复用与复位值。
6. **USB（ATmega32U4 等）** — 配置入口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；边界条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
8. **EEPROM** 寄存器组：EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；使用要点：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；限制条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；初始化前先确认外设时钟/引脚复用与复位值。
9. **USI（ATtiny 等）** — 配置入口 USISR / USICR / USIDR；3 线 USI 可模拟 SPI/I2C；需软件状态机；边界条件：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **调试与编程接口**：关键寄存器/接口 ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；配置与用法：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；易错/边界：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配。
11. **Flash / Bootloader / SPM** 寄存器组：SPMCSR / Boot 区 / 中断向量表；使用要点：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；限制条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台中断模型** — 配置入口 NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；边界条件：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |
| 外部中断 / PCINT | EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect | INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚 | PCINT 共用向量；中断服务简短；未清标志会重复进中断 |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| SPI | SPCR / SPSR / SPDR | 主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF | SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序 |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |
| USB（ATmega32U4 等） | USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA | 原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点 | ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序 |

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
    // 备注：模拟外设/内部资源；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega328P「模拟外设/内部资源」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega328P-AU (Arduino Nano) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振。
- 边界条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「模拟外设/内部资源」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟外设/内部资源」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-009](./r01-atmega328p-periph-009.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：跨平台寄存器抽象（ATmega328P-PU (Ard](./r01-atmega328p-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：低功耗/唤醒（ATmega328P）（ATmega328P](./r01-atmega328p-pinout-001.md)
