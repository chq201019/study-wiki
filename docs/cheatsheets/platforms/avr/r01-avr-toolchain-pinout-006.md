---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# AVR 工具链/熔丝/ISP 引脚映射速查表：UART: TXD / RXD（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART: TXD / RXD**：复用/功能为 Arduino bootloader 串口下载（D1/D0 或 Nano 对应）；电气与使用约束：接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Flash/PSRAM/存储占用（AVR 工具链/熔丝/ISP）**（按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PWM/定时器资源（AVR 工具链/熔丝/ISP）** 支持 AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Lock bits**：复用/功能为读写保护与 bootloader 区保护；电气与使用约束：误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **USB 转串口**（CH340 / FT232 / ATmega16U2）：CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **XTAL / 时钟** 支持 16MHz 晶振（UNO/Mega）或内部 RC；边界条件：波特率误差大时查 CKDIV8 与晶振频率；改 fuse 后重新烧 bootloader/程序；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **复位电路**：复用/功能为 RESET 10k 上拉 + 100nF 到地（Arduino 另加 DTR 电容）；电气与使用约束：串口下载失败常因复位电容/自动复位时序；可手动按 RESET。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **3.3V 目标**（3.3V 供电的 AVR（8MHz））：ISP 电平与时钟需降低；USBasp 5V 直接接 3.3V 目标可能过压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **高压编程** 支持 HVPP/HVSP 恢复被锁芯片；边界条件：仅 RSTDISBL/DWEN/SPIEN 误烧时使用；普通 USBasp 不支持；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USBasp / AVRISP mkII**：复用/功能为 ISP 编程器；电气与使用约束：USBasp 需 3.3V/5V 跳线选择与驱动；AVRISP mkII 目标电压检测。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Bootloader 恢复**（Arduino as ISP 或 USBasp 重烧 bootloader）：另需目标板晶振/时钟；熔丝先配置正确再烧 bootloader；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **UPDI** 支持 megaAVR 0 系列单线编程（ATmega4809 等）；边界条件：不能与 ISP 混用；需支持 UPDI 的编程器（Atmel-ICE、SerialUPDI 等）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| UART: TXD / RXD | Arduino bootloader 串口下载（D1/D0 或 Nano 对应） | 接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（AVR 工具链/熔丝/ISP） | 按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（AVR 工具链/熔丝/ISP） | AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| Lock bits | 读写保护与 bootloader 区保护 | 误设 lock 位可能禁止读写；需解锁/擦除芯片（可能丢失内容） | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| USB 转串口 | CH340 / FT232 / ATmega16U2 | CH340 需驱动；Linux 下设备名 /dev/ttyUSB0；权限 dialout | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |
| XTAL / 时钟 | 16MHz 晶振（UNO/Mega）或内部 RC | 波特率误差大时查 CKDIV8 与晶振频率；改 fuse 后重新烧 bootloader/程序 | 按 AVR 工具链/熔丝/ISP 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：UART: TXD / RXD；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 AVR 工具链/熔丝/ISP 项目评审时，可按「UART: TXD / RXD」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Arduino UNO / Nano / Mega / Pro Micro 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：接 USB-TTL 交叉 TX/RX/GND；烧录时在复位瞬间开始同步。
- 边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「UART: TXD / RXD」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART: TXD / RXD」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-toolchain-pinout-009](./r01-avr-toolchain-pinout-009.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：Lock bits（ATmega328P / AT](./r01-avr-toolchain-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：高压编程（ATmega328P / ATmega2](./r01-avr-toolchain-pinout-007.md)
