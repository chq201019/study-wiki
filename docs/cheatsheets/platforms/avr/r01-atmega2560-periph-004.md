---
title: "ATmega2560 外设/寄存器速查表：引脚变化中断/引脚复用（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 外设/寄存器速查表：引脚变化中断/引脚复用；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560 (Arduino Mega 2560 R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：引脚变化中断/引脚复用（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚变化中断/引脚复用**：关键寄存器/接口 PCINT / ADC / Timer / USART 共用；配置与用法：ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；易错/边界：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C。
2. **模拟比较器 / 基准** 寄存器组：ACSR / DIDR1；使用要点：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；限制条件：输入共模范围；迟滞/噪声；可关闭比较器省电；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO 端口** — 配置入口 DDRx / PORTx / PINx（x=B/C/D 等）；写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；边界条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash / Bootloader / SPM**：关键寄存器/接口 SPMCSR / Boot 区 / 中断向量表；配置与用法：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；易错/边界：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
5. **Fuse / Lock** 寄存器组：LOW / HIGH / EXTENDED fuse；Lock bits；使用要点：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；限制条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；初始化前先确认外设时钟/引脚复用与复位值。
6. **USART0（/USART1 等）** — 配置入口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；边界条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台 Flash/NVS**：关键寄存器/接口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；配置与用法：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；易错/边界：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备。
8. **睡眠模式** 寄存器组：SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；使用要点：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；限制条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPI** — 配置入口 SPCR / SPSR / SPDR；主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；边界条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **看门狗**：关键寄存器/接口 WDTCSR（含 WDCE/WDE 写时序）；配置与用法：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；易错/边界：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位。
11. **跨平台低功耗** 寄存器组：ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；使用要点：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；限制条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；初始化前先确认外设时钟/引脚复用与复位值。
12. **调试与编程接口** — 配置入口 ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；边界条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 引脚变化中断/引脚复用 | PCINT / ADC / Timer / USART 共用 | ATmega328P 引脚少而复用密集；使用外设前查引脚功能表 | 同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| GPIO 端口 | DDRx / PORTx / PINx（x=B/C/D 等） | 写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚 | 读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| Fuse / Lock | LOW / HIGH / EXTENDED fuse；Lock bits | CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN | 误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |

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
    // 备注：引脚变化中断/引脚复用；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega2560 项目评审时，可按「引脚变化中断/引脚复用」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega2560 (Arduino Mega 2560 R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C。
- 边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「引脚变化中断/引脚复用」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚变化中断/引脚复用」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega2560-periph-002](./r01-atmega2560-periph-002.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：跨平台工具链构建（Arduino Mega 2560](./r01-atmega2560-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：Timer0 / Timer1 / Timer2（AT](./r01-atmega2560-periph-005.md)
