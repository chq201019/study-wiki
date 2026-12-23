---
title: "ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）（ATtiny85）"
description: "ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）；适用 ATtiny85 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）（ATtiny85）

> **适用型号/版本**：ATtiny（代表型号：ATtiny85）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入（ATtiny）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB3 (ATtiny85)**（XTAL1 / CLKI / ADC3 / OC1B / PCINT3）：外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Fuse 位** 支持 CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL；边界条件：新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC0–ADCx**：复用/功能为 10-bit ADC（通道按型号；ATtiny85 4 通道）；电气与使用约束：输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB4 (ATtiny85)**（XTAL2 / CLKO / ADC2 / OC1B / PCINT4）：复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA/PB 端口** 支持 DDRx / PORTx / PINx 寄存器；边界条件：写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA0–PA7（ATtiny84/1614）**：复用/功能为 GPIO / ADC / PWM / USI / UART（按型号）；电气与使用约束：不同 ATtiny 型号端口差异大；查具体型号 pinout；tinyAVR 1-series 有额外外设。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **比较器 / 内部参考**（ACSR 模拟比较器 / 1.1V 参考）：比较器可唤醒；内部参考精度有限；输入共模范围查手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ATtiny）** 支持 AVR 8-bit RISC 1–20 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USI**：复用/功能为 Universal Serial Interface（SPI/I2C 可复用）；电气与使用约束：ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（ATtiny）**（1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC** 支持 ADC0–ADC3（ATtiny85）/ ADC 通道按型号；边界条件：10-bit ADC；参考电压 VCC/内部 1.1V；采样保持需足够时间；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/模拟输入（ATtiny） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB3 (ATtiny85) | XTAL1 / CLKI / ADC3 / OC1B / PCINT3 | 外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Fuse 位 | CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL | 新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| ADC0–ADCx | 10-bit ADC（通道按型号；ATtiny85 4 通道） | 输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB4 (ATtiny85) | XTAL2 / CLKO / ADC2 / OC1B / PCINT4 | 复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PA/PB 端口 | DDRx / PORTx / PINx 寄存器 | 写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ADC/模拟输入（ATtiny）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATtiny 的「ADC/模拟输入（ATtiny）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATtiny85 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「ADC/模拟输入（ATtiny）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/模拟输入（ATtiny）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-attiny-pinout-004](./r01-attiny-pinout-004.md)

---

**上一篇**：[ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny13](./r01-attiny-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映](./r01-attiny-porting-001.md)
