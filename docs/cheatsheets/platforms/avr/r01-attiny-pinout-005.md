---
title: "ATtiny 引脚映射速查表：下载与调试接口（ATtiny）（ATtiny13A）"
description: "ATtiny 引脚映射速查表：下载与调试接口（ATtiny）；适用 ATtiny13A 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny13A / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：下载与调试接口（ATtiny）（ATtiny13A）

> **适用型号/版本**：ATtiny（代表型号：ATtiny13A）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny13A（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（ATtiny）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA/PB 端口**（DDRx / PORTx / PINx 寄存器）：写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB4 (ATtiny85)** 支持 XTAL2 / CLKO / ADC2 / OC1B / PCINT4；边界条件：复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（ATtiny）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **USI**（Universal Serial Interface（SPI/I2C 可复用））：ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB3 (ATtiny85)** 支持 XTAL1 / CLKI / ADC3 / OC1B / PCINT3；边界条件：外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（ATtiny）**：复用/功能为 AVR 8-bit RISC 1–20 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **比较器 / 内部参考**（ACSR 模拟比较器 / 1.1V 参考）：比较器可唤醒；内部参考精度有限；输入共模范围查手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Fuse 位** 支持 CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL；边界条件：新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB1 (ATtiny85)**：复用/功能为 MISO / DO / AIN1 / OC0B / OC1A / PCINT1；电气与使用约束：PWM/ISP 复用；作 PWM 时注意 OC 通道。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB5 (ATtiny85)**（RESET / ADC0 / dW / PCINT5）：RESET 低有效；作 ADC0 时需烧 RSTDISBL 且需高压编程器恢复；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC0–ADCx** 支持 10-bit ADC（通道按型号；ATtiny85 4 通道）；边界条件：输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（ATtiny） | RESET / ISP: MOSI/MISO/SCK | 记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PA/PB 端口 | DDRx / PORTx / PINx 寄存器 | 写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB4 (ATtiny85) | XTAL2 / CLKO / ADC2 / OC1B / PCINT4 | 复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（ATtiny） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| USI | Universal Serial Interface（SPI/I2C 可复用） | ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB3 (ATtiny85) | XTAL1 / CLKI / ADC3 / OC1B / PCINT3 | 外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：下载与调试接口（ATtiny）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATtiny 的「下载与调试接口（ATtiny）」问题时，先对照本表确认 ATtiny13A 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（ATtiny）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（ATtiny）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-attiny-pinout-002](./r01-attiny-pinout-002.md)

---

**上一篇**：[ATtiny 引脚映射速查表：VCC/GND/去耦（ATtiny1614 (tinyAVR 1](./r01-attiny-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：PB0 (ATtiny85)（ATtiny85](./r01-attiny-pinout-006.md)
