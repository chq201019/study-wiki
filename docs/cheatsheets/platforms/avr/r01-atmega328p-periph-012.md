---
title: "ATmega328P 外设/寄存器速查表：跨平台低功耗（ATmega328PB）"
description: "ATmega328P 外设/寄存器速查表：跨平台低功耗；适用 ATmega328PB 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328PB / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：跨平台低功耗（ATmega328PB）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328PB）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328PB（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
2. **USART0（/USART1 等）** 寄存器组：UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；使用要点：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；限制条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC；初始化前先确认外设时钟/引脚复用与复位值。
3. **模拟比较器 / 基准** — 配置入口 ACSR / DIDR1；比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash / Bootloader / SPM**：关键寄存器/接口 SPMCSR / Boot 区 / 中断向量表；配置与用法：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；易错/边界：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
5. **模拟外设/内部资源** 寄存器组：内部 1.1V 参考 / 温度传感器 / 振荡器校准；使用要点：ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；限制条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；初始化前先确认外设时钟/引脚复用与复位值。
6. **Fuse / Lock** — 配置入口 LOW / HIGH / EXTENDED fuse；Lock bits；CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；边界条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 端口**：关键寄存器/接口 DDRx / PORTx / PINx（x=B/C/D 等）；配置与用法：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；易错/边界：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件。
8. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
9. **Timer0 / Timer1 / Timer2** — 配置入口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；边界条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **睡眠模式**：关键寄存器/接口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；配置与用法：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；易错/边界：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
11. **跨平台时钟树** 寄存器组：PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；使用要点：迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；限制条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB（ATmega32U4 等）** — 配置入口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；边界条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |
| Fuse / Lock | LOW / HIGH / EXTENDED fuse；Lock bits | CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN | 误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器 |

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
    // 备注：跨平台低功耗；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「跨平台低功耗」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328PB 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
- 边界条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「跨平台低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-005](./r01-atmega328p-periph-005.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：USB（ATmega32U4 等）（Pro Mini](./r01-atmega328p-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：跨平台寄存器抽象（ATmega328P-PU (Ard](./r01-atmega328p-periph-013.md)
