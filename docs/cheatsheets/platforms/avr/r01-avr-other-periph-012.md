---
title: "其他 AVR 外设/寄存器速查表：跨平台中断模型（ATmega1284P）"
description: "其他 AVR 外设/寄存器速查表：跨平台中断模型；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：跨平台中断模型（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台中断模型**：关键寄存器/接口 NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；配置与用法：中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；易错/边界：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同。
2. **跨平台寄存器抽象** 寄存器组：各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；使用要点：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；限制条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台低功耗** — 配置入口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；边界条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Timer0 / Timer1 / Timer2**：关键寄存器/接口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；配置与用法：8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；易错/边界：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序。
5. **USI（ATtiny 等）** 寄存器组：USISR / USICR / USIDR；使用要点：3 线 USI 可模拟 SPI/I2C；需软件状态机；限制条件：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口** — 配置入口 DDRx / PORTx / PINx（x=B/C/D 等）；写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；边界条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SPI**：关键寄存器/接口 SPCR / SPSR / SPDR；配置与用法：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；易错/边界：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序。
8. **跨平台工具链构建** 寄存器组：ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；使用要点：构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；限制条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；初始化前先确认外设时钟/引脚复用与复位值。
9. **Fuse / Lock** — 配置入口 LOW / HIGH / EXTENDED fuse；Lock bits；CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；边界条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **睡眠模式**：关键寄存器/接口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；配置与用法：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；易错/边界：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
11. **跨平台 DMA/搬运** 寄存器组：ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；使用要点：没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；限制条件：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐；初始化前先确认外设时钟/引脚复用与复位值。
12. **USART0（/USART1 等）** — 配置入口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；边界条件：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台中断模型 | NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ | 中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层 | 中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同 |
| 跨平台寄存器抽象 | 各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象 | 对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态 | 直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证 |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| Timer0 / Timer1 / Timer2 | TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B | 8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024 | Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序 |
| USI（ATtiny 等） | USISR / USICR / USIDR | 3 线 USI 可模拟 SPI/I2C；需软件状态机 | 非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI |
| GPIO 端口 | DDRx / PORTx / PINx（x=B/C/D 等） | 写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚 | 读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件 |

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
    // 备注：跨平台中断模型；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于其他 AVR 的「跨平台中断模型」核对：先确认供电/共地与 ATmega1284P 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同。
- 边界条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「跨平台中断模型」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台中断模型」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-avr-other-periph-005](./r01-avr-other-periph-005.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：ADC（ATmega16/32）](./r01-avr-other-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）（ATmega](./r01-avr-other-pinout-001.md)
