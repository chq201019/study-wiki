---
title: "其他 AVR 引脚映射速查表：UPDI / PDI / ISP（ATmega1284P）"
description: "其他 AVR 引脚映射速查表：UPDI / PDI / ISP；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：UPDI / PDI / ISP（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UPDI / PDI / ISP**：复用/功能为编程接口按系列不同；电气与使用约束：megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Timer/计数器**（8-bit/16-bit Timer + PWM / 输入捕获）：ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ATmega1284P JTAG/调试** 支持 JTAG 调试接口（部分型号）；边界条件：调试器支持有限；ISP 仍可用；保留 RESET/MOSI/MISO/SCK；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（其他 AVR）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ATmega4809 UPDI**（UPDI 单线编程/调试（PF7 按封装））：UPDI 与 ISP 不同；SerialUPDI 需串联电阻/二极管；pymcuprog/Atmel-ICE 支持；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **AT90USB1286 USB** 支持原生 USB 2.0 Full-Speed（D+/D- 专用）；边界条件：USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（其他 AVR）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ATmega4809 端口结构**（PORTA–PORTF；PORTx.DIR/OUT/IN 结构体访问（megaAVR 0 系列））：寄存器命名/结构与经典 AVR 不同；Arduino megaAVR core 封装；查 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（其他 AVR）** 支持 AVR 8-bit RISC 8–24 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（其他 AVR）**：复用/功能为 RESET / UPDI（megaAVR 0 系列）；电气与使用约束：记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PF0–PF7**（GPIO / ADC（按型号））：ADC 参考电压与量程按 AVCC/VREF 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/总线默认引脚（其他 AVR）** 支持 UART TX=PB0 (USART0_TX)、RX=PB1 (USART0_RX)；I2C SDA=PA2 (TWI0_SDA)、SCL=PA3 (TWI0_SCL)；SPI MOSI=PE0 (SPI0_MOSI)、SCK=PE3 (SPI0_SCK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| UPDI / PDI / ISP | 编程接口按系列不同 | megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Timer/计数器 | 8-bit/16-bit Timer + PWM / 输入捕获 | ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ATmega1284P JTAG/调试 | JTAG 调试接口（部分型号） | 调试器支持有限；ISP 仍可用；保留 RESET/MOSI/MISO/SCK | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（其他 AVR） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ATmega4809 UPDI | UPDI 单线编程/调试（PF7 按封装） | UPDI 与 ISP 不同；SerialUPDI 需串联电阻/二极管；pymcuprog/Atmel-ICE 支持 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| AT90USB1286 USB | 原生 USB 2.0 Full-Speed（D+/D- 专用） | USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：UPDI / PDI / ISP；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作其他 AVR 的「UPDI / PDI / ISP」检查单：硬件上先查 ATmega1284P 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配。
- 边界条件：ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「UPDI / PDI / ISP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UPDI / PDI / ISP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-avr-other-pinout-008](./r01-avr-other-pinout-008.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）（ATmega](./r01-avr-other-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：ATmega4809 定时器 TCA/TCB/TCD（ATmega](./r01-avr-other-pinout-003.md)
