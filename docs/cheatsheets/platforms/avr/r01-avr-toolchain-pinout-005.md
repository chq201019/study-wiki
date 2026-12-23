---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Lock bits**：复用/功能为读写保护与 bootloader 区保护；电气与使用约束：误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Bootloader 恢复**（Arduino as ISP 或 USBasp 重烧 bootloader）：另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电气与驱动能力（AVR 工具链/熔丝/ISP）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Python/avrdude**：复用/功能为 avrdude 8.0 与 Arduino CLI 1.x；电气与使用约束：avrdude 配置文件指定 programmer 与 MCU；新版本默认 57600/115200 需匹配 bootloader。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **串口/总线默认引脚（AVR 工具链/熔丝/ISP）**（UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5)）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Fuse: LOW/HIGH/EXTENDED** 支持配置时钟、复位、BOD、bootloader 大小与保护；边界条件：先读出备份；CKDIV8 默认 8 分频、RSTDISBL/DWEN 会锁 ISP；用 fuse 计算器核对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **BOOTLOADER**：复用/功能为 Optiboot / Caterina / Arduino bootloader；电气与使用约束：ATmega32U4 用 USB bootloader（Caterina）；UNO 用 Optiboot；Mega 用 STK500。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **VCC 供电**（编程器供电或目标板独立供电）：双电源同时供电可能倒灌；接目标板 VCC 检测线前确认电压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（AVR 工具链/熔丝/ISP）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **UART: TXD / RXD**：复用/功能为 Arduino bootloader 串口下载（D1/D0 或 Nano 对应）；电气与使用约束：接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（AVR 工具链/熔丝/ISP）**（ISP 编程电压 5V；3.3V 目标需注意 ISP 时钟与电平匹配）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **高压编程** 支持 HVPP/HVSP 恢复被锁芯片；边界条件：仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Lock bits | 读写保护与 bootloader 区保护 | 误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容） | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Bootloader 恢复 | Arduino as ISP 或 USBasp 重烧 bootloader | 另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（AVR 工具链/熔丝/ISP） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Python/avrdude | avrdude 8.0 与 Arduino CLI 1.x | avrdude 配置文件指定 programmer 与 MCU；新版本默认 57600/115200 需匹配 bootloader | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（AVR 工具链/熔丝/ISP） | UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Fuse: LOW/HIGH/EXTENDED | 配置时钟、复位、BOD、bootloader 大小与保护 | 先读出备份；CKDIV8 默认 8 分频、RSTDISBL/DWEN 会锁 ISP；用 fuse 计算器核对 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：Lock bits；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 AVR 工具链/熔丝/ISP 的「Lock bits」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容）。
- 边界条件：另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Lock bits」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Lock bits」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-toolchain-pinout-007](./r01-avr-toolchain-pinout-007.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：GND 共地（Arduino UNO / Nano](./r01-avr-toolchain-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD（Arduino U](./r01-avr-toolchain-pinout-006.md)
