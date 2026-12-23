---
title: "ATmega32U4 外设/寄存器速查表：睡眠模式（Arduino Micro）"
description: "ATmega32U4 外设/寄存器速查表：睡眠模式；适用 Arduino Micro 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：睡眠模式（Arduino Micro）

> **适用型号/版本**：ATmega32U4（代表型号：Arduino Micro）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Micro（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **睡眠模式**：关键寄存器/接口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；配置与用法：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；易错/边界：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
2. **ADC** 寄存器组：ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；使用要点：10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；限制条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台调试接口** — 配置入口 SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux）；调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标；边界条件：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **外部中断 / PCINT**：关键寄存器/接口 EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；配置与用法：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；易错/边界：PCINT 共用向量；中断服务简短；未清标志会重复进中断。
5. **调试与编程接口** 寄存器组：ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；使用要点：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；限制条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配；初始化前先确认外设时钟/引脚复用与复位值。
6. **模拟比较器 / 基准** — 配置入口 ACSR / DIDR1；比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Fuse / Lock**：关键寄存器/接口 LOW / HIGH / EXTENDED fuse；Lock bits；配置与用法：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；易错/边界：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器。
8. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；使用要点：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；限制条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；初始化前先确认外设时钟/引脚复用与复位值。
9. **看门狗** — 配置入口 WDTCSR（含 WDCE/WDE 写时序）；独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；边界条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **跨平台时钟树**：关键寄存器/接口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；配置与用法：迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；易错/边界：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因。
11. **跨平台中断模型** 寄存器组：NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；使用要点：中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；限制条件：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **SPI** — 配置入口 SPCR / SPSR / SPDR；主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；边界条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| 跨平台调试接口 | SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux） | 调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标 | 接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段 |
| 外部中断 / PCINT | EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect | INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚 | PCINT 共用向量；中断服务简短；未清标志会重复进中断 |
| 调试与编程接口 | ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0） | ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线 | 接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配 |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |

## 命令 / 代码片段

```c
/* ATmega32U4 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：睡眠模式；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega32U4 的「睡眠模式」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Arduino Micro 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
- 边界条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「睡眠模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「睡眠模式」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega32u4-periph-001](./r01-atmega32u4-periph-001.md)

---

**上一篇**：[ATmega32U4 外设/寄存器速查表：引脚变化中断/引脚复用（ATmega32U4 (Ard](./r01-atmega32u4-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 外设/寄存器速查表：跨平台中断模型（Pro Micro (ATmega32](./r01-atmega32u4-periph-003.md)
