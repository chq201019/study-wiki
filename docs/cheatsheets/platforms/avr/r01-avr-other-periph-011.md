---
title: "其他 AVR 外设/寄存器速查表：ADC（ATmega16/32）"
description: "其他 AVR 外设/寄存器速查表：ADC；适用 ATmega16/32 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega16/32 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：ADC（ATmega16/32）

> **适用型号/版本**：其他 AVR（代表型号：ATmega16/32）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega16/32（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC**：关键寄存器/接口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；配置与用法：10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；易错/边界：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入。
2. **USART0（/USART1 等）** 寄存器组：UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；使用要点：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；限制条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台中断模型** — 配置入口 NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；边界条件：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Timer0 / Timer1 / Timer2**：关键寄存器/接口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；配置与用法：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；易错/边界：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序。
5. **跨平台低功耗** 寄存器组：ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；使用要点：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；限制条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；初始化前先确认外设时钟/引脚复用与复位值。
6. **看门狗** — 配置入口 WDTCSR（含 WDCE/WDE 写时序）；独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；边界条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 端口**：关键寄存器/接口 DDRx / PORTx / PINx（x=B/C/D 等）；配置与用法：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；易错/边界：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件。
8. **外部中断 / PCINT** 寄存器组：EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；使用要点：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；限制条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台调试接口** — 配置入口 SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux）；调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标；边界条件：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **睡眠模式**：关键寄存器/接口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；配置与用法：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；易错/边界：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
11. **Fuse / Lock** 寄存器组：LOW / HIGH / EXTENDED fuse；Lock bits；使用要点：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；限制条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；初始化前先确认外设时钟/引脚复用与复位值。
12. **EEPROM** — 配置入口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；边界条件：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |
| 跨平台中断模型 | NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ | 中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层 | 中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同 |
| Timer0 / Timer1 / Timer2 | TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B | 8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024 | Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序 |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| 看门狗 | WDTCSR（含 WDCE/WDE 写时序） | 独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期 | 修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位 |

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
    // 备注：ADC；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：其他 AVR 的「ADC」往往牵涉时钟、复用与电平三处约束，ATmega16/32 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入。
- 边界条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「ADC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-avr-other-periph-003](./r01-avr-other-periph-003.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：GPIO 端口（AT90USB1286）](./r01-avr-other-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：跨平台中断模型（ATmega1284P）](./r01-avr-other-periph-012.md)
