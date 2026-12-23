---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：高压编程（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：高压编程；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：高压编程（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **高压编程**：复用/功能为 HVPP/HVSP 恢复被锁芯片；电气与使用约束：仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ISP: MOSI / MISO / SCK / RESET**（SPI ISP 编程接口（6-pin/10-pin））：目标板需断电/复位时序；USBAsp/Arduino as ISP/burn-o-matic 接线不同但信号同名；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **USB 转串口** 支持 CH340 / FT232 / ATmega16U2；边界条件：CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（AVR 工具链/熔丝/ISP）**：复用/功能为按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（AVR 工具链/熔丝/ISP）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **UPDI** 支持 megaAVR 0 系列单线编程（ATmega4809 等）；边界条件：不能与 ISP 混用；需支持 UPDI 的编程器（Atmel-ICE、SerialUPDI 等）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **UART: TXD / RXD**：复用/功能为 Arduino bootloader 串口下载（D1/D0 或 Nano 对应）；电气与使用约束：接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **XTAL / 时钟**（16MHz 晶振（UNO/Mega）或内部 RC）：波特率误差大时查 CKDIV8 与晶振频率；改 fuse 后重新烧 bootloader/程序；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BOOTLOADER** 支持 Optiboot / Caterina / Arduino bootloader；边界条件：ATmega32U4 用 USB bootloader（Caterina）；UNO 用 Optiboot；Mega 用 STK500；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Bootloader 恢复**：复用/功能为 Arduino as ISP 或 USBasp 重烧 bootloader；电气与使用约束：另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（AVR 工具链/熔丝/ISP）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809；ISP 编程电压 5V；3.3V 目标需注意 ISP 时钟与电平匹配；按 Microchip AVR Instruction Set Manual DS40002198 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GND 共地** 支持编程器与目标板必须共地；边界条件：仅接 TX/RX 不接 GND 是常见通信失败原因；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 高压编程 | HVPP/HVSP 恢复被锁芯片 | 仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| ISP: MOSI / MISO / SCK / RESET | SPI ISP 编程接口（6-pin/10-pin） | 目标板需断电/复位时序；USBAsp/Arduino as ISP/burn-o-matic 接线不同但信号同名 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| USB 转串口 | CH340 / FT232 / ATmega16U2 | CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（AVR 工具链/熔丝/ISP） | 按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（AVR 工具链/熔丝/ISP） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| UPDI | megaAVR 0 系列单线编程（ATmega4809 等） | 不能与 ISP 混用；需支持 UPDI 的编程器（Atmel-ICE、SerialUPDI 等） | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：高压编程；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 AVR 工具链/熔丝/ISP 的「高压编程」问题时，先对照本表确认 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持。
- 边界条件：目标板需断电/复位时序；USBAsp/Arduino as ISP/burn-o-matic 接线不同但信号同名。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「高压编程」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「高压编程」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-avr-toolchain-pinout-002](./r01-avr-toolchain-pinout-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD（Arduino U](./r01-avr-toolchain-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：ADC/模拟输入（AVR 工具链/熔丝/ISP）（](./r01-avr-toolchain-pinout-008.md)
