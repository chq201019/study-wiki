---
title: "ATmega328P 外设/寄存器速查表：USB（ATmega32U4 等）（Pro Mini 3.3V/5V）"
description: "ATmega328P 外设/寄存器速查表：USB（ATmega32U4 等）；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：USB（ATmega32U4 等）（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB（ATmega32U4 等）**：关键寄存器/接口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；配置与用法：原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；易错/边界：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序。
2. **Flash / Bootloader / SPM** 寄存器组：SPMCSR / Boot 区 / 中断向量表；使用要点：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；限制条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；初始化前先确认外设时钟/引脚复用与复位值。
3. **模拟外设/内部资源** — 配置入口内部 1.1V 参考 / 温度传感器 / 振荡器校准；ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；边界条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **跨平台调试接口**：关键寄存器/接口 SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux）；配置与用法：调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标；易错/边界：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段。
5. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台寄存器抽象** — 配置入口各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；边界条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **模拟比较器 / 基准**：关键寄存器/接口 ACSR / DIDR1；配置与用法：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；易错/边界：输入共模范围；迟滞/噪声；可关闭比较器省电。
8. **看门狗** 寄存器组：WDTCSR（含 WDCE/WDE 写时序）；使用要点：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；限制条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；初始化前先确认外设时钟/引脚复用与复位值。
9. **引脚变化中断/引脚复用** — 配置入口 PCINT / ADC / Timer / USART 共用；ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；边界条件：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USI（ATtiny 等）**：关键寄存器/接口 USISR / USICR / USIDR；配置与用法：3 线 USI 可模拟 SPI/I2C；需软件状态机；易错/边界：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
11. **睡眠模式** 寄存器组：SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；使用要点：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；限制条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；初始化前先确认外设时钟/引脚复用与复位值。
12. **TWI（I2C）** — 配置入口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；边界条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB（ATmega32U4 等） | USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA | 原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点 | ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |
| 跨平台调试接口 | SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux） | 调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标 | 接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段 |
| SPI | SPCR / SPSR / SPDR | 主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF | SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序 |
| 跨平台寄存器抽象 | 各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象 | 对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态 | 直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证 |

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
    // 备注：USB（ATmega32U4 等）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega328P 的「USB（ATmega32U4 等）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Pro Mini 3.3V/5V 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序。
- 边界条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「USB（ATmega32U4 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB（ATmega32U4 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-003](./r01-atmega328p-periph-003.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：看门狗（ATmega328P-AU (Arduino](./r01-atmega328p-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：跨平台低功耗（ATmega328PB](./r01-atmega328p-periph-012.md)
