---
title: "ATmega2560 外设/寄存器速查表：USI（ATtiny 等）（Arduino Mega 2560 PRO）"
description: "ATmega2560 外设/寄存器速查表：USI（ATtiny 等）；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 外设/寄存器速查表：USI（ATtiny 等）（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USI（ATtiny 等）**：关键寄存器/接口 USISR / USICR / USIDR；配置与用法：3 线 USI 可模拟 SPI/I2C；需软件状态机；易错/边界：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
2. **外部中断 / PCINT** 寄存器组：EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；使用要点：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；限制条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；初始化前先确认外设时钟/引脚复用与复位值。
3. **EEPROM** — 配置入口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；边界条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **跨平台 Flash/NVS**：关键寄存器/接口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；配置与用法：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；易错/边界：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
5. **ADC** 寄存器组：ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；使用要点：10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；限制条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；初始化前先确认外设时钟/引脚复用与复位值。
6. **Flash / Bootloader / SPM** — 配置入口 SPMCSR / Boot 区 / 中断向量表；Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；边界条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USB（ATmega32U4 等）**：关键寄存器/接口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；配置与用法：原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；易错/边界：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序。
8. **Timer0 / Timer1 / Timer2** 寄存器组：TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；使用要点：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；限制条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台工具链构建** — 配置入口 ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；边界条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **TWI（I2C）**：关键寄存器/接口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；配置与用法：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；易错/边界：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环。
11. **看门狗** 寄存器组：WDTCSR（含 WDCE/WDE 写时序）；使用要点：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；限制条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USI（ATtiny 等） | USISR / USICR / USIDR | 3 线 USI 可模拟 SPI/I2C；需软件状态机 | 非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI |
| 外部中断 / PCINT | EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect | INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚 | PCINT 共用向量；中断服务简短；未清标志会重复进中断 |
| EEPROM | EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE） | 按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次 | 写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验 |
| 跨平台 Flash/NVS | ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM | Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同 | Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备 |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |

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
    // 备注：USI（ATtiny 等）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega2560「USI（ATtiny 等）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Arduino Mega 2560 PRO 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
- 边界条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「USI（ATtiny 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USI（ATtiny 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega2560-periph-007](./r01-atmega2560-periph-007.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：Timer0 / Timer1 / Timer2（AT](./r01-atmega2560-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：SPI（ATmega2560 (Arduino Meg](./r01-atmega2560-periph-007.md)
