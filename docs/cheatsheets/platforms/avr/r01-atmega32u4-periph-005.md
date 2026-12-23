---
title: "ATmega32U4 外设/寄存器速查表：模拟比较器 / 基准（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 外设/寄存器速查表：模拟比较器 / 基准；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4 (Arduino Leonardo) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：模拟比较器 / 基准（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟比较器 / 基准**：关键寄存器/接口 ACSR / DIDR1；配置与用法：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；易错/边界：输入共模范围；迟滞/噪声；可关闭比较器省电。
2. **USI（ATtiny 等）** 寄存器组：USISR / USICR / USIDR；使用要点：3 线 USI 可模拟 SPI/I2C；需软件状态机；限制条件：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI；初始化前先确认外设时钟/引脚复用与复位值。
3. **看门狗** — 配置入口 WDTCSR（含 WDCE/WDE 写时序）；独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；边界条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Timer0 / Timer1 / Timer2**：关键寄存器/接口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；配置与用法：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；易错/边界：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序。
5. **模拟外设/内部资源** 寄存器组：内部 1.1V 参考 / 温度传感器 / 振荡器校准；使用要点：ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；限制条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口** — 配置入口 DDRx / PORTx / PINx（x=B/C/D 等）；写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；边界条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台寄存器抽象**：关键寄存器/接口各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；配置与用法：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；易错/边界：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证。
8. **跨平台工具链构建** 寄存器组：ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；使用要点：构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；限制条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；初始化前先确认外设时钟/引脚复用与复位值。
9. **Fuse / Lock** — 配置入口 LOW / HIGH / EXTENDED fuse；Lock bits；CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；边界条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **跨平台调试接口**：关键寄存器/接口 SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux）；配置与用法：调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标；易错/边界：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段。
11. **跨平台时钟树** 寄存器组：PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；使用要点：迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；限制条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；初始化前先确认外设时钟/引脚复用与复位值。
12. **外部中断 / PCINT** — 配置入口 EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；边界条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| USI（ATtiny 等） | USISR / USICR / USIDR | 3 线 USI 可模拟 SPI/I2C；需软件状态机 | 非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI |
| 看门狗 | WDTCSR（含 WDCE/WDE 写时序） | 独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期 | 修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位 |
| Timer0 / Timer1 / Timer2 | TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B | 8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024 | Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序 |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |
| GPIO 端口 | DDRx / PORTx / PINx（x=B/C/D 等） | 写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚 | 读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件 |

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
    // 备注：模拟比较器 / 基准；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega32U4「模拟比较器 / 基准」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega32U4 (Arduino Leonardo) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：输入共模范围；迟滞/噪声；可关闭比较器省电。
- 边界条件：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「模拟比较器 / 基准」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟比较器 / 基准」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega32u4-periph-008](./r01-atmega32u4-periph-008.md)

---

**上一篇**：[ATmega32U4 外设/寄存器速查表：SPI（ATmega32U4-AU](./r01-atmega32u4-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 外设/寄存器速查表：SPI（Arduino Micro](./r01-atmega32u4-periph-006.md)
