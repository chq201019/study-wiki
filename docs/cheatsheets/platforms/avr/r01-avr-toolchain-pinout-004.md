---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：GND 共地（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：GND 共地；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：GND 共地（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GND 共地**：复用/功能为编程器与目标板必须共地；电气与使用约束：仅接 TX/RX 不接 GND 是常见通信失败原因。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB 转串口**（CH340 / FT232 / ATmega16U2）：CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UART: TXD / RXD** 支持 Arduino bootloader 串口下载（D1/D0 或 Nano 对应）；边界条件：接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Lock bits**：复用/功能为读写保护与 bootloader 区保护；电气与使用约束：误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Fuse: LOW/HIGH/EXTENDED**（配置时钟、复位、BOD、bootloader 大小与保护）：先读出备份；CKDIV8 默认 8 分频、RSTDISBL/DWEN 会锁 ISP；用 fuse 计算器核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Python/avrdude** 支持 avrdude 8.0 与 Arduino CLI 1.x；边界条件：avrdude 配置文件指定 programmer 与 MCU；新版本默认 57600/115200 需匹配 bootloader；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（AVR 工具链/熔丝/ISP）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 AVR 工具链/熔丝/ISP 下载/调试引脚、电平与工具链（avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Ardu）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源与去耦（AVR 工具链/熔丝/ISP）**（VDD/GND/VDDA/IO 电压域与去耦）：ISP 编程电压 5V；3.3V 目标需注意 ISP 时钟与电平匹配；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **3.3V 目标** 支持 3.3V 供电的 AVR（8MHz）；边界条件：ISP 电平与时钟需降低；USBasp 5V 直接接 3.3V 目标可能过压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Bootloader 恢复**：复用/功能为 Arduino as ISP 或 USBasp 重烧 bootloader；电气与使用约束：另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC/模拟输入（AVR 工具链/熔丝/ISP）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **高压编程** 支持 HVPP/HVSP 恢复被锁芯片；边界条件：仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GND 共地 | 编程器与目标板必须共地 | 仅接 TX/RX 不接 GND 是常见通信失败原因 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| USB 转串口 | CH340 / FT232 / ATmega16U2 | CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| UART: TXD / RXD | Arduino bootloader 串口下载（D1/D0 或 Nano 对应） | 接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Lock bits | 读写保护与 bootloader 区保护 | 误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容） | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Fuse: LOW/HIGH/EXTENDED | 配置时钟、复位、BOD、bootloader 大小与保护 | 先读出备份；CKDIV8 默认 8 分频、RSTDISBL/DWEN 会锁 ISP；用 fuse 计算器核对 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Python/avrdude | avrdude 8.0 与 Arduino CLI 1.x | avrdude 配置文件指定 programmer 与 MCU；新版本默认 57600/115200 需匹配 bootloader | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：GND 共地；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 Arduino UNO / Nano / Mega / Pro Micro 上落实「GND 共地」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：仅接 TX/RX 不接 GND 是常见通信失败原因。
- 边界条件：CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「GND 共地」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GND 共地」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-toolchain-pinout-005](./r01-avr-toolchain-pinout-005.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：VCC 供电（ATmega328P / ATmeg](./r01-avr-toolchain-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits（ATmega328P / AT](./r01-avr-toolchain-pinout-005.md)
